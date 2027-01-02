"""2027-01-02(토, 소형가전의 날) 게시물 6개 → docs/posts/2027-01-02/{A,B,C,A2,B2,C2}
점심: 겨울 간식값 인상, 꿀호떡 1년 새 11.6%·핫도그 1만원 넘어(헤럴드경제·아이뉴스24 12/26, 한국소비자원 참가격) + 서울 -12도 → 집에서 굽는 간식 가전
퇴근길(릴스): 겨울 실내 습도 20~30%, 정전기 찌릿(국제뉴스 11/6, 라이프타임뉴스 12/23) → 찌릿·부스스 관리 가전
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from templates import (A_CSS, AD, B_CSS, C_CSS, DISC, ROOT, a_slide, c_foot, c_prod, code_for, img, page, write)  # noqa: E402,F401

DATE = "2027-01-02"
DL = "2027.01.02 (토)"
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


SNACK, WAFFLE, EGG = "19320581", "173916220", "7897429125"
HUMID, DRYER, LINT = "9135398723", "8771310478", "7707382103"
N_SNACK = "위즈웰 간식 메이커 3종 세트 (붕어빵·와플·샌드위치)"
N_WAFFLE = "키친아트 CUTY 2구 와플메이커"
N_EGG = "한돌리빙 맥반석 구운계란 멀티쿠커 3.5L"
N_HUMID = "포른 초음파 듀얼 미니 가습기 1.5L"
N_DRYER = "MANSHU 음이온 BLDC 헤어드라이기 1600W"
N_LINT = "시홈 모던라이트 보풀제거기"
K = {p: code_for(p) for p in (SNACK, WAFFLE, EGG, HUMID, DRYER, LINT)}

# ═════════ A · 점심 12:00 — 겨울 간식값 인상 ═════════
SRC_P = "출처: 헤럴드경제·아이뉴스24(12/26) — 한국소비자원 참가격"
SRC_W = "출처: 국제뉴스(1/2) — 기상청"
n = 5
a1 = [
    a_slide(1, n, """<div class="tag">생활 · 물가</div>
<h1>겨울 간식값<br>꿀호떡<br><span class="hl">1년 새 11.6%↑</span></h1>
<p class="lead">냉동 핫도그 한 팩<br>1만원 넘었어요</p>""", SRC_P, DL),
    a_slide(2, n, """<h2>간식 <span class="hl">가격</span></h2>
<div class="fig"><div><small>미니꿀호떡 16개</small><strong>4,630원</strong></div><div><small>후랑크핫도그 1팩</small><strong>10,422원</strong></div></div>
<div class="box">핫도그는 올해 1월보다<br><b class="hl">17.9%</b> 올랐어요</div>""", SRC_P, DL),
    a_slide(3, n, """<h2>고구마도 <span class="hl">올랐어요</span></h2>
<div class="fig"><div><small>호박고구마 100g</small><strong>849원</strong></div><div><small>밤고구마 100g</small><strong>778원</strong></div></div>
<div class="box">1년 전보다<br>각각 <b class="hl">6.1%·3.2%</b> 올라</div>""", SRC_P, DL),
    a_slide(4, n, """<h2>주말은 <span class="hl">집콕 각</span></h2>
<div class="fig"><div><small>오늘 서울 아침</small><strong>-12도</strong></div><div><small>서울 낮 최고</small><strong>-4도</strong></div></div>
<div class="box">3일 저녁부터<br><b class="hl">수도권</b> 다시 눈</div>""", SRC_W, DL),
    a_slide(5, n, f"""<h2>집에서 굽는 <span class="hl">겨울 간식</span></h2>
<ol class="prod"><li><b>1</b><img src="{img(SNACK)}"><div>간식 메이커 3종<span>품번 {K[SNACK]} · 붕어빵·와플</span></div></li>
<li><b>2</b><img src="{img(WAFFLE)}"><div>2구 와플메이커<span>품번 {K[WAFFLE]} · 2만원대</span></div></li>
<li><b>3</b><img src="{img(EGG)}"><div>맥반석 멀티쿠커<span>품번 {K[EGG]} · 구운계란</span></div></li></ol>
<p class="lead" style="font-size:36px">🔗 프로필 링크 → 품번 검색</p>""", "", DL),
]
write(DATE, "A", a1, {
    "title": "겨울 간식값 줄줄이 인상, 꿀호떡 1년 새 11.6%↑",
    "caption": f"""{DISC}

