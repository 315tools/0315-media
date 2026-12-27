"""2026-12-27(일, 특이한 상품의 날) 게시물 6개 → docs/posts/2026-12-27/{A,B,C,A2,B2,C2}
점심: 서울 아침 영하 12도, 오후부터 수도권 최대 7㎝ 눈·월요일 출근길 빙판 → 눈 오는 날 특이템
퇴근길(릴스): 2027년 정미년 '붉은 양의 해', 양띠 한정판 잇따라 → 양 모양 특이템
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from templates import (A_CSS, AD, B_CSS, C_CSS, DISC, ROOT, a_slide, c_foot, c_prod, code_for, img, page, write)  # noqa: E402,F401

DATE = "2026-12-27"
DL = "2026.12.27 (일)"
cat = json.loads((ROOT / "catalog" / f"{DATE}.json").read_text(encoding="utf-8"))


def link(pid, key):
    """catalog 에서 채널(key)용 파트너스 링크 찾기"""
    url = f"https://www.coupang.com/vp/products/{pid}"
    for u in cat.get("urls", []):
        if u["url"] == url and u["key"] == key and u["affiliate_url"]:
            return u["affiliate_url"]
    for s in cat["searches"].values():
        if s["key"] != key:
            continue
        for it in s["items"]:
            if str(it["productId"]) == str(pid) and it["affiliate_url"]:
                return it["affiliate_url"]
    raise SystemExit(f"링크 없음: {pid} {key}")


def prod(no, pid, name, key):
    return {"no": no, "name": name, "code": code_for(pid), "coupang_url": f"https://www.coupang.com/vp/products/{pid}",
            "affiliate_url": link(pid, key)}


SHOE, BRICK, GLOVE = "9653172152", "8384555460", "7728268992"
DOLL, LAMP, PILLOW = "9876212428", "9455099333", "9884971029"
N_SHOE = "니즈엠 미끄럼방지 신발 방수 커버 레인슈즈"
N_BRICK = "젠토이 블럭 메이커 이글루 만들기"
N_GLOVE = "희야홈 겨울 스마트 터치 기모 털 장갑 3종세트"
N_DOLL = "2027 정미년 양띠 애착인형 23cm"
N_LAMP = "잠자는 양 실리콘 무드등"
N_PILLOW = "양 모양 바디필로우 롱쿠션 120cm"
K = {p: code_for(p) for p in (SHOE, BRICK, GLOVE, DOLL, LAMP, PILLOW)}

# ═════════ A · 점심 12:00 — 오후부터 수도권 눈 ═════════
SRC1 = "출처: 경향신문(12/26) · 비건뉴스(12/27) — 기상청"
n = 5
a1 = [
    a_slide(1, n, """<div class="tag">생활 · 날씨</div>
<h1>오늘 오후<br>수도권 눈<br><span class="hl">최대 7㎝</span></h1>
<p class="lead">서울 아침 영하 12도<br>내일 출근길까지 이어져요</p>""", SRC1, DL),
    a_slide(2, n, """<h2>오늘(27일) <span class="hl">서울</span></h2>
<div class="fig"><div><small>아침 최저</small><strong>-12도</strong></div><div><small>낮 최고</small><strong>-3도</strong></div></div>
<div class="box">전국 아침 <b class="hl">-16~-4도</b><br>낮에도 -4~3도에 그쳐요</div>""", "출처: 경향신문(12/26) — 기상청", DL),
    a_slide(3, n, """<h2>눈은 <span class="hl">언제</span> 오나</h2>
<ul class="chk"><li>오후 3~6시 서울·인천·경기 서부<br>시간당 <span class="hl">1~3㎝</span></li><li>28일(월) 새벽 3~6시<br>서울·인천 또 시간당 <span class="hl">1~3㎝</span></li><li>수도권·강원 내륙 <span class="hl">2~7㎝</span></li></ul>""", "출처: 경향신문(12/26) — 기상청", DL),
    a_slide(4, n, """<h2>내일 아침 <span class="hl">빙판길</span></h2>
<ul class="chk"><li>눈 온 뒤 <span class="hl">도로 살얼음</span> 많아요</li><li>교량·고가도로·터널 입출구<br><span class="hl">속도 줄이고</span> 거리 넉넉히</li><li>걸을 땐 <span class="hl">미끄럼 방지</span> 신발로</li></ul>""", "출처: 비건뉴스(12/27) · 경향신문(12/26) — 기상청", DL),
    a_slide(5, n, f"""<h2>눈 오는 날 <span class="hl">특이템</span></h2>
