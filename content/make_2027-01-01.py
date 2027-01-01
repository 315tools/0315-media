"""2027-01-01(금, 식품의 날) 게시물 6개 → docs/posts/2027-01-01/{A,B,C,A2,B2,C2}
점심: 새해 첫날 한파, 서울 아침 영하 14도·낮에도 영하 7도(톱스타뉴스·뉴시스 1/1, 기상청) → 몸 녹이는 따뜻한 차
퇴근길(릴스): 새해 결심 1위 '운동 더 하기'(YouGov 미국 43%, Ipsos 30개국 75%) → 작심삼일 막는 단백질 간식
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from templates import (A_CSS, AD, B_CSS, C_CSS, DISC, ROOT, a_slide, c_foot, c_prod, code_for, img, page, write)  # noqa: E402,F401

DATE = "2027-01-01"
DL = "2027.01.01 (금)"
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


YUJA, GINGER, JUJUBE = "9319259", "5465978487", "4400892594"
BAR, CHICK, YOG = "332471584", "8176622053", "8115433203"
N_YUJA = "자연생각 유자차 스틱 50개입"
N_GINGER = "다미즐 봉밀 생강차 2kg"
N_JUJUBE = "담터 꿀대추차"
N_BAR = "곰곰 단백질바"
N_CHICK = "더하닭 닭가슴살 스테이크 오리지널 90g 30개"
N_YOG = "팜프레쉬 무가당 그릭요거트 1.2kg"
K = {p: code_for(p) for p in (YUJA, GINGER, JUJUBE, BAR, CHICK, YOG)}

# ═════════ A · 점심 12:00 — 새해 첫날 한파 ═════════
SRC_W = "출처: 톱스타뉴스(1/1) — 기상청"
SRC_W2 = "출처: 톱스타뉴스(1/1) · 뉴시스(1/1) — 기상청"
n = 5
a1 = [
    a_slide(1, n, """<div class="tag">생활 · 날씨</div>
<h1>새해 첫날<br>서울 아침<br><span class="hl">영하 14도</span></h1>
<p class="lead">낮에도 영하 7도<br>경기 북부 체감 -20도 안팎</p>""", SRC_W2, DL),
    a_slide(2, n, """<h2>오늘 <span class="hl">기온</span></h2>
<div class="fig"><div><small>전국 아침</small><strong>-16~-3도</strong></div><div><small>낮 최고</small><strong>-8~1도</strong></div></div>
<div class="box">서울·경기·인천·부산<br><b class="hl">한파주의보</b></div>""", SRC_W, DL),
    a_slide(3, n, """<h2>호남·제주 <span class="hl">많은 눈</span></h2>
<ul class="chk"><li>전북 서해안 <span class="hl">5~15㎝</span><br>많은 곳 25㎝ 이상</li><li>제주 산지 <span class="hl">10~20㎝</span><br>많은 곳 30㎝ 이상</li><li>3일 오전까지 이어져요</li></ul>""", SRC_W, DL),
    a_slide(4, n, """<h2>주말 <span class="hl">날씨</span></h2>
<div class="fig"><div><small>2일 아침</small><strong>-13~2도</strong></div><div><small>3일 아침</small><strong>-15~-1도</strong></div></div>
<div class="box">3일 밤부터 <b class="hl">수도권·중부</b><br>다시 눈</div>""", SRC_W, DL),
    a_slide(5, n, f"""<h2>몸 녹이는 <span class="hl">따뜻한 차</span></h2>
<ol class="prod"><li><b>1</b><img src="{img(YUJA)}"><div>유자차 스틱<span>품번 {K[YUJA]} · 50개입</span></div></li>
<li><b>2</b><img src="{img(GINGER)}"><div>봉밀 생강차<span>품번 {K[GINGER]} · 2kg 대용량</span></div></li>
<li><b>3</b><img src="{img(JUJUBE)}"><div>꿀대추차<span>품번 {K[JUJUBE]} · 1만원 미만</span></div></li></ol>
<p class="lead" style="font-size:36px">🔗 프로필 링크 → 품번 검색</p>""", "", DL),
]
write(DATE, "A", a1, {
    "title": "새해 첫날 한파, 서울 아침 영하 14도·낮에도 영하 7도",
    "caption": f"""{DISC}

새해 첫날 나가는 친구한테 보내주세요 🥶 [생활뉴스] 새해 첫날 서울 아침 영하 14도, 낮에도 영하 7도

· 전국 아침 최저 -16~-3도, 낮 최고 -8~1도 (기상청)
· 서울·경기·인천·부산 한파주의보, 강원·경북 일부 산지 한파경보
· 경기 북부 아침 체감온도 -20도 안팎
· 호남·제주 대설: 전북 서해안 5~15㎝(많은 곳 25㎝ 이상), 제주 산지 10~20㎝(많은 곳 30㎝ 이상), 3일 오전까지
· 2일 아침 -13~2도, 3일 아침 -15~-1도. 3일 밤부터 수도권·중부 다시 눈

