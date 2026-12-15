"""2026-12-15(화, 식품의 날) 게시물 6개 → docs/posts/2026-12-15/{A,B,C,A2,B2,C2}
점심: 강원 산지 눈 1m 넘어·내일 전국 비·18일 다시 영하 → 따끈한 겨울 간식 / 퇴근길: 다음 주 화요일(12/22) 동지, 올해는 중동지 → 동지 팥죽 준비템
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from templates import (A_CSS, AD, B_CSS, C_CSS, DISC, ROOT, a_slide, c_foot, c_prod, img, page, write)  # noqa: E402,F401

DATE = "2026-12-15"
DL = "2026.12.15 (화)"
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






BUN, POTATO, HOTTEOK = "5498846415", "7308154285", "8636235689"
PATJUK, BALL, BEAN = "8288840442", "9738562920", "8936261875"
N_BUN = "본가 안흥찐빵 2봉 20입 1kg"
N_POTATO = "가든클래식스 고구마공장 아이스 군고구마 (냉동) 1kg"
N_HOTTEOK = "백설 찹쌀 호떡믹스"
N_PATJUK = "다림죽 전통방식 동지팥죽 500g 10개"
N_BALL = "농협식품 찹쌀새알심 (냉동)"
N_BEAN = "대한농산 국산 적두 팥 1kg"

# ═════════ A · 점심 12:00 — 강원 산지 눈 1m 넘어, 내일 전국 비, 18일 다시 영하 ═════════
SRC1 = "출처: 톱스타뉴스(12/15)·OBC 더원방송(12/14) — 기상청"
n = 5
a1 = [
    a_slide(1, n, """<div class="tag">생활 · 날씨</div>
<h1>강원 산지 눈<br><span class="hl">1m 넘었다</span></h1>
<p class="lead">오늘도 산지에 눈 · 내일은 전국 비<br>금요일엔 다시 영하권</p>""", SRC1, DL),
    a_slide(2, n, """<h2>오늘(화) <span class="hl">기온</span></h2>
<div class="fig"><div><small>서울 아침</small><strong>2도</strong></div><div><small>서울 낮</small><strong>8도</strong></div></div>
<div class="box">춘천 1~7도 · 대전 4~9도<br>강릉 1~5도 · 부산 6~11도</div>""", SRC1, DL),
    a_slide(3, n, """<h2>눈 <span class="hl">얼마나</span> 왔나</h2>
<div class="fig"><div><small>고성 향로봉</small><strong>128.1㎝</strong></div><div><small>인제 설악산</small><strong>111.3㎝</strong></div></div>
<div class="box">14일 오후 4시 40분 기준 쌓인 눈<br>오늘 강원 산지 <b class="hl">3~8㎝</b>, 많은 곳 10㎝ 이상</div>""", SRC1, DL),
    a_slide(4, n, """<h2>이번 주 <span class="hl">체크</span></h2>
<ul class="chk"><li>녹은 눈 밤사이 얼어 <span class="hl">빙판길 주의</span></li><li>내일(수) 오후 서울 <span class="hl">비 소식</span></li><li>비는 <span class="hl">목요일 오전</span>까지</li><li>18일(금) 서울 아침 <span class="hl">영하 2도</span></li></ul>""", SRC1, DL),
    a_slide(5, n, f"""<h2>쌀쌀한 날 <span class="hl">따끈한</span> 간식</h2>
<ol class="prod"><li><b>1</b><img src="{img(BUN)}"><div>안흥찐빵 20입<span>본가 · 2봉 1kg</span></div></li>
<li><b>2</b><img src="{img(POTATO)}"><div>아이스 군고구마 1kg<span>가든클래식스 · 냉동</span></div></li>
<li><b>3</b><img src="{img(HOTTEOK)}"><div>찹쌀 호떡믹스<span>백설 · 집에서 굽기</span></div></li></ol>
<p class="lead" style="font-size:36px">🔗 프로필 링크 → 12/15 점심 ①~③</p>""", "", DL),
]
write(DATE, "A", a1, {
    "title": "강원 산지 눈 1m 넘어, 내일 전국 비·금요일 다시 영하",
    "slot": 1,
    "caption": f"""{DISC}