<ol class="prod"><li><b>1</b><img src="{img(SHOE)}"><div>신발 방수 커버<span>품번 {K[SHOE]} · 미끄럼방지</span></div></li>
<li><b>2</b><img src="{img(BRICK)}"><div>이글루 블럭 메이커<span>품번 {K[BRICK]} · 눈벽돌 틀</span></div></li>
<li><b>3</b><img src="{img(GLOVE)}"><div>스마트 터치 장갑<span>품번 {K[GLOVE]} · 3종세트</span></div></li></ol>
<p class="lead" style="font-size:36px">🔗 프로필 링크 → 품번 검색</p>""", "", DL),
]
write(DATE, "A", a1, {
    "title": "오늘 오후 수도권 최대 7㎝ 눈, 서울 아침 영하 12도",
    "caption": f"""{DISC}

내일 아침 출근하는 친구한테 꼭 보내주세요 ❄️ [생활뉴스] 오늘 오후부터 수도권 눈, 최대 7㎝

· 27일(일) 서울 아침 최저 -12도, 낮 최고 -3도 / 전국 아침 -16~-4도
· 27~28일 서울·인천·경기, 강원 내륙·산지 눈 2~7㎝
· 오늘 오후 3~6시 서울·인천·경기 서부 시간당 1~3㎝
· 28일(월) 새벽 3~6시 서울·인천 다시 시간당 1~3㎝ — 출근길 빙판 주의
· 교량·고가도로·터널 입출구에선 속도 줄이고 안전거리 넉넉히 (기상청)

✔ 오늘 밤 미리 신발·장갑 챙겨두기

🔗 눈 오는 날 특이템: 품번 {K[SHOE]} · {K[BRICK]} · {K[GLOVE]} → 프로필 링크에서 번호 검색

출처: 경향신문(2026.12.26) · 비건뉴스(2026.12.27) — 기상청

#광고 #생활뉴스 #눈소식 #오늘날씨 #빙판길""",
    "products": [prod(1, SHOE, N_SHOE, "A"), prod(2, BRICK, N_BRICK, "A"), prod(3, GLOVE, N_GLOVE, "A")],
})

