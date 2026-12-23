"""프로필 링크 페이지 생성 → docs/<slug>/index.html

지금까지 소개한 상품 전부를 한 페이지에 모아 번호(품번)로 찾게 한다. 번호는 scripts/codes.py 가 관리(상품 1개 = 번호 1개).
세 채널 주소는 그대로 두고, 상품 목록·번호는 같다. 링크만 그 채널의 파트너스 링크를 우선 쓴다(실적이 채널별로 나뉘도록).
페이지에 다른 채널 이름은 적지 않는다(사용자 결정: 채널끼리 같은 운영자로 보이지 않게).
"""
from __future__ import annotations

import html

from codes import load as load_codes, pid_of
from common import DOCS, ROOT, iter_posts, load_config, now_kst, publish_time

THUMBS = DOCS / "thumbs"
CIRCLED = "⓪①②③④⑤⑥⑦⑧⑨"

PAGE = """<!doctype html><html lang="ko"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex">
<title>{title} · 상품 모음</title>
<style>
:root{{--bg:#f4f5f2;--card:#fff;--fg:#15171a;--muted:#5f6662;--line:#dcdfd9;--accent:{accent};--on:{on}}}
@media (prefers-color-scheme:dark){{:root{{--bg:#111312;--card:#1a1d1b;--fg:#ecefea;--muted:#9aa29d;--line:#2d322f}}}}
*{{box-sizing:border-box}}body{{margin:0;background:var(--bg);color:var(--fg);font-family:system-ui,-apple-system,"Apple SD Gothic Neo","Noto Sans KR",sans-serif;line-height:1.45}}
main{{max-width:620px;margin:0 auto;padding:20px 16px 48px}}
h1{{font-size:22px;margin:0}} .handle{{color:var(--muted);margin:2px 0 12px;font-size:14px}}
.ad{{border:1px solid var(--line);border-radius:8px;padding:8px 12px;font-size:12.5px;margin-bottom:12px}}
.bar{{position:sticky;top:0;background:var(--bg);padding:8px 0 10px;z-index:2}}
.bar input{{width:100%;font-size:17px;padding:13px 14px;border:2px solid var(--fg);border-radius:10px;background:var(--card);color:var(--fg)}}
.row{{display:flex;justify-content:space-between;align-items:center;margin-top:8px;font-size:13px;color:var(--muted)}}
.row button{{font:inherit;color:var(--fg);background:none;border:1px solid var(--line);border-radius:8px;padding:7px 11px;cursor:pointer}}
ul{{list-style:none;margin:0;padding:0;display:grid;gap:8px}}
a.item{{display:grid;grid-template-columns:76px 1fr auto;gap:12px;align-items:center;background:var(--card);border:1px solid var(--line);border-radius:12px;padding:10px;color:inherit;text-decoration:none}}
.item img,.item .noimg{{width:76px;height:76px;object-fit:contain;background:#fff;border-radius:8px}}
.no{{display:inline-block;background:var(--accent);color:var(--on);font-weight:800;border-radius:6px;padding:1px 8px;font-size:15px;font-variant-numeric:tabular-nums}}
.name{{display:block;font-weight:600;margin-top:4px;word-break:keep-all;overflow-wrap:anywhere}} .when{{display:block;color:var(--muted);font-size:12.5px;margin-top:2px}}
.go{{font-size:13px;font-weight:700;white-space:nowrap}} .empty{{color:var(--muted);padding:24px 0;text-align:center}} [hidden]{{display:none!important}}
</style></head><body><main>
<h1>{title} 상품 모음</h1><p class="handle">@{ig}</p>
<div class="ad">{disclosure}</div>
<div class="bar"><input id="q" type="search" inputmode="search" placeholder="번호 검색 (예: {sample})" aria-label="상품 번호나 이름 검색">
<div class="row"><span id="n">상품 {count}개</span><button id="s" type="button">번호 낮은 순</button></div></div>
<ul id="l">
{items}
</ul><p class="empty" id="e" hidden>찾는 상품이 없어요. 번호 네 자리를 다시 확인해 주세요.</p>
</main><script>
var q=document.getElementById('q'),l=document.getElementById('l'),r=[].slice.call(l.children),asc=false;
function f(){{var t=q.value.trim().toLowerCase().replace(/^품번\\s*/,''),c=0,num=/^\\d{{1,4}}$/.test(t),p=('0000'+t).slice(-4);
r.forEach(function(x){{var ok=!t||(num?x.dataset.c.split(' ').indexOf(p)>=0:x.dataset.t.indexOf(t)>=0);x.hidden=!ok;if(ok)c++;}});
document.getElementById('n').textContent='상품 '+c+'개';document.getElementById('e').hidden=c>0;}}
q.addEventListener('input',f);
document.getElementById('s').addEventListener('click',function(){{asc=!asc;this.textContent=asc?'최신 순':'번호 낮은 순';r.reverse().forEach(function(x){{l.appendChild(x);}});}});
var m=/[?&]q=([^&]+)/.exec(location.search);if(m){{q.value=decodeURIComponent(m[1]);f();}}
</script></body></html>
"""
LOOK = {"A": ("#d7263d", "#fff"), "B": ("#ffe14d", "#16181c"), "C": ("#ff7a5c", "#1b1d22")}


