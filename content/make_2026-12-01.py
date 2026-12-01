"""2026-12-01(화, 식품의 날) 게시물 6개 → docs/posts/2026-12-01/{A,B,C,A2,B2,C2}
점심: 12월 첫날 낮 최고 20도 포근, 2일 아침 다시 쌀쌀 → 따뜻한 차 / 퇴근길: 감귤·사과 생산 늘어 연말 과일값 부담 덜 듯 → 제철 과일
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from templates import (A_CSS, AD, B_CSS, C_CSS, DISC, ROOT, a_slide, c_foot, c_prod, img, page, write)  # noqa: E402,F401

DATE = "2026-12-01"
DL = "2026.12.01 (화)"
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


GIN, JUJ, DOR = "9095452104", "14923230", "7837565751"
TAN, APL, JUC = "7840242793", "8904536288", "8278862731"
N_GIN = "담터 꿀생강차 포션 15개입"
N_JUJ = "꽃샘 꿀대추차"
N_DOR = "갈아만든 도라지배즙 어른용"
N_TAN = "제주 고당도 햇 노지감귤 10kg 로얄과"
N_APL = "로켓프레시 삼봉산 사과 1.5kg(중과 5~7입) × 2봉"
N_JUC = "물타지않은 천혜향·감귤 착즙주스 320ml 8개"

# ═════════ A · 점심 12:00 — 12월 첫날 포근 ═════════
SRC1 = "출처: 더팩트·뉴스S·업코리아(12/1) — 기상청"
n = 5
a1 = [
    a_slide(1, n, """<div class="tag">생활 · 날씨</div>
<h1>12월 첫날<br><span class="hl">초봄처럼 포근</span></h1>
<p class="lead">낮 최고 11~20도<br>내일 아침은 다시 쌀쌀</p>""", SRC1, DL),
    a_slide(2, n, """<h2>오늘 <span class="hl">전국 기온</span></h2>
<div class="fig"><div><small>아침 최저</small><strong>1~13도</strong></div><div><small>낮 최고</small><strong>11~20도</strong></div></div>
<div class="box">서울 낮 <b class="hl">12~13도</b> · 부산 <b class="hl">20도</b><br>평년보다 높은 기온</div>""", SRC1, DL),
    a_slide(3, n, """<h2>내일(2일) <span class="hl">아침</span></h2>
<div class="fig"><div><small>아침 최저</small><strong>-2~9도</strong></div><div><small>낮 최고</small><strong>12~20도</strong></div></div>
<div class="box">하루 사이 <b class="hl">기온 변화 커요</b><br>아침 출근길 옷차림 주의</div>""", SRC1, DL),
    a_slide(4, n, """<h2>오늘 <span class="hl">이것도 체크</span></h2>
<ul class="chk"><li>대전·세종·충남·전북 <span class="hl">미세먼지 나쁨</span></li><li>출근길 곳곳 <span class="hl">짙은 안개</span></li><li>강원 동해안 <span class="hl">강풍특보</span></li><li>동해 먼바다 <span class="hl">높은 물결</span></li></ul>""", SRC1, DL),
    a_slide(5, n, f"""<h2>따뜻한 <span class="hl">한 잔</span></h2>
<ol class="prod"><li><b>1</b><img src="{img(GIN)}"><div>꿀생강차 포션<span>담터 · 15개입</span></div></li>
<li><b>2</b><img src="{img(JUJ)}"><div>꿀대추차<span>꽃샘 · 병</span></div></li>
<li><b>3</b><img src="{img(DOR)}"><div>도라지배즙<span>갈아만든 · 어른용</span></div></li></ol>
<p class="lead" style="font-size:36px">🔗 프로필 링크 → 12/1 점심 ①~③</p>""", "", DL),
]
write(DATE, "A", a1, {
    "title": "12월 첫날 낮 최고 20도 포근, 내일 아침 다시 쌀쌀",
    "slot": 1,
    "caption": f"""{DISC}

[생활뉴스] 12월 첫날인데 초봄 느낌 🌤️ 낮 최고 20도

