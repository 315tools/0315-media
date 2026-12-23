"""게시물 폴더의 reel.json → reel.mp4(1080x1920, 약 10초) + cover.jpg, post.json 에 video·cover 기록.

사용: python scripts/reel.py docs/posts/<날짜>/A2 [폴더 ...]     (Playwright + Chromium + ffmpeg)

reel.json
{"style": "A|B|C", "scenes": [
  {"type":"hook",  "tag":"짧은 꼬리표", "title":"첫 화면 큰 글자(<br>, <em>강조</em>)", "sub":"한 줄 보충", "pids":["상품번호", ...](선택)},
  {"type":"fact",  "label":"무엇", "value":"32%", "note":"한 줄 설명", "src":"출처"},
  {"type":"poll",  "title":"질문", "options":["1번", "2번", "3번", "4번"], "pid":"마지막 보기 상품번호"},
  {"type":"prod",  "pid":"상품번호", "name":"상품명", "point":"좋은 점 한 줄", "meta":"3만원대 · 로켓배송"},
  {"type":"cta",   "title":"마지막 화면 글자", "pids":["상품번호", ...]}]}
각 장면에 "sec"(초)를 넣으면 길이를 바꿀 수 있다. 품번은 config/product_codes.json 에서 자동으로 붙는다.
인스타 화면 버튼에 가리지 않도록 글자는 위 250px, 아래 400px, 오른쪽 130px 을 비운다. 광고 표시는 영상 내내 보인다.
배경음은 이 스크립트가 직접 만든 단순한 리듬이라 저작권 문제가 없다.
"""
from __future__ import annotations

import base64
import json
import subprocess
import sys
import tempfile
import wave
from pathlib import Path

from codes import code_for
from common import ROOT, save_post

W, H, FPS = 1080, 1920, 30
SEC = {"hook": 2.4, "fact": 2.2, "poll": 5.0, "prod": 2.3, "cta": 2.6}
AD = "광고 · 쿠팡 파트너스 활동으로 수수료를 제공받습니다"
THEME = {  # 채널마다 다른 느낌: 배경, 글자, 강조, 카드, 카드글자, 띠배경, 띠글자
    "A": ("#ffffff", "#14181f", "#d7263d", "#eef2f7", "#14181f", "#0f2a4a", "#ffffff"),
    "B": ("#ffe14d", "#16181c", "#e0245e", "#ffffff", "#16181c", "#16181c", "#ffffff"),
    "C": ("#1b1d22", "#ffffff", "#ffe14d", "#2c3038", "#ffffff", "#ffffff", "#111111"),
}
HANDLE = {"A": "@0315news", "B": "@0315_zzal", "C": "@0315_pick"}


def img(pid: str) -> str:
    b = (ROOT / "assets" / "products" / f"{pid}.jpg").read_bytes()
    return "data:image/jpeg;base64," + base64.b64encode(b).decode()


def scene(s: dict, first: bool) -> str:
    t, pop = s["type"], (lambda i: "" if first else f'style="--d:{i * .12:.2f}s"')
    pics = lambda ids: '<div class="pics">' + "".join(  # noqa: E731
        f'<figure class="in" style="--d:{.1 + i * .12:.2f}s"><img src="{img(p)}"><figcaption>{code_for(p)}</figcaption></figure>' for i, p in enumerate(ids)) + "</div>"
    if t == "hook":
        return (f'<div class="tag">{s["tag"]}</div><h1>{s["title"]}</h1><p class="sub in" style="--d:.35s">{s.get("sub", "")}</p>'
                + (pics(s["pids"]) if s.get("pids") else ""))
    if t == "fact":
        return (f'<p class="label in" {pop(0)}>{s["label"]}</p><div class="value zoom">{s["value"]}</div>'
                f'<p class="note in" {pop(3)}>{s["note"]}</p><p class="src">{s.get("src", "")}</p>')
    if t == "poll":
        o = s["options"]
        rows = "".join(f'<div class="opt in" style="--d:{.35 + i * .45:.2f}s"><b>{i + 1}</b><span>{x}</span>'
                       + (f'<img src="{img(s["pid"])}">' if s.get("pid") and i == len(o) - 1 else "") + "</div>" for i, x in enumerate(o))
        return f'<h2>{s["title"]}</h2>{rows}<p class="note in" style="--d:2.4s">👇 댓글에 번호만 남겨주세요</p>'
    if t == "prod":
        return (f'<div class="code in" {pop(0)}>품번 {code_for(s["pid"])}</div><div class="photo zoom"><img src="{img(s["pid"])}"></div>'
                f'<h2 class="in" {pop(1)}>{s["name"]}</h2><p class="note in" {pop(2)}>{s["point"]}</p><p class="meta in" {pop(3)}>{s.get("meta", "")}</p>')
    if t == "cta":
        return (f'<h2>{s["title"]}</h2>{pics(s["pids"])}<div class="btn zoom">프로필 링크 → 번호 검색</div>'
                '<p class="note in" style="--d:.5s">나중에 찾기 쉽게 저장해 두세요</p>')
    raise SystemExit(f"모르는 장면: {t}")