def thumb(pid: str) -> str | None:
    """assets/products 의 대표 이미지를 작게 줄여 docs/thumbs 에 둔다."""
    out, src = THUMBS / f"{pid}.jpg", ROOT / "assets" / "products" / f"{pid}.jpg"
    if not out.exists() and src.exists():
        try:
            from PIL import Image
            THUMBS.mkdir(parents=True, exist_ok=True)
            im = Image.open(src).convert("RGB")
            im.thumbnail((200, 200))
            im.save(out, "JPEG", quality=80)
        except Exception as e:  # 사진이 없어도 페이지는 나와야 한다
            print(f"사진 축소 실패 {pid}: {type(e).__name__}")
    return f"../thumbs/{pid}.jpg" if out.exists() else None


def build() -> list[str]:
    cfg, now, codes = load_config(), now_kst(), load_codes()
    prods: dict[str, dict] = {}
    for _, post in sorted(iter_posts(), key=lambda x: publish_time(x[1], cfg)):
        when = publish_time(post, cfg)
        # 예정 시각이 지난 글의 상품은 모두 싣는다(발행 기록이 잘못돼도 링크가 빠지지 않게)
        if post.get("status") != "published" and when > now:
            continue
        for p in post.get("products", []):
            pid = pid_of(p)
            if not pid or not p.get("affiliate_url") or pid not in codes:
                continue
            d = prods.setdefault(pid, {"name": p["name"], "links": {}, "refs": {}})
            d["name"], d["links"][post["channel"]] = p["name"], p["affiliate_url"]
            tag = f"{when.month}/{when.day} {'저녁' if when.hour >= 17 else '점심'} {CIRCLED[p['no']] if p['no'] < 10 else p['no']}"
            d["refs"].setdefault(post["channel"], []).append(tag)
    order = sorted(prods, key=lambda k: codes[k][0], reverse=True)
    out = []
    for key, ch in cfg["channels"].items():
        rows = []
        for pid in order:
            d, cs = prods[pid], codes[pid]
            url = d["links"].get(key) or next(iter(d["links"].values()))
            refs = " · ".join(d["refs"].get(key, [])[-3:][::-1])
            pic = thumb(pid)
            image = f'<img src="{pic}" alt="" width="76" height="76" loading="lazy">' if pic else '<span class="noimg"></span>'
            text = html.escape((d["name"] + " " + " ".join(d["refs"].get(key, []))).lower(), quote=True)
            rows.append(f'<li data-c="{" ".join(cs)}" data-t="{text}"><a class="item" href="{html.escape(url, quote=True)}" rel="sponsored nofollow">{image}'
                        f'<span><span class="no">{" · ".join(cs)}</span><span class="name">{html.escape(d["name"])}</span>'
                        f'{f"""<span class="when">{refs}</span>""" if refs else ""}</span><span class="go">보기 →</span></a></li>')
        accent, on = LOOK[key]
        page = PAGE.format(title=html.escape(ch["title"]), ig=ch["ig_username"], accent=accent, on=on, count=len(rows),
                           sample=codes[order[0]][0] if order else "0001",
                           disclosure=html.escape(cfg["disclosure"].replace("[광고] ", "광고 · ")), items="\n".join(rows))
        target = DOCS / ch["slug"] / "index.html"
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(page, encoding="utf-8")
        out.append(f"{target} 상품 {len(rows)}개")
    return out


if __name__ == "__main__":
    print("\n".join(build()))