✔ 나갔다 들어오면 따뜻한 차 한 잔

🔗 몸 녹이는 차: 품번 {K[YUJA]} · {K[GINGER]} · {K[JUJUBE]} → 프로필 링크에서 번호 검색

출처: 톱스타뉴스(2027.01.01) · 뉴시스(2027.01.01) — 기상청

#광고 #생활뉴스 #오늘날씨 #한파 #새해첫날""",
    "products": [prod(1, YUJA, N_YUJA, "A"), prod(2, GINGER, N_GINGER, "A"), prod(3, JUJUBE, N_JUJUBE, "A")],
})

# ═════════ A2 · 퇴근길 18:00 — 새해 결심 1위 '운동' (릴스) ═════════
SRC_R = "출처: 개러지짐프로덕츠(12/31) — YouGov(12/29)"
SRC_R2 = "출처: IBTimes(12/30) — Ipsos"
n = 5
a2 = [
    a_slide(1, n, """<div class="tag">생활 · 새해</div>
<h1>새해 결심<br>올해도 1위는<br><span class="hl">'운동'</span></h1>
<p class="lead">미국 YouGov 43%<br>30개국 Ipsos 75%</p>""", SRC_R + " · " + SRC_R2.replace("출처: ", ""), DL),
    a_slide(2, n, """<h2>미국 <span class="hl">새해 결심 TOP3</span></h2>
<div class="fig"><div><small>운동 더 하기</small><strong>43%</strong></div><div><small>건강하게 먹기</small><strong>40%</strong></div></div>
<div class="box">3위 몸 건강 챙기기 <b class="hl">39%</b><br>성인 1,071명 · 12/16~18 조사</div>""", SRC_R, DL),
    a_slide(3, n, """<h2>30개국 <span class="hl">조사</span></h2>
<div class="fig"><div><small>가족·친구와 시간</small><strong>82%</strong></div><div><small>운동 더 하기</small><strong>75%</strong></div></div>
<div class="box">2만2천여 명 응답<br>운동이 <b class="hl">2위</b></div>""", SRC_R2, DL),
    a_slide(4, n, """<h2>작심삼일 <span class="hl">피하려면</span></h2>
<ul class="chk"><li>목표는 <span class="hl">작게</span><br>주 3번 걷기부터</li><li>먹는 건 <span class="hl">미리</span> 챙겨 두기</li><li>빼먹은 날은<br><span class="hl">다음 날 다시</span></li></ul>""", "", DL),
    a_slide(5, n, f"""<h2>운동 결심 <span class="hl">간식템</span></h2>
<ol class="prod"><li><b>1</b><img src="{img(BAR)}"><div>단백질바<span>품번 {K[BAR]} · 가방에 쏙</span></div></li>
<li><b>2</b><img src="{img(CHICK)}"><div>닭가슴살 스테이크<span>품번 {K[CHICK]} · 90g 30개</span></div></li>
<li><b>3</b><img src="{img(YOG)}"><div>무가당 그릭요거트<span>품번 {K[YOG]} · 1.2kg</span></div></li></ol>
<p class="lead" style="font-size:36px">🔗 프로필 링크 → 품번 검색</p>""", "", DL),
]
write(DATE, "A2", a2, {
    "title": "새해 결심 1위는 올해도 '운동 더 하기'",
    "caption": f"""{DISC}

"올해는 진짜 운동한다" 한 친구한테 보내주세요 💪 [생활정보] 새해 결심 1위는 올해도 '운동 더 하기'

· 미국 YouGov 조사(성인 1,071명, 12/16~18): 새해 결심을 하거나 고민 중인 사람 중 '운동 더 하기' 43%로 1위
· 2위 건강하게 먹기 40%, 3위 몸 건강 챙기기 39%
· 30개국 2만2천여 명 Ipsos 조사: 가족·친구와 시간 더 보내기 82%, 운동 더 하기 75%

✔ 목표는 작게, 먹는 건 미리 챙겨 두기

🔗 운동 결심 간식템: 품번 {K[BAR]} · {K[CHICK]} · {K[YOG]} → 프로필 링크에서 번호 검색

출처: 개러지짐프로덕츠(2026.12.31) — YouGov(2026.12.29) · IBTimes(2026.12.30) — Ipsos

#광고 #생활정보 #새해목표 #운동 #작심삼일""",
    "products": [prod(1, BAR, N_BAR, "A"), prod(2, CHICK, N_CHICK, "A"), prod(3, YOG, N_YOG, "A")],
}, reel={"style": "A", "scenes": [
    {"type": "hook", "tag": "새해 결심", "title": "올해도<br>1위는<br><em>'운동'</em>", "sub": "너도 적었지?"},
    {"type": "fact", "label": "미국 새해 결심 1위 운동", "value": "43%", "note": "2위 건강하게 먹기 40%",
     "src": "YouGov 12/29"},
    {"type": "fact", "label": "30개국 '운동 더 하기'", "value": "75%", "note": "1위는 가족·친구와 시간 82%",
     "src": "Ipsos · IBTimes 12/30"},
    {"type": "cta", "title": "먹는 건<br><em>미리</em> 챙기기", "pids": [BAR, CHICK, YOG]},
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


write(DATE, "B", [poll("영하 14도 외출 🥶<br>집에 오면 제일 먼저?", "새해 첫날 서울 아침 영하 14도 (기상청)",
                       [("보일러 온도 올리기", "일단 1도만 더"), ("전기장판 속으로", "오늘은 안 나감"),
                        ("손부터 녹이기", "비비고 또 비비고"), ("유자차 한 잔", f"품번 {K[YUJA]}")], YUJA)], {
    "title": "영하 14도 외출, 집에 오면 제일 먼저? 투표",
    "caption": f"""{DISC}

추위 많이 타는 친구 태그 🥶 영하 14도 뚫고 집에 오면 제일 먼저 하는 건?
댓글에 번호로 투표해주세요!

1️⃣ 보일러 온도 올리기
2️⃣ 전기장판 속으로
3️⃣ 손부터 녹이기
4️⃣ 유자차 한 잔

※ 새해 첫날 서울 아침 영하 14도, 낮에도 영하 7도 (톱스타뉴스 1/1, 기상청)

🔗 4번 유자차 스틱 품번 {K[YUJA]} → 프로필 링크에서 번호 검색

#광고 #투표 #공감 #한파 #새해첫날""",
    "products": [prod(1, YUJA, N_YUJA, "B")],
})

write(DATE, "B2", [poll("새해 운동 결심 💪<br>며칠 갈 것 같아?", "새해 결심 1위 '운동 더 하기' (YouGov 12/29)",
                        [("3일", "작심삼일 국룰"), ("일주일", "첫 주말이 고비"),
                         ("한 달", "1월까지는 간다"), ("1년 간다", f"단백질바 품번 {K[BAR]}")], BAR)], {
    "title": "새해 운동 결심, 며칠 갈까? 투표",
    "caption": f"""{DISC}

"올해는 운동" 외친 친구 태그 💪 새해 운동 결심, 솔직히 며칠 갈 것 같아요?
댓글에 번호로 투표해주세요!

1️⃣ 3일
2️⃣ 일주일
3️⃣ 한 달
4️⃣ 1년 간다

※ 미국 YouGov 조사에서 새해 결심 1위 '운동 더 하기' 43% (개러지짐프로덕츠 12/31)

🔗 4번 단백질바 품번 {K[BAR]} → 프로필 링크에서 번호 검색

#광고 #투표 #공감 #새해목표 #작심삼일""",
    "products": [prod(1, BAR, N_BAR, "B")],
}, reel={"style": "B", "scenes": [
    {"type": "hook", "tag": "오늘의 투표", "title": "운동 결심<br>솔직히<br><em>며칠 감?</em>", "sub": "새해 결심 1위는 또 운동"},
    {"type": "poll", "title": "새해 운동 결심, 며칠 갈까?", "options": ["3일", "일주일", "한 달", "1년 간다"], "pid": BAR},
    {"type": "cta", "title": "4번 고른 분<br><em>간식부터 챙기기</em>", "pids": [BAR]},
]})

# ═════════ C · 상품소개 ═════════

NOTE = "1/1 쿠팡 검색 기준 · 가격은 바뀔 수 있어요"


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
    c_cover("새해 첫날 영하 14도 🥶", "몸 녹이는", "따뜻한 차", "BEST3", [YUJA, GINGER, JUJUBE]),
    c_prod(1, K[YUJA], YUJA, "유자차<br>스틱 50개입", ["자연생각 유자차", "한 포씩 뜯어 타 먹는", "회사 서랍에 두기 좋은"],
           ["💰 1만원대", "🚀 로켓배송"]),
    c_prod(2, K[GINGER], GINGER, "봉밀<br>생강차 2kg", ["다미즐 대용량", "숟가락으로 떠서 물에", "식구 많은 집에 넉넉하게"],
           ["💰 1만원대", "🚀 로켓배송"]),
    c_prod(3, K[JUJUBE], JUJUBE, "꿀<br>대추차", ["담터 꿀대추차", "따뜻한 물에 한 스푼", "처음 사 보기 부담 없는 가격"],
           ["💰 1만원 미만", "🚀 로켓배송"]),
    c_howto(f"{K[YUJA]} · {K[GINGER]} · {K[JUJUBE]}"),
], {
    "title": "몸 녹이는 따뜻한 차 BEST3",
    "caption": f"""{DISC}

추위 많이 타는 친구한테 보내주세요 🥶 새해 첫날 서울 영하 14도 — 몸 녹이는 따뜻한 차 BEST3

❤️구매 방법❤️
프로필 링크 클릭 → 품번 검색

1. {N_YUJA} 💛 품번 {K[YUJA]}
한 포씩 뜯어 타 먹는 유자차 스틱. 회사 서랍에 두기 좋아요. 로켓배송.

2. {N_GINGER} 💛 품번 {K[GINGER]}
숟가락으로 떠서 물에 타는 2kg 대용량 생강차. 로켓배송.

3. {N_JUJUBE} 💛 품번 {K[JUJUBE]}
따뜻한 물에 한 스푼 타는 꿀대추차. 1만원 미만. 로켓배송.

✔ 1월 1일 전국 아침 -16~-3도, 낮에도 대부분 영하
✔ 3일 밤부터 수도권·중부 다시 눈

※ 톱스타뉴스(1/1) — 기상청
※ {NOTE}

#광고 #쿠팡추천템 #한파 #겨울차 #유자차""",
    "products": [prod(1, YUJA, N_YUJA, "C"), prod(2, GINGER, N_GINGER, "C"), prod(3, JUJUBE, N_JUJUBE, "C")],
})

write(DATE, "C2", [
    c_cover("새해 결심 1위 '운동' 💪", "작심삼일", "막는 간식", "BEST3", [BAR, CHICK, YOG]),
    c_prod(1, K[BAR], BAR, "곰곰<br>단백질바", ["가방에 넣어 다니는", "운동 전후 한 개씩", "쿠팡 곰곰 브랜드"],
           ["💰 2만원대", "🚀 로켓배송"]),
    c_prod(2, K[CHICK], CHICK, "닭가슴살<br>스테이크 30개", ["더하닭 오리지널 90g", "데우기만 하면 한 끼", "한 달 치 넉넉하게"],
           ["💰 3만원대", "📦 무료배송"]),
    c_prod(3, K[YOG], YOG, "무가당<br>그릭요거트 1.2kg", ["팜프레쉬 대용량", "아침에 한 그릇", "과일·견과 올려 먹기"],
           ["💰 1만원대", "🚀 로켓프레시"]),
    c_howto(f"{K[BAR]} · {K[CHICK]} · {K[YOG]}"),
], {
    "title": "작심삼일 막는 운동 간식 BEST3",
    "caption": f"""{DISC}

"올해는 운동" 외친 친구한테 보내주세요 💪 새해 결심 1위 '운동' — 작심삼일 막는 간식 BEST3

❤️구매 방법❤️
프로필 링크 클릭 → 품번 검색

1. {N_BAR} 💛 품번 {K[BAR]}
가방에 넣어 다니기 좋은 단백질바. 로켓배송.

2. {N_CHICK} 💛 품번 {K[CHICK]}
데우기만 하면 되는 닭가슴살 스테이크 30개. 무료배송.

3. {N_YOG} 💛 품번 {K[YOG]}
아침에 과일 올려 먹기 좋은 무가당 그릭요거트 1.2kg. 로켓프레시.

✔ 미국 YouGov 조사 새해 결심 1위 '운동 더 하기' 43%, 2위 '건강하게 먹기' 40%
✔ 30개국 Ipsos 조사에서도 '운동 더 하기' 75%

※ 개러지짐프로덕츠(12/31) — YouGov · IBTimes(12/30) — Ipsos
※ {NOTE}

#광고 #쿠팡추천템 #새해목표 #단백질간식 #작심삼일""",
    "products": [prod(1, BAR, N_BAR, "C"), prod(2, CHICK, N_CHICK, "C"), prod(3, YOG, N_YOG, "C")],
}, reel={"style": "C", "scenes": [
    {"type": "hook", "tag": "BEST 3", "title": "작심삼일<br><em>막는 간식</em>", "sub": "새해 결심 1위는 운동",
     "pids": [BAR, CHICK, YOG]},
    {"type": "prod", "pid": BAR, "name": "곰곰 단백질바", "point": "가방에 쏙 넣어 다니는", "meta": "2만원대 · 로켓배송"},
    {"type": "prod", "pid": CHICK, "name": "닭가슴살 스테이크 30개", "point": "데우기만 하면 한 끼", "meta": "3만원대 · 무료배송"},
    {"type": "prod", "pid": YOG, "name": "무가당 그릭요거트", "point": "1.2kg 대용량", "meta": "1만원대 · 로켓프레시"},
    {"type": "cta", "title": "마음에 드는<br><em>번호</em> 저장!", "pids": [BAR, CHICK, YOG]},
]})
print("ok", K)