· 1일(화) 아침 최저 1~13도, 낮 최고 11~20도 — 평년보다 높아요
· 서울 낮 12~13도, 광주 18도, 부산 20도
· 대전·세종·충남·전북은 미세먼지 '나쁨', 출근길 곳곳 짙은 안개
· 강원 동해안 강풍특보
· 내일(2일) 아침 최저 -2~9도로 다시 쌀쌀 — 하루 사이 기온 변화가 커요

✔ 내일 아침엔 겉옷 한 겹 더
✔ 미세먼지 '나쁨' 지역은 외출 후 손·얼굴 씻기

🔗 따뜻한 한 잔 ①~③은 프로필 링크에 있어요
🛒 더 많은 먹거리는 @0315_pick

출처: 더팩트·뉴스S·업코리아(2026.12.01) — 기상청 예보

#광고 #생활뉴스 #날씨 #12월 #생강차 #대추차 #도라지배즙""",
    "products": [prod(1, GIN, N_GIN, "A"), prod(2, JUJ, N_JUJ, "A"), prod(3, DOR, N_DOR, "A")],
})

# ═════════ A2 · 퇴근길 18:00 — 감귤·사과 생산 증가 ═════════
SRC2 = "출처: 파이낸셜뉴스(11/15)·SBS Biz(11/5) — 농촌경제연구원·KAMIS"
n = 5
a2 = [
    a_slide(1, n, """<div class="tag">생활 · 물가</div>
<h1>귤·사과<br><span class="hl">많이 열렸다</span></h1>
<p class="lead">생산량 늘어<br>연말 과일값 부담 덜 듯</p>""", SRC2, DL),
    a_slide(2, n, """<h2>올해 <span class="hl">생산량</span> 전망</h2>
<div class="fig"><div><small>노지감귤</small><strong>43.3만t</strong></div><div><small>사과</small><strong>49.6만t</strong></div></div>
<div class="box">작년보다 감귤 <b class="hl">5.6%↑</b> · 사과 <b class="hl">10.8%↑</b><br>농촌경제연구원 전망</div>""", SRC2, DL),
    a_slide(3, n, """<h2>12월 <span class="hl">출하량</span> 전망</h2>
<div class="fig"><div><small>감귤</small><strong>5.2%↑</strong></div><div><small>사과(12월 이후)</small><strong>4.2%↑</strong></div></div>
<div class="box">사과 소매가(10개) <b class="hl">1만8281원</b><br>1년 전보다 <b class="hl">30.68%</b> 내려 (11/13)</div>""", SRC2, DL),
    a_slide(4, n, """<h2>장보기 <span class="hl">팁</span></h2>
<ul class="chk"><li>감귤 <span class="hl">12월부터 본격</span> 출하</li><li>"12월 들어 <span class="hl">많이 저렴해질 것</span>"</li><li>귤은 <span class="hl">서늘한 곳</span>에 보관</li><li>무른 귤은 <span class="hl">바로 골라내기</span></li></ul>""", SRC2, DL),
    a_slide(5, n, f"""<h2>제철 <span class="hl">과일 바구니</span></h2>
<ol class="prod"><li><b>1</b><img src="{img(TAN)}"><div>제주 노지감귤<span>10kg · 로얄과</span></div></li>
<li><b>2</b><img src="{img(APL)}"><div>삼봉산 사과<span>1.5kg × 2봉</span></div></li>
<li><b>3</b><img src="{img(JUC)}"><div>천혜향·감귤 착즙주스<span>320ml × 8개</span></div></li></ol>
<p class="lead" style="font-size:36px">🔗 프로필 링크 → 12/1 저녁 ①~③</p>""", "", DL),
]
write(DATE, "A2", a2, {
    "title": "감귤·사과 생산 늘어, 12월 감귤 출하 5.2% 증가 전망",
    "slot": 2,
    "caption": f"""{DISC}

[생활뉴스] 귤·사과 많이 열렸다 🍊🍎 연말 과일값 부담 덜 듯

· 올해 노지감귤 생산량 43만3천t, 작년보다 5.6% 증가 전망
· 12월 감귤 출하량은 작년보다 5.2% 늘 전망
· 사과 생산량 49만6천t(+10.8%), 12월 이후 출하량 4.2% 증가 전망
· 사과 소매가(10개) 1만8281원 — 1년 전보다 30.68% 내려 (11/13 기준)
· 농식품부 관계자 "12월 들어 감귤 가격이 많이 저렴해질 것"

✔ 귤은 서늘하고 바람 통하는 곳에 보관
✔ 무른 귤은 바로 골라내기

🔗 제철 과일 ①~③은 프로필 링크에 있어요
🛒 더 많은 먹거리는 @0315_pick

출처: 파이낸셜뉴스(2026.11.15)·SBS Biz(2026.11.05) — 한국농촌경제연구원 농업관측, 농산물유통정보(KAMIS)

#광고 #생활뉴스 #물가 #감귤 #귤 #사과 #제철과일""",
    "products": [prod(1, TAN, N_TAN, "A"), prod(2, APL, N_APL, "A"), prod(3, JUC, N_JUC, "A")],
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


write(DATE, "B", [poll("12월인데 낮 20도?<br>오늘 내 음료는? ☕", "12월 첫날 포근, 내일 아침 다시 쌀쌀 · 기상청",
                       [("그래도 아이스 아메리카노", "얼죽아는 계절을 안 탐"), ("따뜻한 라떼", "12월은 12월"),
                        ("편의점 온장고 캔커피", "손난로 겸용"), ("사무실에서 꿀생강차", "한 포 뜯어 타 먹기")], GIN)], {
    "title": "포근한 12월 첫날 음료 투표",
    "slot": 1,
    "caption": f"""{DISC}

📊 12월인데 낮 20도? 오늘 내 음료는? ☕
댓글에 번호로 투표해주세요!

1️⃣ 그래도 아이스 아메리카노
2️⃣ 따뜻한 라떼
3️⃣ 편의점 온장고 캔커피
4️⃣ 사무실에서 꿀생강차

※ 1일 낮 최고 11~20도, 2일 아침 -2~9도 (기상청 예보, 더팩트·업코리아 12/1)

🔗 4번 담터 꿀생강차 포션 링크는 프로필에
👥 한겨울에도 얼죽아인 친구 태그

#광고 #투표 #공감 #12월 #얼죽아 #생강차""",
    "products": [prod(1, GIN, N_GIN, "B")],
})

write(DATE, "B2", [poll("귤 한 박스 사면<br>나는 어떤 타입? 🍊", "올해 노지감귤 생산 5.6% 증가 전망 · 농촌경제연구원",
                        [("앉은자리에서 10개 순삭", "손끝이 노래짐"), ("하얀 실까지 다 떼는 장인", "한 개에 5분"),
                         ("냉장고에 넣어 시원하게", "차가운 귤 파"), ("10kg 박스로 쟁여두기", "겨울 내내 귤 부자")], TAN)], {
    "title": "귤 한 박스 타입 투표",
    "slot": 2,
    "caption": f"""{DISC}

📊 귤 한 박스 사면 나는 어떤 타입? 🍊
댓글에 번호로 투표해주세요!

1️⃣ 앉은자리에서 10개 순삭
2️⃣ 하얀 실까지 다 떼는 장인
3️⃣ 냉장고에 넣어 시원하게
4️⃣ 10kg 박스로 쟁여두기

※ 올해 노지감귤 생산량 43만3천t, 작년보다 5.6% 증가 전망 (농촌경제연구원, 파이낸셜뉴스 11/15)

🔗 4번 제주 노지감귤 10kg 링크는 프로필에
👥 귤 까면 손 노래지는 친구 태그

#광고 #투표 #공감 #귤 #감귤 #겨울간식""",
    "products": [prod(1, TAN, N_TAN, "B")],
})

# ═════════ C · 상품소개 ═════════
NOTE = "12/1 쿠팡 검색 기준 · 가격은 바뀔 수 있어요"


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
    c_cover("12월 첫날 포근 🌤️", "내일 아침엔", "따뜻한 한 잔", "BEST3", [GIN, JUJ, DOR]),
    c_prod(1, "0238", GIN, "꿀생강차<br>포션", ["담터 꿀생강차", "한 잔씩 뜯는 포션형", "15개입"],
           ["💰 1만원 이하", "📦 로켓배송"]),
    c_prod(2, "0239", JUJ, "꿀<br>대추차", ["꽃샘 꿀대추차", "병에 담긴 차 원액", "뜨거운 물에 타 먹기"],
           ["💰 1만원대", "📦 로켓배송"]),
    c_prod(3, "0240", DOR, "도라지<br>배즙", ["갈아만든 도라지배즙", "어른용", "파우치형"],
           ["💰 2만원대", "📦 로켓배송"]),
    c_howto("0238~0240"),
], {
    "title": "내일 아침 따뜻한 한 잔 BEST3",
    "slot": 1,
    "caption": f"""{DISC}

12월 첫날 포근 🌤️ 내일 아침엔 따뜻한 한 잔 BEST3

❤️구매 방법❤️
프로필 링크 클릭 → 품번 검색

1. 담터 꿀생강차 포션 15개입 💛 품번 0238
한 잔씩 뜯어 타 먹는 포션형 꿀생강차.

2. 꽃샘 꿀대추차 💛 품번 0239
병에 담긴 대추차, 뜨거운 물에 타 먹기.

3. 갈아만든 도라지배즙 어른용 💛 품번 0240
하나씩 꺼내 마시는 파우치형 배즙.

✔ 1일 낮 최고 11~20도, 2일 아침 -2~9도로 다시 쌀쌀

※ 날씨: 기상청 예보(더팩트·업코리아 12/1)
※ {NOTE}

#광고 #쿠팡추천템 #식품 #생강차 #대추차 #도라지배즙 #겨울차""",
    "products": [prod(1, GIN, N_GIN, "C", "0238"), prod(2, JUJ, N_JUJ, "C", "0239"), prod(3, DOR, N_DOR, "C", "0240")],
})

