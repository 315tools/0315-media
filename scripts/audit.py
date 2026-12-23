"""계정 성과·게시물 전체 목록 조회(읽기 전용) → reports/media.json, reports/insights.json

게시물을 올리거나 지우지 않는다. 권한이 없는 항목은 오류 문구만 기록한다.
"""
from __future__ import annotations

import json
import os
import sys
from datetime import timedelta

import requests

from common import ROOT, load_config, now_kst

GRAPH = "https://graph.instagram.com"
FIELDS = "id,timestamp,caption,media_type,media_product_type,permalink,like_count,comments_count"


def get(url: str, **params) -> dict:
    try:
        return requests.get(url, params=params, timeout=40).json()
    except (requests.RequestException, ValueError) as e:
        return {"error": {"message": type(e).__name__}}  # 주소에 토큰이 들어 있어 예외 원문은 남기지 않는다


def all_media(uid: str, tok: str) -> tuple[list[dict], str | None]:
    out, after = [], None
    for _ in range(40):
        p = {"fields": FIELDS, "limit": 50, "access_token": tok}
        if after:
            p["after"] = after
        d = get(f"{GRAPH}/{uid}/media", **p)
        if "error" in d:
            return out, d["error"].get("message")
        out += [{**{k: m.get(k) for k in FIELDS.split(",")}, "caption": (m.get("caption") or "")[:400]} for m in d.get("data", [])]
        after = d.get("paging", {}).get("cursors", {}).get("after")
        if not after or not d.get("paging", {}).get("next"):
            break
    return out, None


def main() -> int:
    cfg, now = load_config(), now_kst()
    media, ins = {"at": now.isoformat()}, {"at": now.isoformat()}
    for key, ch in cfg["channels"].items():
        tok, uid = os.environ.get(ch["token_secret"], ""), os.environ.get(ch["user_id_secret"], "")
        if not tok or not uid:
            continue
        me = get(f"{GRAPH}/me", fields="username,followers_count,media_count", access_token=tok)
        items, err = all_media(uid, tok)
        media[key] = {"username": ch["ig_username"], "media_count": me.get("media_count"), "listed": len(items), "error": err, "items": items}
        rec = {"username": ch["ig_username"], "followers": me.get("followers_count"), "posts": me.get("media_count"), "days30": {}}
        for metric in ("views", "reach", "total_interactions", "profile_links_taps"):
            d = get(f"{GRAPH}/{uid}/insights", metric=metric, period="day", metric_type="total_value",
                    since=int((now - timedelta(days=29)).timestamp()), until=int(now.timestamp()), access_token=tok)
            rec["days30"][metric] = d["error"].get("message") if "error" in d else ((d.get("data") or [{}])[0].get("total_value") or {}).get("value")
        ins[key] = rec
        print(key, rec, "목록", len(items), err or "")
    (ROOT / "reports").mkdir(exist_ok=True)
    for name, d in (("media", media), ("insights", ins)):
        (ROOT / "reports" / f"{name}.json").write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
