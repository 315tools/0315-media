"""연결 확인(읽기 전용): 각 채널 토큰으로 계정 정보와 남은 발행 한도를 조회한다. 게시물은 올리지 않는다."""
from __future__ import annotations

import json
import os
import sys

import requests

from common import ROOT, load_config, now_kst

GRAPH = "https://graph.instagram.com"


def main() -> int:
    cfg = load_config()
    bad = 0
    report = {"checked_at": now_kst().isoformat(), "accounts": {}}
    for key, ch in cfg["channels"].items():
        tok, uid = os.environ.get(ch["token_secret"], ""), os.environ.get(ch["user_id_secret"], "")
        if not tok or not uid:
            print(f"[{key}] {ch['ig_username']}: Secrets 없음")
            bad += 1
            continue
        me = requests.get(f"{GRAPH}/me", params={"fields": "user_id,username,account_type,followers_count,media_count", "access_token": tok}, timeout=30).json()
        if "error" in me:
            print(f"[{key}] {ch['ig_username']}: 토큰 오류 → {me['error'].get('message')}")
            bad += 1
            continue
        ok_user = me.get("username") == ch["ig_username"]
        ok_id = str(me.get("user_id")) == uid
        lim = requests.get(f"{GRAPH}/{uid}/content_publishing_limit",
                           params={"fields": "quota_usage,config", "access_token": tok}, timeout=30).json()
        quota = (lim.get("data") or [{}])[0]
        print(f"[{key}] {me.get('username')} ({me.get('account_type')}) "
              f"아이디일치={'O' if ok_user else 'X'} 사용자ID일치={'O' if ok_id else 'X'} "
              f"오늘사용={quota.get('quota_usage', '?')} 한도={quota.get('config', {}).get('quota_total', '?')}"
              + (f" 한도조회오류={lim['error'].get('message')}" if "error" in lim else ""))
        report["accounts"][key] = {"username": me.get("username"), "followers": me.get("followers_count"),
                                   "posts": me.get("media_count"), "quota_used": quota.get("quota_usage")}
        print(f"    팔로워 {me.get('followers_count')} · 게시물 {me.get('media_count')}")
        # 최근 게시물 시각·캡션 첫 부분(중복 발행 점검용, 읽기 전용)
        med = requests.get(f"{GRAPH}/{uid}/media", params={"fields": "id,timestamp,caption", "limit": 40, "access_token": tok}, timeout=30).json()
        report["accounts"][key]["recent"] = [
            {"id": m.get("id"), "at": m.get("timestamp"), "cap": (m.get("caption") or "").split("\n\n")[1][:40] if "\n\n" in (m.get("caption") or "") else (m.get("caption") or "")[:40]}
            for m in med.get("data", [])]
        if not (ok_user and ok_id):
            bad += 1
    (ROOT / "reports").mkdir(exist_ok=True)
    (ROOT / "reports" / "accounts.json").write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print("결과:", "전부 정상" if bad == 0 else f"문제 {bad}건")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