[생활뉴스] 강원 산지 쌓인 눈 1m 넘었다 ❄️ 내일은 전국 비, 금요일엔 다시 영하권

· 14일 오후 4시 40분 기준 쌓인 눈: 강원 고성 향로봉 128.1㎝, 인제 설악산 111.3㎝
· 15일(화) 아침 서울 2도, 춘천 1도, 대전 4도, 부산 6도 / 낮 서울 8도, 춘천 7도, 대전 9도, 부산 11도
· 오늘 강원 산지 눈 3~8㎝, 많은 곳 10㎝ 이상
· 16일(수) 오후 서울 비, 17일 오전까지 / 18일(금) 서울 아침 영하 2도, 낮 2도

✔ 녹은 눈이 밤사이 얼어 경사로·그늘진 길 빙판 주의
✔ 차량 이용 전 교통 상황 확인, 월동장비 챙기기
✔ 금요일부터 다시 추워져요

🔗 쌀쌀한 날 따끈한 간식 ①~③은 프로필 링크에 있어요
🛒 더 많은 먹거리는 @0315_pick

출처: 톱스타뉴스(2026.12.15), OBC 더원방송(2026.12.14) — 기상청 예보

#광고 #생활뉴스 #날씨 #눈 #빙판길 #겨울간식 #찐빵""",
    "products": [prod(1, BUN, N_BUN, "A"), prod(2, POTATO, N_POTATO, "A"), prod(3, HOTTEOK, N_HOTTEOK, "A")],
})