def html_of(spec: dict) -> tuple[str, float]:
    bg, fg, ac, card, cfg, bb, bf = THEME[spec["style"]]
    start, body = 0.0, ""
    for i, s in enumerate(spec["scenes"]):
        sec = float(s.get("sec", SEC[s["type"]]))
        body += f'<section class="{s["type"]}" data-a="{start}" data-b="{start + sec}">{scene(s, i == 0)}</section>'
        start += sec
    css = f"""*{{box-sizing:border-box;margin:0;padding:0}}html,body{{width:{W}px;height:{H}px;overflow:hidden}}
body{{background:{bg};color:{fg};font-family:'Noto Sans CJK KR','Noto Color Emoji',sans-serif;word-break:keep-all;position:relative}}
.ad{{position:absolute;left:0;right:0;top:250px;height:64px;background:{bb};color:{bf};font-size:29px;font-weight:700;display:grid;place-items:center;z-index:9}}
.bar{{position:absolute;left:0;top:314px;height:10px;background:{ac};width:100%;transform-origin:left;z-index:9}}
.who{{position:absolute;left:80px;bottom:400px;font-size:32px;font-weight:700;opacity:.6}}
section{{position:absolute;left:80px;right:130px;top:370px;bottom:470px;display:none;flex-direction:column;justify-content:center;gap:34px}}section.on{{display:flex}}
h1{{font-size:128px;line-height:1.12;font-weight:900;letter-spacing:-5px}}h2{{font-size:84px;line-height:1.17;font-weight:900;letter-spacing:-3px}}em{{font-style:normal;color:{ac}}}
.tag{{align-self:flex-start;background:{ac};color:{'#fff' if spec['style'] != 'C' else '#111'};font-size:42px;font-weight:900;padding:10px 26px;border-radius:12px}}
.sub,.note{{font-size:50px;line-height:1.35;font-weight:700}}.label{{font-size:62px;font-weight:900}}.value{{font-size:250px;line-height:1.02;font-weight:900;letter-spacing:-10px;color:{ac};white-space:nowrap}}
.src{{font-size:28px;opacity:.65;font-weight:600}}.meta{{font-size:42px;font-weight:800;opacity:.8}}
.pics{{display:flex;gap:24px}}.pics figure{{flex:1;max-width:274px;background:{card};color:{cfg};border-radius:24px;padding:12px;text-align:center}}
.pics img{{width:100%;aspect-ratio:1;object-fit:contain;background:#fff;border-radius:16px;display:block}}.pics figcaption{{font-size:46px;font-weight:900;margin-top:6px}}
.photo{{align-self:center;width:520px;height:520px;background:#fff;border-radius:40px;padding:30px;box-shadow:0 20px 50px rgba(0,0,0,.25)}}.photo img{{width:100%;height:100%;object-fit:contain}}
.code{{align-self:center;background:{ac};color:{'#fff' if spec['style'] != 'C' else '#111'};font-size:58px;font-weight:900;padding:10px 34px;border-radius:16px}}.prod{{text-align:center;gap:24px}}
.opt{{background:{card};color:{cfg};border:5px solid {fg};border-radius:26px;padding:22px 26px;display:flex;align-items:center;gap:24px;font-size:52px;font-weight:900;min-height:138px;letter-spacing:-1px}}
.opt b{{flex:none;width:80px;height:80px;border-radius:50%;background:{fg};color:{bg};display:grid;place-items:center}}.opt img{{margin-left:auto;width:96px;height:96px;object-fit:contain;background:#fff;border-radius:12px}}.poll{{gap:24px}}
.btn{{background:{ac};color:{'#fff' if spec['style'] != 'C' else '#111'};font-size:58px;font-weight:900;border-radius:24px;padding:32px;text-align:center}}
@keyframes in{{from{{opacity:0;transform:translateY(50px)}}to{{opacity:1;transform:none}}}}@keyframes zoom{{0%{{transform:scale(.7)}}65%{{transform:scale(1.06)}}100%{{transform:none}}}}
.in{{animation:in .35s cubic-bezier(.2,.8,.2,1) var(--d,0s) both paused}}.zoom{{animation:zoom .42s ease-out both paused}}"""
    js = f"""window.seek=t=>{{document.querySelectorAll('section').forEach(s=>{{const a=+s.dataset.a,b=+s.dataset.b,on=t>=a&&t<b;s.classList.toggle('on',on);
if(on)s.getAnimations({{subtree:true}}).forEach(x=>x.currentTime=(t-a)*1000);}});document.querySelector('.bar').style.transform='scaleX('+Math.min(1,t/{start})+')';}}"""
    return (f'<!doctype html><meta charset="utf-8"><style>{css}</style><div class="ad">{AD}</div><div class="bar"></div>{body}'
            f'<div class="who">{HANDLE[spec["style"]]}</div><script>{js}</script>'), start


