"""2026-12-19(토, 소형가전의 날) 게시물 6개 → docs/posts/2026-12-18/{A,B,C,A2,B2,C2}
점심: 토요일 아침 영하 7도, 일요일 전국 눈·비 → 집콕 난방 소형가전 / 퇴근길: 1인가구 824만, 공간 아끼는 미니 가전
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from templates import (A_CSS, AD, B_CSS, C_CSS, DISC, ROOT, a_slide, c_foot, c_prod, img, page, write)  # noqa: E402,F401

DATE = "2026-12-19"
DL = "2026.12.19 (토)"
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


def prod(no, pid, name, key, code=None):
    d = {"no": no, "name": name, "coupang_url": f"https://www.coupang.com/vp/products/{pid}", "affiliate_url": link(pid, key)}
    if code:
        d["code"] = code
    return d




HEAT, CAPE, POT = "9004487196", "9288882986", "8672520892"
RICE, BLEND, FOOD = "7973103855", "9711785572", "9566612948"
N_HEAT = "고스 2 in 1 PTC 미니 온풍기 GH-07W"
N_CAPE = "UB 포근 USB 온열 담요 망토 (3단 온도조절)"
N_POT = "셰프라인 모모 전기포트 1L"
N_RICE = "쿠첸 멜로우 미니 보온 밥솥 3.5인용"
N_BLEND = "신일 무선 텀블러 블렌더 SMX-R580TB"
N_FOOD = "미닉스 더 플렌더 mini 건조분쇄 음식물처리기"

# ═════════ A · 점심 12:00 — 토요일 영하 7도, 일요일 전국 눈·비 ═════════
SRC1 = "출처: 국제뉴스(12/18)·뉴스1(12/18) — 기상청"
SRC1B = "출처: 국제뉴스(12/18) — 기상청"
SRC1C = "출처: 뉴스핌(12/2) — 카카오스타일 지그재그"
n = 5
a1 = [
    a_slide(1, n, """<div class="tag">생활 · 날씨</div>
<h1>오늘 아침 영하 7도<br><span class="hl">내일은 전국 눈·비</span></h1>
<p class="lead">찬바람 부는 주말, 밖보다 집<br>방 하나 데우는 작은 난방가전이 뜬다</p>""", SRC1, DL),
    a_slide(2, n, """<h2>토요일 <span class="hl">아침 기온</span></h2>
<div class="fig"><div><small>19일(토) 아침 전국</small><strong>-7~3도</strong></div><div><small>19일(토) 아침 서울</small><strong>영하 4도</strong></div></div>
<div class="box">낮 최고도 <b class="hl">0~9도</b><br>중부내륙 아침 영하 5도 이하<br>바람까지 불어 체감온도 더 낮아</div>""", SRC1, DL),
    a_slide(3, n, """<h2>일요일 <span class="hl">전국 눈·비</span></h2>
<div class="fig"><div><small>강원 산지 적설</small><strong>5~15cm</strong></div><div><small>대전·세종·충북·대구</small><strong>1~3cm</strong></div></div>
<div class="box">강원 산지 많은 곳 <b class="hl">20cm 이상</b><br>빙판길·도로 살얼음(블랙아이스) 주의<br>21일(월) 아침도 -6~4도</div>""", SRC1B, DL),
    a_slide(4, n, """<h2>미니 온풍기 <span class="hl">18배</span></h2>
<ul class="chk"><li>지그재그 11월 거래액<br>미니 온풍기 <span class="hl">1785% 증가</span></li><li>같은 기간 전기장판 <span class="hl">665%</span><br>가습기 <span class="hl">81%</span> 증가</li><li>온풍기는 커튼·이불과 <span class="hl">거리 두고</span><br>외출·잠들 땐 전원 끄기</li></ul>""", SRC1C, DL),
    a_slide(5, n, f"""<h2>주말 집콕 <span class="hl">난방 소형가전</span></h2>
<ol class="prod"><li><b>1</b><img src="{img(HEAT)}"><div>고스 미니 온풍기<span>PTC · 2 in 1 · GH-07W</span></div></li>
<li><b>2</b><img src="{img(CAPE)}"><div>USB 온열 담요 망토<span>어깨에 두르는 · 3단 조절</span></div></li>
<li><b>3</b><img src="{img(POT)}"><div>셰프라인 모모 전기포트<span>따뜻한 차 한 잔 · 1L</span></div></li></ol>
<p class="lead" style="font-size:36px">🔗 프로필 링크 → 12/19 점심 ①~③</p>""", "", DL),
]
write(DATE, "A", a1, {
    "title": "오늘 아침 영하 7도, 내일은 전국 눈·비",
    "slot": 1,
    "caption": f"""{DISC}

