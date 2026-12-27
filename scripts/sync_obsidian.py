#!/usr/bin/env python3
"""Publish approved Main notes, then mirror the confirmed blog revision into KL."""
from __future__ import annotations

import argparse
import contextlib
import fcntl
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import unicodedata

BLOG = Path(__file__).resolve().parents[1]
TOPICS = ("Fundamental", "Deep Knowledge", "Integration", "Communication", "Human", "Health", "Idea", "Meta")
MONTH = re.compile(r"[0-9]{4}-(?:0[1-9]|1[0-2])")
REF = "refs/remotes/origin/master"


def git(root, *args, data=None):
    return subprocess.run(["git", "-C", str(root), *args], input=data, stdout=subprocess.PIPE, check=True).stdout


def oid(root, revision):
    return git(root, "rev-parse", "--verify", revision).decode().strip()


def contents(root, revision):
    entries = {}
    for record in git(root, "ls-tree", "-rz", revision + ":content").split(b"\0"):
        if record:
            meta, name = record.split(b"\t", 1)
            mode, kind, blob = meta.decode().split()
            entries[os.fsdecode(name)] = (mode, blob)
    return entries


def icloud_vault():
    return Path.home() / "Library/Mobile Documents/iCloud~md~obsidian/Documents/Main"


def cloud_name(name):
    return name.removeprefix(".").removesuffix(".icloud")


def month_note(name):
    return name.endswith(".md") and MONTH.fullmatch(name[:-3])


def snapshot(vault):
    notes = {}

    def add(path, relative):
        if re.search(r"conflicted copy|conflict copy|sync[- ]conflict|충돌.*복사본", path.name, re.I):
            raise ValueError("동기화 충돌 사본을 정리한 뒤 다시 실행하세요.")
        stat = path.stat()
        if path.is_symlink() or not path.is_file() or stat.st_size == 0:
            raise ValueError(f"일반 파일로 다운로드한 노트가 필요합니다: {relative}")
        data = path.read_bytes()
        after = path.stat()
        if len(data) != stat.st_size or (after.st_ino, after.st_mtime_ns, after.st_size) != (stat.st_ino, stat.st_mtime_ns, stat.st_size):
            raise ValueError(f"읽는 동안 파일이 바뀌었습니다: {relative}")
        notes[relative] = data

    if not vault.is_dir():
        raise ValueError("--vault에 내려받은 Main 볼트 경로를 지정하세요.")
    for i, topic in enumerate(TOPICS, 1):
        folder = vault / f"{i}.{topic}"
        if topic == "Meta" and not folder.exists() and not folder.is_symlink():
            continue
        if folder.is_symlink() or not folder.is_dir():
            raise ValueError(f"주제 폴더가 준비되지 않았습니다: {folder.name}")
        def walk_error(error):
            raise error
        for directory, dirs, files in os.walk(folder, onerror=walk_error):
            parent = Path(directory)
            dirs[:] = sorted(name for name in dirs if not name.startswith("."))
            if any((parent / name).is_symlink() for name in dirs):
                raise ValueError(f"주제 폴더에 외부 연결이 있습니다: {folder.name}")
            for name in sorted(files):
                if name.endswith(".icloud") and cloud_name(name).lower().endswith(".md"):
                    raise ValueError(f"iCloud 다운로드가 끝나지 않았습니다: {folder.name}")
                if not name.startswith(".") and name.endswith(".md"):
                    path = parent / name
                    add(path, str(Path(topic) / path.relative_to(folder)))
    for path in vault.iterdir():
        if path.name.endswith(".icloud") and month_note(cloud_name(path.name)):
            raise ValueError("월별 노트의 iCloud 다운로드가 끝나지 않았습니다.")
        if month_note(path.name):
            add(path, path.name)
    if not notes:
        raise ValueError("공개 범위에 내려받은 Markdown이 없습니다.")
    return notes


def blob_id(data):
    return hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest()


def page_slug(name):
    path = Path(name)
    slug = path.parent.name if path.stem.lower() == "index" else path.stem
    return unicodedata.normalize("NFC", slug).casefold()


def check_pages(paths):
    slugs = {}
    for name in paths:
        if not name.lower().endswith(".md"):
            continue
        slug = page_slug(name)
        if slug in slugs and slugs[slug] != name:
            raise ValueError(f"공개 URL이 같은 노트가 있습니다: {slugs[slug]}, {name}")
        slugs[slug] = name