write(DATE, "C2", [
    c_cover("귤·사과 풍년 🍊", "12월", "제철 과일", "BEST3", [TAN, APL, JUC]),
    c_prod(1, "0241", TAN, "제주<br>노지감귤", ["제주 고당도 햇 노지감귤", "10kg 로얄과", "한 박스 쟁여두기"],
           ["💰 2만원대", "📦 10kg"]),
    c_prod(2, "0242", APL, "삼봉산<br>사과", ["로켓프레시", "1.5kg(중과 5~7입)", "2봉 구성"],
           ["💰 2만원대", "📦 로켓프레시"]),
    c_prod(3, "0243", JUC, "천혜향·감귤<br>착즙주스", ["물타지 않은 착즙주스", "320ml", "8개 구성"],
           ["💰 2만원대", "📦 로켓배송"]),
    c_howto("0241~0243"),
], {
    "title": "12월 제철 과일 BEST3",
    "slot": 2,
    "caption": f"""{DISC}

귤·사과 풍년 🍊 12월 제철 과일 BEST3

❤️구매 방법❤️
프로필 링크 클릭 → 품번 검색

1. 제주 고당도 햇 노지감귤 10kg 로얄과 💛 품번 0241
겨울 내내 꺼내 먹는 10kg 한 박스.

2. 로켓프레시 삼봉산 사과 1.5kg × 2봉 💛 품번 0242
중과 5~7입 1.5kg 2봉, 로켓프레시 배송.

3. 물타지않은 천혜향·감귤 착즙주스 320ml 8개 💛 품번 0243
까기 귀찮을 땐 착즙주스로.

✔ 올해 노지감귤 생산량 43만3천t(+5.6%), 12월 출하량 5.2% 증가 전망

※ 과일 전망: 한국농촌경제연구원(파이낸셜뉴스 11/15·SBS Biz 11/5)
※ {NOTE}

#광고 #쿠팡추천템 #식품 #감귤 #사과 #착즙주스 #제철과일""",
    "products": [prod(1, TAN, N_TAN, "C", "0241"), prod(2, APL, N_APL, "C", "0242"), prod(3, JUC, N_JUC, "C", "0243")],
})
print("ok")