[생활뉴스] 오늘 아침 영하 7도 🥶 내일(일)은 전국 눈·비

· 19일(토) 아침 최저 전국 -7~3도, 서울 영하 4도 / 낮 최고 0~9도
· 중부내륙은 아침 영하 5도 이하, 바람 불어 체감온도는 더 낮아요
· 20일(일) 전국 곳곳 눈·비: 강원 산지 5~15cm(많은 곳 20cm 이상), 대전·세종·충북·대구 1~3cm
· 21일(월) 아침 최저도 -6~4도
· 지그재그 11월 거래액: 미니 온풍기 1785%↑, 전기장판 665%↑, 가습기 81%↑ (전년 같은 기간 대비)

✔ 빙판길·도로 살얼음(블랙아이스) 주의
✔ 온풍기는 커튼·이불과 거리 두고, 외출·잠들 땐 전원 끄기

🔗 난방 소형가전 ①~③은 프로필 링크에 있어요
🛒 더 많은 가전은 @0315_pick

출처: 국제뉴스(2026.12.18) — 기상청 / 뉴스1(2026.12.18) — 기상청 / 뉴스핌(2026.12.2) — 카카오스타일

#광고 #생활뉴스 #주말날씨 #영하권 #미니온풍기 #난방가전 #겨울가전""",
    "products": [prod(1, HEAT, N_HEAT, "A"), prod(2, CAPE, N_CAPE, "A"), prod(3, POT, N_POT, "A")],
})

# ═════════ A2 · 퇴근길 18:00 — 1인가구 824만, 가전도 작아진다 ═════════
SRC2 = "출처: 뉴스핌(12/18)"
SRC2B = "출처: 뉴스핌(12/18) — 모르도르인텔리전스"
n = 5
a2 = [
    a_slide(1, n, """<div class="tag">생활 · 소비</div>
<h1>혼자 사는 집<br><span class="hl">가전도 작아진다</span></h1>
<p class="lead">1인 가구 824만, 역대 최대<br>폭 줄이고 부피 줄인 미니 가전 경쟁</p>""", SRC2, DL),
    a_slide(2, n, """<h2>숫자로 보는 <span class="hl">소형가전</span></h2>
<div class="fig"><div><small>1인 가구(지난해)</small><strong>824만</strong></div><div><small>소형가전 시장(올해)</small><strong>43억 달러</strong></div></div>
<div class="box">2031년 <b class="hl">50억 달러</b>(6.7조원) 전망<br>약 16% 성장<br>경기 침체·1인 가구 증가 영향</div>""", SRC2B, DL),
    a_slide(3, n, """<h2>얼마나 <span class="hl">작아졌나</span></h2>
<ul class="chk"><li>초소형 정수기 가로 폭 <span class="hl">10.5cm</span><br>기존 제품보다 부피 71%↓</li><li>3인용 밥솥·무선 블렌더<br><span class="hl">텀블러처럼 들고 다니는</span> 믹서</li><li>음식물처리기·미니건조기도<br><span class="hl">미니</span> 버전 출시</li></ul>""", SRC2, DL),
    a_slide(4, n, """<h2>사기 전에 <span class="hl">체크</span></h2>
<ul class="chk"><li>놓을 자리 <span class="hl">가로 폭</span>부터 재기</li><li>밥솥은 <span class="hl">인원·한 번에 짓는 양</span>에 맞게</li><li>블렌더·처리기는<br><span class="hl">분리 세척</span> 되는지 확인</li><li>원룸이면 <span class="hl">작동 소음</span>도 체크</li></ul>""", "", DL),
    a_slide(5, n, f"""<h2>혼자 살아도 <span class="hl">딱 맞는 미니 가전</span></h2>
<ol class="prod"><li><b>1</b><img src="{img(RICE)}"><div>쿠첸 멜로우 미니 밥솥<span>보온 · 3.5인용</span></div></li>
<li><b>2</b><img src="{img(BLEND)}"><div>신일 무선 텀블러 블렌더<span>충전식 · 들고 다니는</span></div></li>
<li><b>3</b><img src="{img(FOOD)}"><div>미닉스 더 플렌더 mini<span>건조분쇄 음식물처리기</span></div></li></ol>
<p class="lead" style="font-size:36px">🔗 프로필 링크 → 12/19 저녁 ①~③</p>""", "", DL),
]
write(DATE, "A2", a2, {
    "title": "혼자 사는 집, 가전도 작아진다",
    "slot": 2,
    "caption": f"""{DISC}

[생활뉴스] 1인 가구 824만 🏠 혼자 사는 집, 가전도 작아진다

· 1인 가구 지난해 824만 가구로 역대 최대(업계)
· 국내 소형가전 시장 올해 43억 달러(5.7조원) → 2031년 50억 달러(6.7조원), 약 16% 성장 전망(모르도르인텔리전스)
· 가로 폭 10.5cm 초소형 정수기(기존 대비 부피 71%↓), 3인용 밥솥, 무선 휴대용 블렌더
· 건조분쇄형 음식물처리기·미니건조기·미니 김치냉장고까지 '미니' 경쟁

✔ 놓을 자리 가로 폭부터 재기
✔ 밥솥은 인원·한 번에 짓는 양에 맞게
✔ 블렌더·처리기는 분리 세척 되는지, 원룸이면 소음도 체크

🔗 미니 가전 ①~③은 프로필 링크에 있어요
🛒 더 많은 가전은 @0315_pick

출처: 뉴스핌(2026.12.18)

#광고 #생활뉴스 #1인가구 #소형가전 #미니가전 #자취템 #자취가전""",
    "products": [prod(1, RICE, N_RICE, "A"), prod(2, BLEND, N_BLEND, "A"), prod(3, FOOD, N_FOOD, "A")],
})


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