# ═════════ A2 · 퇴근길 18:00 — 12/22 동지, 올해는 중동지 ═════════
SRC2 = "출처: 위키트리(11/29·12/8) — 한국천문연구원·식약처"
n = 5
a2 = [
    a_slide(1, n, """<div class="tag">생활 · 절기</div>
<h1>다음 주 화요일<br><span class="hl">동지</span></h1>
<p class="lead">1년 중 밤이 가장 긴 날<br>올해는 팥죽 쑤는 해</p>""", SRC2, DL),
    a_slide(2, n, """<h2>올해 동지 <span class="hl">언제?</span></h2>
<div class="fig"><div><small>양력</small><strong>12월 22일</strong></div><div><small>음력</small><strong>11월 14일</strong></div></div>
<div class="box">22일(화) 오전 5시 50분<br>한국천문연구원 달력자료 기준</div>""", SRC2, DL),
    a_slide(3, n, """<h2>올해는 <span class="hl">중동지</span></h2>
<div class="fig"><div><small>애동지</small><strong>음력 10일 안</strong></div><div><small>올해</small><strong>14일</strong></div></div>
<div class="box">애동지엔 팥죽 대신 팥떡을 먹는 풍습<br>올해는 <b class="hl">팥죽 먹어도 무방</b></div>""", SRC2, DL),
    a_slide(4, n, """<h2>남은 팥죽 <span class="hl">보관</span></h2>
<ul class="chk"><li>얕은 용기에 나눠 <span class="hl">바로 냉장</span></li><li>냉장 <span class="hl">5도 이하</span> · 냉동 <span class="hl">영하 18도 이하</span></li><li>조리 후 <span class="hl">2시간 이내</span> 먹기</li><li>새알심은 <span class="hl">따로 보관</span></li></ul>""", SRC2, DL),
    a_slide(5, n, f"""<h2>동지 <span class="hl">팥죽</span> 준비템</h2>
<ol class="prod"><li><b>1</b><img src="{img(PATJUK)}"><div>전통방식 동지팥죽<span>다림죽 · 500g 10개</span></div></li>
<li><b>2</b><img src="{img(BALL)}"><div>찹쌀새알심<span>농협식품 · 냉동</span></div></li>
<li><b>3</b><img src="{img(BEAN)}"><div>국산 적두 팥 1kg<span>대한농산 · 직접 쑤기</span></div></li></ol>
<p class="lead" style="font-size:36px">🔗 프로필 링크 → 12/15 저녁 ①~③</p>""", "", DL),
]
write(DATE, "A2", a2, {
    "title": "다음 주 화요일 동지, 올해는 팥죽 쑤는 중동지",
    "slot": 2,
    "caption": f"""{DISC}

[생활뉴스] 다음 주 화요일(12/22) 동지 🫘 올해는 팥죽 쑤는 '중동지'

· 2026년 동지: 12월 22일(화) 오전 5시 50분, 음력 11월 14일 (한국천문연구원 달력자료)
· 음력 11월 10일 안에 들면 애동지(팥죽 대신 팥떡), 올해는 14일이라 중동지 → 팥죽 먹어도 무방
· 남은 팥죽은 얕은 용기에 나눠 바로 냉장: 냉장 5도 이하, 냉동 영하 18도 이하

✔ 식약처 안내: 조리한 음식은 2시간 이내에 먹기
✔ 새알심은 죽과 따로 보관
✔ 신 냄새·가스 방울·끈적임·곰팡이가 보이면 버리기

🔗 동지 팥죽 준비템 ①~③은 프로필 링크에 있어요
🛒 더 많은 먹거리는 @0315_pick

출처: 위키트리(2026.11.29, 2026.12.8)

#광고 #생활뉴스 #동지 #팥죽 #동지팥죽 #새알심 #절기""",
    "products": [prod(1, PATJUK, N_PATJUK, "A"), prod(2, BALL, N_BALL, "A"), prod(3, BEAN, N_BEAN, "A")],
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


write(DATE, "B", [poll("쌀쌀한 겨울 오후 ☕<br>최애 간식은?", "금요일 서울 아침 영하 2도 · 기상청",
                       [("붕어빵", "팥 vs 슈크림 논쟁은 덤"), ("군고구마", "호호 불어 먹는 맛"),
                        ("호떡", "설탕 조심"), ("따끈한 찐빵", "반 갈라 김 모락모락")], BUN)], {
    "title": "겨울 최애 간식 투표",
    "slot": 1,
    "caption": f"""{DISC}

📊 쌀쌀한 겨울 오후 ☕ 최애 간식은?
댓글에 번호로 투표해주세요!

1️⃣ 붕어빵
2️⃣ 군고구마
3️⃣ 호떡
4️⃣ 따끈한 찐빵

※ 16일 전국 비, 18일(금) 서울 아침 영하 2도로 다시 추워져요 (기상청 예보, 톱스타뉴스 12/15)

🔗 4번 본가 안흥찐빵 링크는 프로필에
👥 겨울 간식 같이 먹을 친구 태그

#광고 #투표 #공감 #겨울간식 #찐빵 #군고구마""",
    "products": [prod(1, BUN, N_BUN, "B")],
})

write(DATE, "B2", [poll("동짓날 팥죽 🫘<br>당신의 취향은?", "12월 22일(화) 동지 · 올해는 중동지",
                        [("설탕 듬뿍 단팥죽", "달아야 팥죽"), ("소금 살짝 팥죽", "고소한 게 정석"),
                         ("팥죽보다 팥칼국수", "면이 최고"), ("새알심 든 동지팥죽", "새알심은 많을수록")], PATJUK)], {
    "title": "동지 팥죽 취향 투표",
    "slot": 2,
    "caption": f"""{DISC}

📊 동짓날 팥죽 🫘 당신의 취향은?
댓글에 번호로 투표해주세요!

1️⃣ 설탕 듬뿍 단팥죽
2️⃣ 소금 살짝 팥죽
3️⃣ 팥죽보다 팥칼국수
4️⃣ 새알심 든 동지팥죽

※ 올해 동지는 12월 22일(화), 음력 11월 14일 중동지라 팥죽 먹어도 무방 (위키트리 12/8)

🔗 4번 다림죽 전통방식 동지팥죽 링크는 프로필에
👥 팥죽 취향 갈리는 친구 태그

#광고 #투표 #공감 #동지 #팥죽 #새알심""",
    "products": [prod(1, PATJUK, N_PATJUK, "B")],
})

# ═════════ C · 상품소개 ═════════
NOTE = "12/15 쿠팡 검색 기준 · 가격은 바뀔 수 있어요"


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
    c_cover("금요일 다시 영하권 🥶", "쌀쌀한 날", "따끈한 간식", "BEST3", [BUN, POTATO, HOTTEOK]),
    c_prod(1, "0322", BUN, "안흥<br>찐빵", ["본가 안흥찐빵", "2봉 20입 1kg", "쪄서 바로 따끈하게"],
           ["💰 1만원대", "📦 20개입"]),
    c_prod(2, "0323", POTATO, "아이스<br>군고구마", ["가든클래식스 고구마공장", "냉동 1kg", "데우면 군고구마, 차갑게도"],
           ["💰 1만원대", "🚀 로켓프레시"]),
    c_prod(3, "0324", HOTTEOK, "찹쌀<br>호떡믹스", ["백설 찹쌀 호떡믹스", "집에서 굽는 호떡", "주말 간식으로"],
           ["💰 2천원대", "🚀 로켓배송"]),
    c_howto("0322~0324"),
], {
    "title": "쌀쌀한 날 따끈한 간식 BEST3",
    "slot": 1,
    "caption": f"""{DISC}

금요일 다시 영하권 🥶 쌀쌀한 날 따끈한 간식 BEST3

❤️구매 방법❤️
프로필 링크 클릭 → 품번 검색

1. 본가 안흥찐빵 2봉 20입 1kg 💛 품번 0322
쪄서 바로 먹는 따끈한 찐빵, 20개입.

2. 가든클래식스 아이스 군고구마 (냉동) 1kg 💛 품번 0323
데우면 군고구마, 차갑게 먹어도 OK.

3. 백설 찹쌀 호떡믹스 💛 품번 0324
집에서 굽는 찹쌀 호떡, 주말 간식으로.

✔ 16일 전국 비, 18일(금) 서울 아침 영하 2도로 다시 추워져요

※ 날씨: 기상청 예보(톱스타뉴스 12/15)
※ {NOTE}

#광고 #쿠팡추천템 #식품 #겨울간식 #찐빵 #군고구마 #호떡""",
    "products": [prod(1, BUN, N_BUN, "C", "0322"), prod(2, POTATO, N_POTATO, "C", "0323"), prod(3, HOTTEOK, N_HOTTEOK, "C", "0324")],
})

