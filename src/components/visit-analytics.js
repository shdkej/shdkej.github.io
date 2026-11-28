"use client";

import React, { useEffect, useState } from "react";

const app = "blog";
const choiceKey = app + ".posthogConsent.v1";
const sessionKey = app + ".posthogSession.v1";
const projectKey = "phc_md5jBTe5oiybEc6WsziJS36ZmwLs9ie6jZjZyaoTutHd";
let countedPath = null;

function privacyBlocked() {
  return navigator.doNotTrack === "1" || navigator.globalPrivacyControl === true;
}

function recordView(pathname) {
  try {
    if (privacyBlocked() || localStorage.getItem(choiceKey) !== "yes" || pathname === countedPath) return;
    const now = Date.now();
    const saved = JSON.parse(sessionStorage.getItem(sessionKey) || "null");
    const id = saved && now >= saved.last && now - saved.last < 30 * 60 * 1000
      ? saved.id : crypto.randomUUID();
    sessionStorage.setItem(sessionKey, JSON.stringify({ id, last: now }));
    countedPath = pathname;
    void fetch("https://us.i.posthog.com/i/v0/e/", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      credentials: "omit",
      referrerPolicy: "no-referrer",
      keepalive: true,
      body: JSON.stringify({
        api_key: projectKey, event: "$pageview", uuid: crypto.randomUUID(), distinct_id: id,
        properties: {
          app_id: app, $session_id: id, $process_person_profile: false, $geoip_disable: true,
          traffic_kind: navigator.webdriver ? "synthetic" : "user",
        },
      }),
    }).catch(() => {});
  } catch { /* Analytics is optional when browser storage is unavailable. */ }
}

export default function VisitAnalytics({ pathname }) {
  const [enabled, setEnabled] = useState(false);
  const [available, setAvailable] = useState(false);
  useEffect(() => {
    function sync() {
      try {
        const allowed = !privacyBlocked() && localStorage.getItem(choiceKey) === "yes";
        setAvailable(!privacyBlocked());
        setEnabled(allowed);
        if (allowed) recordView(pathname);
        else {
          sessionStorage.removeItem(sessionKey);
          countedPath = null;
        }
      } catch { setAvailable(false); }
    }
    sync();
    window.addEventListener("storage", sync);
    return () => window.removeEventListener("storage", sync);
  }, [pathname]);

  function choose(event) {
    const yes = event.target.checked && !privacyBlocked();
    try {
      localStorage.setItem(choiceKey, yes ? "yes" : "no");
      setEnabled(yes);
      if (yes) recordView(pathname);
      else {
        sessionStorage.removeItem(sessionKey);
        countedPath = null;
      }
    } catch { setAvailable(false); }
  }

  return (
    <details>
      <summary>방문 통계 설정</summary>
      <label>
        <input type="checkbox" checked={enabled} disabled={!available} onChange={choose} />
        PostHog(미국)에 익명 방문 통계 전송 허용
      </label>
      <p>페이지를 열 때 앱 이름과 임시 방문 ID를 보냅니다. ID는 이 탭에서만 사용하며 30분 동안 활동이 없으면 새로 발급합니다. 선택을 해제하면 전송을 중단합니다.</p>
    </details>
  );
}