write(DATE, "B", [poll("영하 7도 주말 🥶<br>우리 집 난방은?", "19일 아침 전국 -7~3도 · 국제뉴스(기상청)",
                       [("보일러 풀가동", "가스비는 월요일의 나에게"), ("전기장판에서 안 나옴", "이불 밖은 위험해"),
                        ("내복·수면양말로 버팀", "껴입기의 달인"), ("미니 온풍기 앞 고정석", "발밑부터 훈훈")], HEAT)], {
    "title": "영하 7도 주말, 우리 집 난방은 투표",
    "slot": 1,
    "caption": f"""{DISC}

📊 영하 7도 주말 🥶 우리 집 난방은?
댓글에 번호로 투표해주세요!

1️⃣ 보일러 풀가동
2️⃣ 전기장판에서 안 나옴
3️⃣ 내복·수면양말로 버팀
4️⃣ 미니 온풍기 앞 고정석

※ 19일(토) 아침 최저 전국 -7~3도, 20일(일) 전국 눈·비 (국제뉴스 12/18, 기상청)

🔗 4번 고스 미니 온풍기 링크는 프로필에
👥 이불 밖으로 안 나오는 친구 태그

#광고 #투표 #공감 #주말날씨 #영하권 #미니온풍기""",
    "products": [prod(1, HEAT, N_HEAT, "B")],
})

write(DATE, "B2", [poll("자취 시작하면 🏠<br>제일 먼저 살 가전은?", "1인 가구 824만, 역대 최대 · 뉴스핌",
                        [("전자레인지", "데우기만 해도 한 끼"), ("에어프라이어", "냉동식품 완성형"),
                         ("미니 건조기", "빨래 안 마르는 원룸"), ("미니 밥솥", "갓 지은 밥은 못 참지")], RICE)], {
    "title": "자취 시작하면 제일 먼저 살 가전 투표",
    "slot": 2,
    "caption": f"""{DISC}

📊 자취 시작하면 🏠 제일 먼저 살 가전은?
댓글에 번호로 투표해주세요!

1️⃣ 전자레인지
2️⃣ 에어프라이어
3️⃣ 미니 건조기
4️⃣ 미니 밥솥

※ 1인 가구 지난해 824만 가구로 역대 최대, 가전도 작게 만드는 '공간효율' 경쟁 (뉴스핌 12/18)

🔗 4번 쿠첸 미니 보온 밥솥 링크는 프로필에
👥 자취 시작한 친구 태그

#광고 #투표 #공감 #자취 #1인가구 #자취가전""",
    "products": [prod(1, RICE, N_RICE, "B")],
})

# ═════════ C · 상품소개 ═════════
NOTE = "12/19 쿠팡 검색 기준 · 가격은 바뀔 수 있어요"


def c_cover(hook, l1, l2, l3, pids):
    return page(C_CSS, f"""<div class="ad">{AD}</div>
<div class="hook"><span>{hook}</span></div>
<div class="big"><div style="font-size:140px">{l1}</div><div class="y" style="font-size:160px">{l2}</div><div style="font-size:190px">{l3}</div></div>
<div class="trio">{''.join(f'<img src="{img(p)}">' for p in pids)}</div>{c_foot()}""")


def c_howto(codes):
    return page(C_CSS, f"""<div class="ad">{AD}</div>
<div class="howto"><h2>구매 <span class="y">방법</span></h2>
<div class="step"><b>1</b><p>프로필 링크 클릭<small>@0315_pick 프로필 맨 위 링크</small></p></div>
<div class="step"><b>2</b><p>품번 찾기<small>품번 {codes} 바로 찾기</small></p></div>
<div class="step"><b>✓</b><p>저장해두고 살 때 꺼내보기<small>{NOTE}</small></p></div></div>{c_foot("")}""")