# ═════════ A2 · 퇴근길 18:00 — 2027 붉은 양의 해 (릴스) ═════════
SRC2 = "출처: 연합뉴스(12/22) · 뉴데일리(12/25)"
n = 5
a2 = [
    a_slide(1, n, """<div class="tag">생활 · 새해</div>
<h1>2027년은<br><span class="hl">붉은 양</span>의 해</h1>
<p class="lead">정미년(丁未年) 앞두고<br>양띠 한정판이 쏟아져요</p>""", SRC2, DL),
    a_slide(2, n, """<h2>편의점에도 <span class="hl">양띠</span></h2>
<div class="fig"><div><small>양띠 에디션 와인</small><strong>3만병</strong></div><div><small>가격</small><strong>1만2900원</strong></div></div>
<div class="box">GS25 디아블로 레드 양띠 에디션<br><b class="hl">1월 초</b>부터 한정 판매<br>춘식이 붉은 양 교통카드 5000원</div>""", "출처: 뉴데일리(12/25)", DL),
    a_slide(3, n, """<h2>과자·케이크도 <span class="hl">양</span></h2>
<div class="fig"><div><small>빅콘 레드벨벳</small><strong>80만봉</strong></div><div><small>키커바 레드벨벳</small><strong>30만개</strong></div></div>
<div class="box">크라운제과 한정판<br>스타벅스는 양 모양<br><b class="hl">'럭키 쉽 케이크'</b></div>""", "출처: 연합뉴스(12/22)", DL),
    a_slide(4, n, """<h2>띠 에디션은 <span class="hl">매년</span></h2>
<ul class="chk"><li>디아블로 띠 에디션<br>청룡·푸른 뱀·붉은 말 <span class="hl">모두 완판</span></li><li>화요 신년 에디션<br>올해로 <span class="hl">4번째</span></li><li>새해 선물로 <span class="hl">양 굿즈</span> 하나</li></ul>""", SRC2, DL),
    a_slide(5, n, f"""<h2>새해 맞이 <span class="hl">양 특이템</span></h2>
<ol class="prod"><li><b>1</b><img src="{img(DOLL)}"><div>양띠 애착인형<span>품번 {K[DOLL]} · 23cm</span></div></li>
<li><b>2</b><img src="{img(LAMP)}"><div>잠자는 양 무드등<span>품번 {K[LAMP]} · 실리콘</span></div></li>
<li><b>3</b><img src="{img(PILLOW)}"><div>양 바디필로우<span>품번 {K[PILLOW]} · 120cm</span></div></li></ol>
<p class="lead" style="font-size:36px">🔗 프로필 링크 → 품번 검색</p>""", "", DL),
]
write(DATE, "A2", a2, {
    "title": "2027년은 붉은 양의 해, 양띠 한정판 잇따라",
    "caption": f"""{DISC}

내년이 양띠인 친구한테 보내주세요 🐑 [생활뉴스] 2027년 정미년 '붉은 양의 해', 양띠 한정판 잇따라

· GS25 디아블로 레드 양띠 에디션 3만병 한정, 1만2900원 — 1월 초부터
· 카카오프렌즈 춘식이 붉은 양 교통카드 5000원
· 크라운제과 빅콘 레드벨벳 80만봉지·키커바 레드벨벳 30만개 한정
· 스타벅스 양 모양 '럭키 쉽 케이크'
· 디아블로 띠 에디션은 2024 청룡·2025 푸른 뱀·2026 붉은 말 모두 완판

✔ 새해 선물은 귀여운 양 하나로

🔗 새해 맞이 양 특이템: 품번 {K[DOLL]} · {K[LAMP]} · {K[PILLOW]} → 프로필 링크에서 번호 검색

출처: 연합뉴스(2026.12.22) · 뉴데일리(2026.12.25)

#광고 #생활뉴스 #2027 #양띠 #새해선물""",
    "products": [prod(1, DOLL, N_DOLL, "A"), prod(2, LAMP, N_LAMP, "A"), prod(3, PILLOW, N_PILLOW, "A")],
}, reel={"style": "A", "scenes": [
    {"type": "hook", "tag": "생활뉴스", "title": "내년 띠,<br><em>양</em>인 거<br>알았어?", "sub": "2027년 정미년 '붉은 양의 해'"},
    {"type": "fact", "label": "양띠 에디션 와인", "value": "3만병", "note": "GS25 한정 · 1만2900원",
     "src": "뉴데일리 12/25"},
    {"type": "fact", "label": "빅콘 레드벨벳 한정", "value": "80만봉", "note": "과자·케이크까지 붉은 양",
     "src": "연합뉴스 12/22"},
    {"type": "fact", "label": "지난 띠 에디션", "value": "완판", "note": "청룡·푸른 뱀·붉은 말 모두",
     "src": "연합뉴스 12/22"},
    {"type": "cta", "title": "새해 선물은<br><em>양 하나</em>", "pids": [DOLL, LAMP, PILLOW]},
]})


# ═════════ B · 투표 ═════════
def poll(q, sub, opts, last_photo):
    rows = ""
    for i, (t, e) in enumerate(opts, 1):
        ph = f'<div class="ph"><img src="{img(last_photo)}"></div>' if i == len(opts) else ""
        rows += f'<div class="o"><b>{i}</b><span>{t}<em>{e}</em></span>{ph}</div>\n'
    return page(B_CSS, f"""<div class="ad">{AD}</div>
<div class="q"><small>📊 오늘의 투표</small><h1>{q}</h1><p>{sub}</p></div>
<div class="opts">
{rows}</div>
<div class="foot"><span>👇 댓글에 번호로 투표</span><span>@0315_zzal</span></div>""")


write(DATE, "B", [poll("오후부터 눈 ❄️<br>나는 어떤 타입?", "수도권 최대 7㎝ · 경향신문 12/26",
                       [("창밖 보며 집콕", "눈은 보는 거지"), ("나가서 눈사람", "손 시려도 일단 고"),
                        ("내일 출근길 걱정", "벌써 한숨부터"), ("폰 들고 눈 사진", f"터치 장갑 · 품번 {K[GLOVE]}")], GLOVE)], {
    "title": "오후부터 수도권 눈, 나는 어떤 타입? 투표",
    "caption": f"""{DISC}

눈 오면 제일 먼저 사진 찍는 친구 태그 📸 오후부터 눈, 나는 어떤 타입?
댓글에 번호로 투표해주세요!

1️⃣ 창밖 보며 집콕
2️⃣ 나가서 눈사람
3️⃣ 내일 출근길 걱정
4️⃣ 폰 들고 눈 사진

※ 27~28일 수도권·강원 내륙 눈 2~7㎝, 서울 아침 -12도 (경향신문 12/26, 기상청)

🔗 4번 스마트 터치 장갑 품번 {K[GLOVE]} → 프로필 링크에서 번호 검색

#광고 #투표 #공감 #눈 #주말""",
    "products": [prod(1, GLOVE, N_GLOVE, "B")],
})

