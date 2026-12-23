"""상품 번호(품번) 한 줄로 관리: 상품 1개 = 번호 1개, 세 채널 공통, 0001부터 이어짐.

- config/product_codes.json : {"쿠팡 상품번호": ["0001", ...]}  첫 번째가 대표 번호.
  예전에 같은 상품이 두 번 소개돼 번호가 2개인 것은 둘 다 남긴다(이미 올라간 사진 속 번호가 그대로 통하도록).
- 새 상품: from codes import code_for; code_for("8423358775") → 이미 있으면 그 번호, 없으면 다음 번호를 만들어 저장.
- python scripts/codes.py  : 모든 post.json 의 상품에 번호를 채운다(여러 번 실행해도 안전).
"""
from __future__ import annotations

import json
import re

from common import ROOT, iter_posts, load_config, publish_time, save_post

FILE = ROOT / "config" / "product_codes.json"


def pid_of(prod: dict) -> str:
    m = re.search(r"/products/(\d+)", prod.get("coupang_url", ""))
    return m.group(1) if m else ""


def load() -> dict[str, list[str]]:
    return json.loads(FILE.read_text(encoding="utf-8")) if FILE.exists() else {}


def save(d: dict[str, list[str]]) -> None:
    d = dict(sorted(d.items(), key=lambda kv: kv[1][0]))
    FILE.write_text(json.dumps(d, ensure_ascii=False, indent=0) + "\n", encoding="utf-8")


def _next(d: dict[str, list[str]]) -> str:
    return f"{max((int(c) for v in d.values() for c in v), default=0) + 1:04d}"


def code_for(pid) -> str:
    d, pid = load(), str(pid)
    if pid not in d:
        d[pid] = [_next(d)]
        save(d)
    return d[pid][0]


def backfill() -> int:
    cfg, d = load_config(), load()
    posts = sorted(iter_posts(), key=lambda x: publish_time(x[1], cfg))
    for _, post in posts:  # 이미 사진·본문에 찍힌 번호를 먼저 등록
        for prod in post.get("products", []):
            pid, c = pid_of(prod), prod.get("code")
            if pid and c and c not in d.setdefault(pid, []):
                d[pid].append(c)
    changed = 0
    for path, post in posts:
        dirty = False
        for prod in post.get("products", []):
            pid = pid_of(prod)
            if not pid or prod.get("code"):
                continue
            if not d.get(pid):
                d[pid] = [_next({k: v for k, v in d.items() if v})]
            prod["code"], dirty = d[pid][0], True
        if dirty:
            save_post(path, post)
            changed += 1
    save({k: v for k, v in d.items() if v})
    return changed


if __name__ == "__main__":
    n = backfill()
    print(f"번호를 채운 게시물 {n}개, 등록된 상품 {len(load())}개")
