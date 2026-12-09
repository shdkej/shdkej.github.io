# WIKI WEB PAGE MADE BY USING GATSBY

- [ ] 수정기록을 바로 보여주면 좋겠다. 옆에 숫자를 단다던지 해서
- [ ] 마크다운을 jsx로 변환하는 것을 푸시할때 자동으로 되게 해서(정규식 이용)
      리액트는 jsx로 이용하면 되겠다
- [ ] 그래프 연결해서 보여줄 수 있으면 좋겠다
- [x] index 페이지 없애기
  - 지금의 tag 페이지가 사실상 index 의 역할을 할 수 있다
- [ ] 위키 링크 앞에 #을 붙이고 #글자를 파싱
- [ ] # 을 잘 파싱해서 정리해서 페이지를 제공해주면 좋겠다
- [ ] 내부 링크는 글자끼리 안붙게 하고, 외부 링크는 새 탭으로 열리도록
- [ ] 내부 링크와 외부 링크 색깔을 구분해야할까
- [ ] 일반 글자들은 각 줄마다 띄워지게 하고, 코드나 인용문은 붙어있도록
- [ ] archive된 상태의 글 제공

소개

- 접근성 상태
- 웹 표준 상태
- 언어 제공

노트 수정된지 오래 된 것도 확인해야겠다

블로그 크리에이티브 커먼즈 확인

## 아이폰 Obsidian 노트 발행

아이폰에서 iCloud Drive의 Obsidian `Main` 볼트를 편집합니다. iCloud 파일이 내려받아진 Mac 또는 Windows의 WSL에서 Python 3.9 이상과 Git을 사용해 블로그와 Knowledge Lab에 반영합니다. 일정을 등록하는 호스트가 블로그 `master`와 KL `main`에 push할 수 있어야 합니다.

`mig.sh`는 `1.Fundamental`부터 `7.Idea`까지의 기존 일곱 주제 폴더와 볼트 루트의 `YYYY-MM.md`를 읽습니다. `8.Meta`가 있으면 해당 폴더도 읽습니다. 주제 폴더의 일반 Markdown 파일만 원래 구조로 복사하고 숨김 파일과 폴더는 제외합니다. 다른 폴더와 첨부파일은 동기화 범위 밖입니다. 기존 블로그의 첨부파일은 계속 원래 위치에 있습니다.

1. 실파일이 준비된 볼트로 변경 파일 이름을 확인합니다.

   ```sh
   bash mig.sh --vault "/path/to/Main" --kl "../knowledge-lab"
   ```

2. 첫 실행에 한해 미리보기가 표시한 전체 master SHA를 기준으로 등록합니다. Git에 이미 있는 노트의 버전을 로컬 Git 디렉터리에 저장합니다. 이 명령은 원격에 쓰지 않습니다.

   ```sh
   bash mig.sh --vault "/path/to/Main" --kl "../knowledge-lab" --initialize-state FULL_MASTER_SHA
   ```

3. 아래 명령을 수동으로 실행하거나 예약 작업에 등록합니다. 같은 작업을 재실행하면 공개된 내용과 두 저장소를 다시 대조합니다. Mac에서 `--vault`를 생략하면 홈 폴더의 iCloud Obsidian `Documents/Main`을 사용합니다. WSL에서는 `--vault`에 실제로 마운트된 Windows iCloud Drive의 Main 경로를 지정합니다.

   ```sh
   bash mig.sh --vault "/path/to/Main" --kl "../knowledge-lab" --publish
   ```

경로를 명시한 명령은 기본으로 미리보기를 실행합니다. Mac에서 예전 방식대로 아무 인자 없이 실행하면 `--local`과 같이 현재 checkout의 `content/`만 갱신합니다. 원격 발행은 `--publish`로 실행합니다. `--publish`는 격리된 Git 작업 트리에서 블로그를 먼저 발행하고, 공개된 `master:content/`를 KL의 기존 수집 원장으로 전달합니다. 작업이 끝나면 깨끗한 기본 브랜치의 로컬 블로그와 KL checkout도 갱신합니다. 작업 중인 파일이나 로컬 커밋이 있으면 해당 checkout은 그대로 두고 경고를 표시합니다. Git에만 있는 변경은 유지하며 같은 노트를 양쪽에서 고쳤으면 중단합니다. 이때 두 문서를 대조해 원하는 내용을 양쪽에 보존한 뒤 다시 실행합니다. 공개 URL이 같은 서로 다른 파일, 내려받지 못한 노트, 비어 있는 노트, 충돌 사본도 발행 전에 확인합니다.

원본에서 사라진 파일은 예약 작업이 삭제하지 않습니다. 이미 동기화한 월별 노트의 삭제를 확인한 경우에만 `--delete-month YYYY-MM`을 추가해 미리본 뒤 같은 인수로 발행합니다. 주제 이동·병합은 원본 링크와 위키 매핑을 함께 검토합니다. 블로그 push 뒤 KL에서 중단되면 같은 명령으로 다시 시도합니다. 연결 구현의 회귀 검사는 `python3 -m unittest discover -s scripts -p 'test_sync_obsidian.py'`로 실행합니다.