write(DATE, "B2", [poll("2027 붉은 양의 해 🐑<br>새해 첫 소원은?", "정미년 양띠 한정판 잇따라 · 연합뉴스 12/22",
                        [("돈 많이 벌기", "통장이 양털처럼 두둑"), ("건강하게 살기", "아프지만 말자"),
                         ("살 빼기", "올해도 1월 1일부터"), ("꿀잠 자기", f"양 무드등 · 품번 {K[LAMP]}")], LAMP)], {
    "title": "2027 붉은 양의 해, 새해 첫 소원 투표",
    "caption": f"""{DISC}

매년 새해 다짐하는 친구 태그 🐑 2027 붉은 양의 해, 새해 첫 소원은?
댓글에 번호로 투표해주세요!

1️⃣ 돈 많이 벌기
2️⃣ 건강하게 살기
3️⃣ 살 빼기
4️⃣ 꿀잠 자기

※ 2027년은 정미년(丁未年) '붉은 양의 해' — 식품·주류업계 양띠 한정판 잇따라 (연합뉴스 12/22)

🔗 4번 잠자는 양 무드등 품번 {K[LAMP]} → 프로필 링크에서 번호 검색

#광고 #투표 #공감 #양띠 #새해""",
    "products": [prod(1, LAMP, N_LAMP, "B")],
}, reel={"style": "B", "scenes": [
    {"type": "hook", "tag": "오늘의 투표", "title": "새해<br>첫 소원<br><em>몇 번?</em>", "sub": "2027년은 붉은 양의 해"},
    {"type": "poll", "title": "2027년 첫 소원은?", "options": ["돈 많이 벌기", "건강하게 살기", "살 빼기", "꿀잠 자기"], "pid": LAMP},
    {"type": "cta", "title": "4번 고른 분<br><em>양 세며 꿀잠</em>", "pids": [LAMP]},
]})

# ═════════ C · 상품소개 ═════════
NOTE = "12/27 쿠팡 검색 기준 · 가격은 바뀔 수 있어요"


def c_cover(hook, l1, l2, l3, pids):
    return page(C_CSS, f"""<div class="ad">{AD}</div>
<div class="hook"><span>{hook}</span></div>
<div class="big"><div style="font-size:140px">{l1}</div><div class="y" style="font-size:160px">{l2}</div><div style="font-size:190px">{l3}</div></div>
<div class="trio">{''.join(f'<img src="{img(p)}">' for p in pids)}</div>{c_foot()}""")


def c_howto(codes):
    return page(C_CSS, f"""<div class="ad">{AD}</div>
<div class="howto"><h2>구매 <span class="y">방법</span></h2>
<div class="step"><b>1</b><p>프로필 링크 클릭<small>@0315_pick 프로필 맨 위 링크</small></p></div>
<div class="step"><b>2</b><p>품번 검색<small>품번 {codes}</small></p></div>
<div class="step"><b>✓</b><p>저장해두고 살 때 꺼내보기<small>{NOTE}</small></p></div></div>{c_foot("")}""")


