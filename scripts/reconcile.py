"""reports/media.json(실제 인스타 게시물)과 post.json 을 맞춘다.

인스타가 오류를 돌려줬지만 실제로는 올라간 게시물을 '발행됨'으로 바로잡는다. 인스타에는 아무것도 쓰지 않는다.
"""
import json

from common import ROOT, iter_posts, load_config, save_post
from publish import build_caption, same_caption

cfg = load_config()
media = json.loads((ROOT / "reports" / "media.json").read_text(encoding="utf-8"))
fixed = 0
for path, post in iter_posts():
    if post.get("status") != "failed":
        continue
    live = [m for m in media[post["channel"]]["items"] if same_caption(m["caption"], build_caption(post, cfg))]
    if live:
        first = min(live, key=lambda m: m["timestamp"])
        post["status"] = "published"
        post["result"] = {"media_id": first["id"], "published_at": first["timestamp"], "copies": len(live),
                          "note": "인스타 오류 응답 뒤 실제로는 올라가 있어 상태를 바로잡음"}
        save_post(path, post)
        fixed += 1
print("바로잡은 게시물", fixed)