호떡 사 먹으려다 멈칫한 친구한테 보내주세요 🥲 [생활뉴스] 겨울 간식값 줄줄이 인상, 꿀호떡 1년 새 11.6%↑

· 삼립 미니꿀호떡(16개) 4,630원, 1년 전보다 11.6% 올라 (한국소비자원 참가격)
· 오뚜기 후랑크핫도그 한 팩 12월 평균 1만422원, 올해 1월보다 17.9% 올라
· 호박고구마 100g 849원(+6.1%), 밤고구마 100g 778원(+3.2%)
· 오늘 서울 아침 -12도, 낮에도 -4도. 3일 저녁부터 수도권 다시 눈 (기상청)

✔ 추운 주말, 집에서 직접 구워 먹기

🔗 집에서 굽는 겨울 간식: 품번 {K[SNACK]} · {K[WAFFLE]} · {K[EGG]} → 프로필 링크에서 번호 검색

출처: 헤럴드경제·아이뉴스24(2026.12.26) — 한국소비자원 참가격 · 국제뉴스(2027.01.02) — 기상청

#광고 #생활뉴스 #물가 #겨울간식 #집콕""",
    "products": [prod(1, SNACK, N_SNACK, "A"), prod(2, WAFFLE, N_WAFFLE, "A"), prod(3, EGG, N_EGG, "A")],
})