write(DATE, "C", [
    c_cover("오후부터 수도권 눈 ❄️", "눈 오는 날", "특이템", "BEST3", [SHOE, BRICK, GLOVE]),
    c_prod(1, K[SHOE], SHOE, "신발<br>방수 커버", ["니즈엠 레인슈즈", "신던 신발 위에 덧신기", "밑창 미끄럼방지"],
           ["💰 1만원대", "🚀 로켓배송"]),
    c_prod(2, K[BRICK], BRICK, "이글루<br>블럭 메이커", ["젠토이 눈벽돌 틀", "눈 꾹 눌러 벽돌 찍기", "아이랑 이글루 쌓기"],
           ["💰 1만원대", "🚀 로켓배송"]),
    c_prod(3, K[GLOVE], GLOVE, "스마트 터치<br>털 장갑", ["희야홈 기모 3종세트", "장갑 낀 채 폰 터치", "눈 사진 찍을 때"],
           ["💰 1만원 미만", "🚀 로켓배송"]),
    c_howto(f"{K[SHOE]} · {K[BRICK]} · {K[GLOVE]}"),
], {
    "title": "눈 오는 날 특이템 BEST3",
    "caption": f"""{DISC}

눈 오면 밖에 나가는 친구한테 보내주세요 ⛄ 오후부터 수도권 눈, 눈 오는 날 특이템 BEST3

❤️구매 방법❤️
프로필 링크 클릭 → 품번 검색

1. {N_SHOE} 💛 품번 {K[SHOE]}
신던 신발 위에 덧신는 방수 커버. 밑창 미끄럼방지. 로켓배송.

2. {N_BRICK} 💛 품번 {K[BRICK]}
눈을 꾹 눌러 벽돌을 찍는 틀. 아이랑 이글루 쌓기. 로켓배송.

3. {N_GLOVE} 💛 품번 {K[GLOVE]}
장갑 낀 채로 폰 터치. 기모 3종세트. 로켓배송.

✔ 27~28일 수도권·강원 내륙 눈 2~7㎝
✔ 28일(월) 새벽까지 이어져 출근길 빙판 주의

※ 경향신문(12/26) — 기상청
※ {NOTE}

#광고 #쿠팡추천템 #특이템 #눈오는날 #겨울템""",
    "products": [prod(1, SHOE, N_SHOE, "C"), prod(2, BRICK, N_BRICK, "C"), prod(3, GLOVE, N_GLOVE, "C")],
})

write(DATE, "C2", [
    c_cover("2027 붉은 양의 해 🐑", "새해 맞이", "양 특이템", "BEST3", [DOLL, LAMP, PILLOW]),
    c_prod(1, K[DOLL], DOLL, "양띠<br>애착인형", ["2027 정미년 양띠 23cm", "크림화이트 봉제인형", "새해 선물로"],
           ["💰 1만원대", "🛒 쿠팡"]),
    c_prod(2, K[LAMP], LAMP, "잠자는 양<br>무드등", ["말랑한 실리콘 무드등", "엎드려 자는 양 모양", "침대 옆 수면등"],
           ["💰 1만원대", "🛒 쿠팡"]),
    c_prod(3, K[PILLOW], PILLOW, "양 모양<br>바디필로우", ["안고 자는 롱쿠션", "길이 120cm", "침대·소파에"],
           ["💰 2만원대", "🛒 쿠팡"]),
    c_howto(f"{K[DOLL]} · {K[LAMP]} · {K[PILLOW]}"),
], {
    "title": "새해 맞이 양 특이템 BEST3",
    "caption": f"""{DISC}

양띠 친구한테 보내주세요 🐑 2027 붉은 양의 해, 새해 맞이 양 특이템 BEST3

❤️구매 방법❤️
프로필 링크 클릭 → 품번 검색

1. {N_DOLL} 💛 품번 {K[DOLL]}
크림화이트 양띠 봉제인형. 새해 선물로.

2. {N_LAMP} 💛 품번 {K[LAMP]}
엎드려 자는 양 모양 실리콘 무드등. 침대 옆 수면등.

3. {N_PILLOW} 💛 품번 {K[PILLOW]}
안고 자는 120cm 양 롱쿠션. 침대·소파에.

✔ 2027년은 정미년(丁未年) '붉은 양의 해'
✔ 편의점·카페·과자까지 양띠 한정판 잇따라

※ 연합뉴스(12/22) · 뉴데일리(12/25)
※ {NOTE}

#광고 #쿠팡추천템 #특이템 #양띠 #새해선물""",
    "products": [prod(1, DOLL, N_DOLL, "C"), prod(2, LAMP, N_LAMP, "C"), prod(3, PILLOW, N_PILLOW, "C")],
}, reel={"style": "C", "scenes": [
    {"type": "hook", "tag": "BEST 3", "title": "새해엔<br><em>양</em> 하나", "sub": "2027 붉은 양의 해 · 연합뉴스",
     "pids": [DOLL, LAMP, PILLOW]},
    {"type": "prod", "pid": DOLL, "name": "양띠 애착인형", "point": "선물하기 좋은 23cm", "meta": "1만원대"},
    {"type": "prod", "pid": LAMP, "name": "잠자는 양 무드등", "point": "침대 옆 말랑 수면등", "meta": "1만원대"},
    {"type": "prod", "pid": PILLOW, "name": "양 바디필로우", "point": "안고 자는 120cm", "meta": "2만원대"},
    {"type": "cta", "title": "마음에 드는<br><em>번호</em> 저장!", "pids": [DOLL, LAMP, PILLOW]},
]})
print("ok", K)