def beat(path: Path, sec: float, style: str) -> None:
    import numpy as np
    sr, bpm = 44100, {"A": 100, "B": 118, "C": 110}[style]
    n, step = int(sr * sec), 60 / bpm / 2
    out, rng = np.zeros(n + sr), np.random.default_rng(3)
    notes = {"A": [220, 277.2, 329.6, 440], "B": [261.6, 329.6, 392, 523.3], "C": [196, 246.9, 293.7, 392]}[style]
    for i in range(int(sec / step)):
        p = int(i * step * sr)
        if i % 4 == 0:
            t = np.arange(int(.22 * sr)) / sr
            out[p:p + t.size] += .55 * np.sin(2 * np.pi * (52 * t + 9 * (1 - np.exp(-t * 28)))) * np.exp(-t * 14)
        if i % 2:
            t = np.arange(int(.05 * sr)) / sr
            out[p:p + t.size] += .06 * rng.standard_normal(t.size) * np.exp(-t * 90)
        t = np.arange(int(.4 * sr)) / sr
        f = notes[(i * 3) % 4] * (2 if i % 8 >= 6 else 1)
        out[p:p + t.size] += .16 * (np.sin(2 * np.pi * f * t) + .3 * np.sin(4 * np.pi * f * t)) * np.exp(-t * 9)
    out = out[:n]
    out[-int(.3 * sr):] *= np.linspace(1, 0, int(.3 * sr))
    with wave.open(str(path), "wb") as w:
        w.setnchannels(1), w.setsampwidth(2), w.setframerate(sr)
        w.writeframes((np.clip(out, -1, 1) * 30000).astype("<i2").tobytes())


def render(folder: Path) -> None:
    from playwright.sync_api import sync_playwright
    spec = json.loads((folder / "reel.json").read_text(encoding="utf-8"))
    page_html, sec = html_of(spec)
    with tempfile.TemporaryDirectory() as td, sync_playwright() as p:
        wav = Path(td) / "a.wav"
        beat(wav, sec, spec["style"])
        b = p.chromium.launch()
        pg = b.new_page(viewport={"width": W, "height": H})
        pg.set_content(page_html, wait_until="load")
        pg.evaluate("document.fonts.ready")
        over = pg.evaluate("""()=>[...document.querySelectorAll('section')].map((s,i)=>{s.classList.add('on');const r=s.scrollHeight>s.clientHeight+2||[...s.querySelectorAll('*')].some(e=>e.scrollWidth>s.clientWidth+2);s.classList.remove('on');return r?i+1:0}).filter(Boolean)""")
        if over:
            raise SystemExit(f"{folder}: 글자가 넘치는 장면 {over} → reel.json 문구를 줄이세요")
        pg.evaluate("seek(0.9)")
        pg.screenshot(path=str(folder / "cover.jpg"), type="jpeg", quality=90)
        ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "image2pipe", "-c:v", "mjpeg", "-r", str(FPS), "-i", "-", "-i", str(wav),
                               "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "128k", "-ar", "44100",
                               "-shortest", "-movflags", "+faststart", str(folder / "reel.mp4")], stdin=subprocess.PIPE)
        for f in range(int(sec * FPS)):
            pg.evaluate(f"seek({f / FPS})")
            ff.stdin.write(pg.screenshot(type="jpeg", quality=92))
        ff.stdin.close()
        if ff.wait():
            raise SystemExit("ffmpeg 실패")
        b.close()
    path = folder / "post.json"
    post = json.loads(path.read_text(encoding="utf-8"))
    post["video"], post["cover"] = "reel.mp4", "cover.jpg"
    save_post(path, post)
    print(folder, f"{sec:.1f}초", (folder / "reel.mp4").stat().st_size // 1024, "KB")


if __name__ == "__main__":
    for a in sys.argv[1:]:
        render(Path(a))