# ═════════ A2 · 퇴근길 18:00 — 찌릿 정전기 (릴스) ═════════
SRC_S = "출처: 국제뉴스(2026.11.6)"
SRC_S2 = "출처: 라이프타임뉴스(2026.12.23)"
n = 5
a2 = [
    a_slide(1, n, """<div class="tag">생활 · 건강</div>
<h1>문고리 잡을 때<br>또 <span class="hl">찌릿?</span></h1>
<p class="lead">난방 켠 겨울 실내<br>습도 20~30%까지 떨어져요</p>""", SRC_S, DL),
    a_slide(2, n, """<h2>실내 <span class="hl">습도</span></h2>
<div class="fig"><div><small>겨울 실내</small><strong>20~30%</strong></div><div><small>권장</small><strong>40~60%</strong></div></div>
<div class="box">정전기 줄이려면<br><b class="hl">50% 이상</b>이 좋아요</div>""", SRC_S + " · " + SRC_S2.replace("출처: ", ""), DL),
    a_slide(3, n, """<h2>찌릿 <span class="hl">줄이는 습관</span></h2>
<ul class="chk"><li>문고리 전에 <span class="hl">열쇠·동전</span><br>먼저 대기</li><li>니트 안에 <span class="hl">면 옷</span> 입기</li><li>씻은 뒤 <span class="hl">보습제</span> 바르기</li></ul>""", SRC_S, DL),
    a_slide(4, n, """<h2>습도는 <span class="hl">적당히</span></h2>
<ul class="chk"><li>60% 넘기면<br><span class="hl">결로·곰팡이</span> 주의</li><li>빨래 실내 건조도<br>습도에 도움</li><li>오늘 서울 아침 <span class="hl">-12도</span></li></ul>""", SRC_S2 + " · 국제뉴스(1/2) — 기상청", DL),
    a_slide(5, n, f"""<h2>겨울 <span class="hl">찌릿·부스스</span> 관리</h2>
<ol class="prod"><li><b>1</b><img src="{img(HUMID)}"><div>듀얼 미니 가습기<span>품번 {K[HUMID]} · 1.5L</span></div></li>
<li><b>2</b><img src="{img(DRYER)}"><div>음이온 드라이기<span>품번 {K[DRYER]} · BLDC</span></div></li>
<li><b>3</b><img src="{img(LINT)}"><div>보풀제거기<span>품번 {K[LINT]} · 니트 정리</span></div></li></ol>
<p class="lead" style="font-size:36px">🔗 프로필 링크 → 품번 검색</p>""", "", DL),
]
write(DATE, "A2", a2, {
    "title": "문고리 잡을 때마다 찌릿? 겨울 실내 습도 20~30%까지",
    "caption": f"""{DISC}

맨날 "아 따가워" 하는 친구한테 보내주세요 ⚡ [생활정보] 문고리 잡을 때마다 찌릿? 겨울 실내 습도 20~30%까지

· 난방을 켠 겨울 실내 습도는 20~30%까지 떨어질 수 있어요. 권장 습도는 40~60% (국제뉴스)
· 정전기를 줄이려면 50% 이상, 다만 60%를 넘기면 결로·곰팡이 주의 (라이프타임뉴스)
· 문고리 잡기 전 열쇠·동전을 먼저 대고, 니트 안에는 면 옷, 씻은 뒤엔 보습제
· 오늘 서울 아침 -12도 (기상청)

✔ 난방 세게 트는 날일수록 습도 챙기기

🔗 겨울 찌릿·부스스 관리템: 품번 {K[HUMID]} · {K[DRYER]} · {K[LINT]} → 프로필 링크에서 번호 검색

출처: 국제뉴스(2026.11.06) · 라이프타임뉴스(2026.12.23) · 국제뉴스(2027.01.02) — 기상청

#광고 #생활정보 #정전기 #겨울습도 #가습기""",
    "products": [prod(1, HUMID, N_HUMID, "A"), prod(2, DRYER, N_DRYER, "A"), prod(3, LINT, N_LINT, "A")],
}, reel={"style": "A", "scenes": [
    {"type": "hook", "tag": "겨울 정전기", "title": "문고리 잡을 때<br>또<br><em>찌릿?</em>", "sub": "범인은 실내 습도"},
    {"type": "fact", "label": "난방 켠 겨울 실내 습도", "value": "30%↓", "note": "20~30%까지 · 권장 40~60%",
     "src": "국제뉴스 2026.11.6"},
    {"type": "fact", "label": "정전기 줄이려면", "value": "50%↑", "note": "60% 넘기면 곰팡이 주의",
     "src": "라이프타임뉴스 12/23"},
    {"type": "cta", "title": "습도부터<br><em>올려 두기</em>", "pids": [HUMID, DRYER, LINT], "sec": 3.4},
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



write(DATE, "B", [poll("간식값 다 올랐다 🥲<br>추운 주말 간식은?", "꿀호떡 1년 새 11.6%↑ (한국소비자원 참가격)",
                       [("그래도 사 먹는다", "길거리 감성 못 참지"), ("편의점 군고구마", "가까운 게 최고"),
                        ("오늘은 참는다", "통장이 먼저"), ("집에서 굽는다", f"붕어빵 품번 {K[SNACK]}")], SNACK)], {
    "title": "간식값 다 올랐다, 추운 주말 간식은? 투표",
    "caption": f"""{DISC}

간식 없으면 못 사는 친구 태그 🥲 간식값 다 오른 추운 주말, 간식은 어떻게 해요?
댓글에 번호로 투표해주세요!

1️⃣ 그래도 사 먹는다
2️⃣ 편의점 군고구마
3️⃣ 오늘은 참는다
4️⃣ 집에서 굽는다

※ 삼립 미니꿀호떡 1년 새 11.6%, 후랑크핫도그 올해 1월보다 17.9% 올라 (헤럴드경제 12/26, 한국소비자원 참가격)

🔗 4번 붕어빵·와플 간식 메이커 품번 {K[SNACK]} → 프로필 링크에서 번호 검색

#광고 #투표 #공감 #겨울간식 #붕어빵""",
    "products": [prod(1, SNACK, N_SNACK, "B")],
})

write(DATE, "B2", [poll("겨울 정전기 ⚡<br>제일 찌릿한 순간은?", "겨울 실내 습도 20~30%까지 (국제뉴스)",
                        [("문고리 잡을 때", "매번 놀람"), ("니트 벗을 때", "머리까지 붕"),
                         ("차 문 닫을 때", "손끝이 따끔"), ("가습기 켜고 평화", f"품번 {K[HUMID]}")], HUMID)], {
    "title": "겨울 정전기, 제일 찌릿한 순간은? 투표",
    "caption": f"""{DISC}

정전기 제일 잘 일으키는 친구 태그 ⚡ 겨울 정전기, 제일 찌릿한 순간은?
댓글에 번호로 투표해주세요!

1️⃣ 문고리 잡을 때
2️⃣ 니트 벗을 때
3️⃣ 차 문 닫을 때
4️⃣ 가습기 켜고 평화

※ 난방 켠 겨울 실내 습도는 20~30%까지 떨어질 수 있고, 권장은 40~60% (국제뉴스)

🔗 4번 듀얼 미니 가습기 품번 {K[HUMID]} → 프로필 링크에서 번호 검색

#광고 #투표 #공감 #정전기 #겨울습도""",
    "products": [prod(1, HUMID, N_HUMID, "B")],
}, reel={"style": "B", "scenes": [
    {"type": "hook", "tag": "오늘의 투표", "title": "제일<br>찌릿한 순간<br><em>골라 봐</em>", "sub": "겨울 정전기 국룰"},
    {"type": "poll", "title": "겨울 정전기, 언제 제일 찌릿?", "options": ["문고리 잡을 때", "니트 벗을 때", "차 문 닫을 때", "가습기 켜고 평화"], "pid": HUMID},
    {"type": "fact", "label": "겨울 실내 습도", "value": "30%↓", "note": "20~30%까지 · 권장 40~60%", "src": "국제뉴스 2026.11.6"},
    {"type": "cta", "title": "4번 고른 분<br><em>승리</em>", "pids": [HUMID]},
]})

# ═════════ C · 상품소개 ═════════

NOTE = "1/2 쿠팡 검색 기준 · 가격은 바뀔 수 있어요"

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
    c_cover("꿀호떡 1년 새 11.6%↑ 🥲", "집에서 굽는", "겨울 간식", "BEST3", [SNACK, WAFFLE, EGG]),
    c_prod(1, K[SNACK], SNACK, "간식 메이커<br>3종 세트", ["위즈웰 WSW-6137", "붕어빵·와플·샌드위치 판", "판만 바꿔 끼우는"],
           ["💰 3만원대", "🚀 로켓배송"]),
    c_prod(2, K[WAFFLE], WAFFLE, "CUTY<br>2구 와플메이커", ["키친아트", "한 번에 2개씩", "주말 아침 와플"],
           ["💰 2만원대", "🚀 로켓배송"]),
    c_prod(3, K[EGG], EGG, "맥반석<br>멀티쿠커 3.5L", ["한돌리빙 HDLV-A1", "집에서 구운계란", "3.5L 넉넉한 용량"],
           ["💰 2만원대", "📦 무료배송"]),
    c_howto(f"{K[SNACK]} · {K[WAFFLE]} · {K[EGG]}"),
], {
    "title": "집에서 굽는 겨울 간식 가전 BEST3",
    "caption": f"""{DISC}

붕어빵 좋아하는 친구한테 보내주세요 🐟 꿀호떡 1년 새 11.6%↑ — 집에서 굽는 겨울 간식 가전 BEST3

❤️구매 방법❤️
프로필 링크 클릭 → 품번 검색

1. {N_SNACK} 💛 품번 {K[SNACK]}
판만 바꿔 끼워 붕어빵·와플·샌드위치를 만드는 간식 메이커. 로켓배송.

2. {N_WAFFLE} 💛 품번 {K[WAFFLE]}
한 번에 2개씩 굽는 와플메이커. 2만원대. 로켓배송.

3. {N_EGG} 💛 품번 {K[EGG]}
집에서 구운계란 만드는 3.5L 맥반석 멀티쿠커. 무료배송.

✔ 삼립 미니꿀호떡 1년 새 11.6%, 후랑크핫도그 올해 1월보다 17.9% 올라
✔ 오늘 서울 아침 -12도, 3일 저녁부터 수도권 다시 눈

※ 헤럴드경제(12/26) — 한국소비자원 참가격 · 국제뉴스(1/2) — 기상청
※ {NOTE}

#광고 #쿠팡추천템 #겨울간식 #붕어빵 #와플메이커""",
    "products": [prod(1, SNACK, N_SNACK, "C"), prod(2, WAFFLE, N_WAFFLE, "C"), prod(3, EGG, N_EGG, "C")],
})

write(DATE, "C2", [
    c_cover("문고리 잡을 때 찌릿 ⚡", "겨울", "찌릿·부스스", "BEST3", [HUMID, DRYER, LINT]),
    c_prod(1, K[HUMID], HUMID, "듀얼<br>미니 가습기", ["포른 초음파 1.5L", "분무구 2개 듀얼 미스트", "책상·침대 옆에"],
           ["💰 1만원대", "🚀 로켓배송"]),
    c_prod(2, K[DRYER], DRYER, "음이온<br>드라이기", ["MANSHU BLDC 모터", "1600W", "자기흡입 노즐 포함"],
           ["💰 2만원대", "🚀 로켓배송"]),
    c_prod(3, K[LINT], LINT, "보풀<br>제거기", ["시홈 모던라이트", "니트·코트 보풀 정리", "겨울 옷 오래 입기"],
           ["💰 2만원대", "🚀 로켓배송"]),
    c_howto(f"{K[HUMID]} · {K[DRYER]} · {K[LINT]}"),
], {
    "title": "겨울 찌릿·부스스 관리 가전 BEST3",
    "caption": f"""{DISC}

정전기 달고 사는 친구한테 보내주세요 ⚡ 문고리 잡을 때마다 찌릿 — 겨울 찌릿·부스스 관리 가전 BEST3

❤️구매 방법❤️
프로필 링크 클릭 → 품번 검색

1. {N_HUMID} 💛 품번 {K[HUMID]}
분무구 2개로 책상·침대 옆에 두는 1.5L 미니 가습기. 로켓배송.

2. {N_DRYER} 💛 품번 {K[DRYER]}
BLDC 모터 1600W 음이온 드라이기, 자기흡입 노즐 포함. 로켓배송.

3. {N_LINT} 💛 품번 {K[LINT]}
니트·코트 보풀 정리하는 보풀제거기. 로켓배송.

✔ 난방 켠 겨울 실내 습도 20~30%까지, 권장은 40~60%
✔ 정전기 줄이려면 50% 이상, 60% 넘기면 곰팡이 주의

※ 국제뉴스(2026.11.6) · 라이프타임뉴스(2026.12.23)
※ {NOTE}

#광고 #쿠팡추천템 #정전기 #가습기 #겨울템""",
    "products": [prod(1, HUMID, N_HUMID, "C"), prod(2, DRYER, N_DRYER, "C"), prod(3, LINT, N_LINT, "C")],
}, reel={"style": "C", "scenes": [
    {"type": "hook", "tag": "BEST 3", "title": "찌릿·부스스<br><em>겨울 관리템</em>", "sub": "실내 습도 20~30%까지",
     "pids": [HUMID, DRYER, LINT]},
    {"type": "prod", "pid": HUMID, "name": "듀얼 미니 가습기", "point": "책상 옆 1.5L", "meta": "1만원대 · 로켓배송"},
    {"type": "prod", "pid": DRYER, "name": "음이온 드라이기", "point": "BLDC 1600W", "meta": "2만원대 · 로켓배송"},
    {"type": "prod", "pid": LINT, "name": "보풀제거기", "point": "니트 보풀 정리", "meta": "2만원대 · 로켓배송"},
    {"type": "cta", "title": "마음에 드는<br><em>번호</em> 저장!", "pids": [HUMID, DRYER, LINT]},
]})
print("ok", K)