write(DATE, "C2", [
    c_cover("12월 22일(화) 동지 🫘", "동지", "팥죽 준비템", "BEST3", [PATJUK, BALL, BEAN]),
    c_prod(1, "0325", PATJUK, "전통방식<br>동지팥죽", ["다림죽", "500g × 10개", "데우기만 하면 끝"],
           ["💰 3만원대", "📦 10개입"]),
    c_prod(2, "0326", BALL, "찹쌀<br>새알심", ["농협식품", "냉동 보관", "팥죽에 넣어 쫀득하게"],
           ["💰 8천원대", "🚀 로켓프레시"]),
    c_prod(3, "0327", BEAN, "국산<br>적두 팥", ["대한농산", "국산 팥 1kg", "팥죽 직접 쑤는 집에"],
           ["💰 1만원대", "📦 국산"]),
    c_howto("0325~0327"),
], {
    "title": "동지 팥죽 준비템 BEST3",
    "slot": 2,
    "caption": f"""{DISC}

12월 22일(화) 동지 🫘 동지 팥죽 준비템 BEST3

❤️구매 방법❤️
프로필 링크 클릭 → 품번 검색

1. 다림죽 전통방식 동지팥죽 500g 10개 💛 품번 0325
데우기만 하면 되는 동지팥죽.

2. 농협식품 찹쌀새알심 (냉동) 💛 품번 0326
팥죽에 넣어 쫀득하게.

3. 대한농산 국산 적두 팥 1kg 💛 품번 0327
팥죽 직접 쑤는 집에.

✔ 올해 동지는 음력 11월 14일 중동지 — 팥죽 먹어도 무방
✔ 남은 팥죽은 얕은 용기에 나눠 바로 냉장, 새알심은 따로

※ 출처: 위키트리(11/29·12/8) — 한국천문연구원·식약처
※ {NOTE}

#광고 #쿠팡추천템 #식품 #동지 #팥죽 #새알심 #국산팥""",
    "products": [prod(1, PATJUK, N_PATJUK, "C", "0325"), prod(2, BALL, N_BALL, "C", "0326"), prod(3, BEAN, N_BEAN, "C", "0327")],
})
print("ok")