def plan(notes, entries, previous, allow_initial, delete_months):
    changes = {}
    baseline = {name: blob for name, blob in previous.items() if name in notes or name in entries}
    conflicts = []
    for name, data in sorted(notes.items()):
        current = blob_id(data)
        mode, remote = entries.get(name, (None, None))
        if mode not in (None, "100644", "100755"):
            raise ValueError(f"공개 대상 경로가 일반 파일이 아닙니다: {name}")
        base = previous.get(name)
        if current == remote:
            baseline[name] = current
        elif current == base:
            continue  # Git alone changed this note. Keep that edit.
        elif remote == base or (base is None and allow_initial):
            changes[name] = data
            baseline[name] = current
        else:
            conflicts.append(name)
    # A synced note that left the vault while a new path took over its page URL was moved.
    added = {page_slug(name) for name in notes if name not in entries}
    for name in sorted(entries):
        if name in notes or name not in previous or not name.lower().endswith(".md") or page_slug(name) not in added:
            continue
        if entries[name][1] != previous[name]:
            conflicts.append(name)  # Git edited the old path. Deleting it would lose that edit.
            continue
        changes[name] = None
        baseline.pop(name, None)
    for month in delete_months:
        if not MONTH.fullmatch(month):
            raise ValueError("--delete-month의 형식은 YYYY-MM입니다.")
        name = month + ".md"
        if name in notes:
            raise ValueError(f"볼트에 월별 노트가 있어 삭제할 수 없습니다: {name}")
        if name in entries:
            if previous.get(name) != entries[name][1]:
                conflicts.append(name)
                continue
            changes[name] = None
        baseline.pop(name, None)
    if conflicts:
        raise ValueError("동기화 기준과 Git 원문이 다릅니다. 변경 경로: " + ", ".join(conflicts))
    check_pages((set(entries) | set(notes)) - {name for name in changes if changes[name] is None})
    return changes, baseline


@contextlib.contextmanager
def sync_lock(state, publish):
    if not publish:
        yield
        return
    state.parent.mkdir(parents=True, exist_ok=True, mode=0o700)
    with state.with_suffix(state.suffix + ".lock").open("a") as handle:
        fcntl.flock(handle, fcntl.LOCK_EX | fcntl.LOCK_NB)
        yield


def save_state(path, values):
    with tempfile.NamedTemporaryFile("w", dir=path.parent, delete=False) as result:
        json.dump(values, result, ensure_ascii=False, sort_keys=True)
        result.flush()
        os.fsync(result.fileno())
    os.replace(result.name, path)


def publish_blog(repo, revision, changes, entries):
    with tempfile.TemporaryDirectory() as tmp:
        work = Path(tmp) / "blog"
        git(repo, "worktree", "add", "--quiet", "--detach", str(work), revision)
        try:
            for name, data in changes.items():
                path = "content/" + name
                if data is None:
                    git(work, "update-index", "--force-remove", "--", path)
                else:
                    blob = git(work, "hash-object", "-w", "--stdin", data=data).decode().strip()
                    mode = entries.get(name, ("100644", None))[0]
                    git(work, "update-index", "--add", "--cacheinfo", mode, blob, path)
            git(work, "commit", "--quiet", "-m", "Sync public notes from Obsidian")
            revision = oid(work, "HEAD")
            git(work, "push", "origin", "HEAD:refs/heads/master")
        finally:
            git(repo, "worktree", "remove", "--force", str(work))
    return revision