write(DATE, "C", [
    c_cover("오늘 아침 영하 7도 🥶", "주말 집콕", "난방 소형가전", "BEST3", [HEAT, CAPE, POT]),
    c_prod(1, "0346", HEAT, "고스<br>미니 온풍기", ["PTC 방식 미니 온풍기", "작은 크기 이동식 난방", "책상 밑·발밑에 쏙"],
           ["💰 1만원대", "🚀 로켓배송"]),
    c_prod(2, "0347", CAPE, "USB 온열<br>담요 망토", ["어깨에 두르는 온열 담요", "온도 3단 조절 · KC인증", "USB 연결식 · 150×80cm"],
           ["💰 2만원대", "🚀 로켓배송"]),
    c_prod(3, "0348", POT, "셰프라인 모모<br>전기포트 1L", ["1L 소용량 전기포트", "차·컵라면 물 끓이기", "작은 주방에도 딱"],
           ["💰 1만원대", "🚀 로켓배송"]),
    c_howto("0346~0348"),
], {
    "title": "주말 집콕 난방 소형가전 BEST3",
    "slot": 1,
    "caption": f"""{DISC}

오늘 아침 영하 7도 🥶 주말 집콕 난방 소형가전 BEST3

❤️구매 방법❤️
프로필 링크 클릭 → 품번 검색

1. 고스 2 in 1 PTC 미니 온풍기 GH-07W 💛 품번 0346
책상 밑·발밑에 두는 미니 온풍기. 로켓배송.

2. UB 포근 USB 온열 담요 망토 💛 품번 0347
어깨에 두르는 온열 담요, 온도 3단 조절.

3. 셰프라인 모모 전기포트 1L 💛 품번 0348
따뜻한 차 한 잔 끓이는 1L 전기포트.

✔ 온풍기는 커튼·이불과 거리 두고, 외출·잠들 땐 전원 끄기

※ 날씨: 국제뉴스(12/18) — 기상청
※ {NOTE}

#광고 #쿠팡추천템 #미니온풍기 #온열담요 #전기포트 #겨울가전 #난방가전""",
    "products": [prod(1, HEAT, N_HEAT, "C", "0346"), prod(2, CAPE, N_CAPE, "C", "0347"), prod(3, POT, N_POT, "C", "0348")],
})

write(DATE, "C2", [
    c_cover("1인 가구 824만 시대 🏠", "자리 덜 차지하는", "미니 가전", "BEST3", [RICE, BLEND, FOOD]),
    c_prod(1, "0349", RICE, "쿠첸 멜로우<br>미니 밥솥", ["3.5인용 미니 보온 밥솥", "혼밥·둘밥에 딱 맞는 용량", "자리 덜 차지하는 크기"],
           ["💰 6만원대", "🚀 로켓배송"]),
    c_prod(2, "0350", BLEND, "신일 무선<br>텀블러 블렌더", ["충전식 무선 블렌더", "텀블러처럼 들고 다니기", "과일·야채 주스 한 잔"],
           ["💰 4만원대", "🚀 로켓배송"]),
    c_prod(3, "0351", FOOD, "미닉스<br>더 플렌더 mini", ["건조분쇄형 음식물처리기", "가정용 미니 사이즈", "음식물 쓰레기 부피 줄이기"],
           ["💰 20만원대", "🚀 로켓배송"]),
    c_howto("0349~0351"),
], {
    "title": "자리 덜 차지하는 미니 가전 BEST3",
    "slot": 2,
    "caption": f"""{DISC}

1인 가구 824만 시대 🏠 자리 덜 차지하는 미니 가전 BEST3

❤️구매 방법❤️
프로필 링크 클릭 → 품번 검색

1. 쿠첸 멜로우 미니 보온 밥솥 3.5인용 💛 품번 0349
혼밥·둘밥에 맞는 미니 밥솥. 로켓배송.

2. 신일 무선 텀블러 블렌더 SMX-R580TB 💛 품번 0350
충전식 무선, 텀블러처럼 들고 다니는 블렌더.

3. 미닉스 더 플렌더 mini 건조분쇄 음식물처리기 💛 품번 0351
가정용 미니 사이즈 건조분쇄형 음식물처리기.

✔ 놓을 자리 가로 폭부터 재고, 분리 세척 되는지 확인

※ 1인 가구·소형가전: 뉴스핌(12/18)
※ {NOTE}

#광고 #쿠팡추천템 #미니가전 #자취가전 #미니밥솥 #블렌더 #음식물처리기""",
    "products": [prod(1, RICE, N_RICE, "C", "0349"), prod(2, BLEND, N_BLEND, "C", "0350"), prod(3, FOOD, N_FOOD, "C", "0351")],
})
print("ok")