def update_local(repo, vault):
    notes = snapshot(vault)
    entries = contents(repo, "HEAD")
    check_pages(set(entries) | set(notes))
    content = repo / "content"
    pending = []
    for name, data in notes.items():
        target = content / name
        if target.is_symlink() or target.resolve() != target:
            raise ValueError(f"로컬 대상 경로에 외부 연결이 있습니다: {name}")
        if target.exists():
            current = target.read_bytes()
            if current == data:
                continue
            if blob_id(current) != entries.get(name, (None, None))[1]:
                raise ValueError(f"로컬 편집을 먼저 확인하세요: {name}")
        elif name in entries:
            raise ValueError(f"로컬에서 삭제한 노트를 먼저 확인하세요: {name}")
        pending.append((target, data))
    for target, data in pending:
        target.parent.mkdir(parents=True, exist_ok=True)
        with tempfile.NamedTemporaryFile("wb", dir=target.parent, delete=False) as tmp:
            tmp.write(data)
            if target.exists():
                os.fchmod(tmp.fileno(), target.stat().st_mode & 0o777)
        os.replace(tmp.name, target)
    print(f"Local content updated: {len(pending)} notes.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--local", action="store_true", help="copy notes to the local blog checkout only (legacy Mac command)")
    parser.add_argument("--vault", type=Path, default=Path(os.getenv("OBSIDIAN_VAULT", icloud_vault())))
    parser.add_argument("--kl", type=Path, default=BLOG.parent / "knowledge-lab")
    parser.add_argument("--publish", action="store_true", help="commit and push both repositories; default is preview")
    parser.add_argument("--initialize-state", metavar="BLOG_SHA", help="record this reviewed remote master as a local baseline without publishing")
    parser.add_argument("--delete-month", action="append", default=[], metavar="YYYY-MM")
    parser.add_argument("--state", type=Path, help="local baseline, by default under the blog Git directory")
    args = parser.parse_args()
    if args.local:
        if args.publish or args.initialize_state or args.delete_month:
            raise ValueError("--local은 발행·초기화·삭제 옵션과 함께 쓸 수 없습니다.")
        update_local(BLOG, args.vault.expanduser().resolve())
        return
    helper = args.kl.resolve() / "scripts/sync_shdkej_content.py"
    if not helper.is_file():
        raise ValueError("동기화 도구가 있는 Knowledge Lab checkout을 --kl에 지정하세요.")
    common = Path(os.fsdecode(git(BLOG, "rev-parse", "--git-common-dir")).strip())
    state_path = args.state or (BLOG / common / "obsidian-sync-state.json")
    vault = args.vault.expanduser().resolve()
    if args.initialize_state and (args.publish or args.delete_month):
        raise ValueError("--initialize-state는 단독으로 실행하세요.")
    with sync_lock(state_path, args.publish or bool(args.initialize_state)):
        git(BLOG, "fetch", "--quiet", "origin", "+refs/heads/master:" + REF)
        revision = oid(BLOG, REF)
        state = json.loads(state_path.read_text()) if state_path.exists() else {}
        if state and state.get("vault") != str(vault):
            raise ValueError("저장된 발행 기준이 다른 볼트에 연결되어 있습니다.")
        notes = snapshot(vault)
        entries = contents(BLOG, revision)
        if args.initialize_state:
            if state_path.exists() or revision != args.initialize_state:
                raise ValueError("기준 파일이 이미 있거나 검토한 master revision이 변경되었습니다.")
            plan(notes, entries, {}, True, [])
            baseline = {name: entries[name][1] for name in notes if name in entries}
            save_state(state_path, {"vault": str(vault), "files": baseline})
            print(f"Local baseline saved for {len(baseline)} existing notes at {revision}.")
            return
        if args.publish and not state:
            raise ValueError("--initialize-state에 검토한 전체 master SHA를 지정해 최초 기준을 먼저 기록하세요.")
        changes, baseline = plan(notes, entries, state.get("files", {}), not state and not args.publish, args.delete_month)
        print(f"Blog master {revision}")
        for name, data in changes.items():
            print("D" if data is None else ("M" if name in entries else "A"), name)
        print(f"Blog changes: {len(changes)}", flush=True)
        if args.publish:
            if snapshot(vault) != notes:
                raise ValueError("검사 후 볼트가 바뀌었습니다. 다시 실행하세요.")
            if changes:
                revision = publish_blog(BLOG, revision, changes, entries)
            git(BLOG, "fetch", "--quiet", "origin", "+refs/heads/master:" + REF)
            if revision != oid(BLOG, REF):
                raise ValueError("실행 중 master가 변경되었습니다. 예약 작업을 다시 실행하세요.")
            save_state(state_path, {"vault": str(vault), "files": baseline})
        command = [sys.executable, str(helper), "--blog", str(BLOG), "--kl", str(args.kl.resolve())]
        if args.publish:
            command.append("--publish")
        subprocess.run(command, check=True)
        if not args.publish and changes:
            print("미리보기의 KL 비교 기준은 현재 공개된 master입니다. 발행 후 새 master를 반영합니다.")


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, subprocess.CalledProcessError) as error:
        print(error, file=sys.stderr)
        sys.exit(1)
