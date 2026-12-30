"""2026-12-30(수, 특이한 상품의 날) 게시물 6개 → docs/posts/2026-12-30/{A,B,C,A2,B2,C2}
점심: 31일 전국 눈·비 뒤 새해 첫날 아침 최저 영하 15도, 첫 해돋이 독도 7시26분·서울 7시47분 → 해돋이 보러 갈 때 따뜻한 특이템
퇴근길(릴스): 2030 미혼남녀 54% 새해 목표 '경제적 안정'(듀오) → 돈 모으는 재미 특이템
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from templates import (A_CSS, AD, B_CSS, C_CSS, DISC, ROOT, a_slide, c_foot, c_prod, code_for, img, page, write)  # noqa: E402,F401

DATE = "2026-12-30"
DL = "2026.12.30 (수)"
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


HAND, SEAT, SOLE = "9225845510", "8401698390", "8510773255"
JAR, BIND, BOOK = "8580250283", "9667514549", "9785970219"
N_HAND = "핫뜨하트 오로라 듀얼 충전식 손난로 보조배터리"
N_SEAT = "아이리버 휴대용 엉뜨 USB 온열 방석"
N_SOLE = "홈스타 카본 USB 충전형 온열깔창"
N_JAR = "디지털 카운팅 항아리 동전 저금통"
N_BIND = "아윤 2천만원 목돈 만들기 현금 바인더"
N_BOOK = "맘앤맘 2027년 가계부 부자되기 프로젝트"
K = {p: code_for(p) for p in (HAND, SEAT, SOLE, JAR, BIND, BOOK)}

# ═════════ A · 점심 12:00 — 새해 첫 해돋이, 아침 영하 15도 ═════════
SRC_W = "출처: 톱스타뉴스(12/29) — 기상청"
SRC_S = "출처: 국제뉴스(12/24) — 한국천문연구원"
n = 5
a1 = [
    a_slide(1, n, """<div class="tag">생활 · 날씨</div>
<h1>새해 첫 해 보러 가면<br>아침 <span class="hl">영하 15도</span></h1>
<p class="lead">31일 전국 눈·비 뒤<br>1월 1일 강추위</p>""", "출처: 톱스타뉴스(12/29) — 기상청 · 국제뉴스(12/24)", DL),
    a_slide(2, n, """<h2>새해 첫날 <span class="hl">기온</span></h2>
<div class="fig"><div><small>1월 1일 아침</small><strong>-15~-2도</strong></div><div><small>낮 최고</small><strong>-9~0도</strong></div></div>
<div class="box">31일엔 <b class="hl">전국 눈·비</b><br>30일 밤 제주부터 시작<br>경기 북부·강원 한파주의보</div>""", SRC_W, DL),
    a_slide(3, n, """<h2>첫 해 뜨는 <span class="hl">시각</span></h2>
<div class="fig"><div><small>독도</small><strong>7:26</strong></div><div><small>서울</small><strong>7:47</strong></div></div>
<div class="box">울산 간절곶 <b class="hl">7시 31분</b><br>포항 호미곶·부산 해운대 7시 32분<br>강릉 정동진 7시 39분</div>""", SRC_S, DL),
    a_slide(4, n, """<h2>해돋이 <span class="hl">기다릴 때</span></h2>
<ul class="chk"><li>해 뜨기 전 30분 전후부터<br><span class="hl">하늘이 밝아져요</span></li><li>서울 시민박명 <span class="hl">7시 18분</span><br>간절곶 7시 3분</li><li>올해 마지막 해넘이<br>서울 31일 <span class="hl">오후 5시 23분</span></li></ul>""", SRC_S, DL),
    a_slide(5, n, f"""<h2>해돋이 <span class="hl">따뜻템</span></h2>
<ol class="prod"><li><b>1</b><img src="{img(HAND)}"><div>충전식 손난로<span>품번 {K[HAND]} · 보조배터리 겸용</span></div></li>
<li><b>2</b><img src="{img(SEAT)}"><div>휴대용 엉뜨 방석<span>품번 {K[SEAT]} · USB 온열</span></div></li>
<li><b>3</b><img src="{img(SOLE)}"><div>USB 온열깔창<span>품번 {K[SOLE]} · 잘라 쓰는</span></div></li></ol>
<p class="lead" style="font-size:36px">🔗 프로필 링크 → 품번 검색</p>""", "", DL),
]
write(DATE, "A", a1, {
    "title": "새해 첫 해 보러 가면 아침 영하 15도, 지역별 해돋이 시각",
    "caption": f"""{DISC}

해돋이 같이 갈 친구한테 보내주세요 🌅 [생활뉴스] 새해 첫날 아침 영하 15도, 첫 해는 독도 7시 26분

· 31일 전국에 눈·비, 30일 밤 제주부터 시작 (기상청)
· 1월 1일 아침 최저 -15~-2도, 낮 최고 -9~0도
· 경기 북부·강원 일부 한파주의보
· 첫 해돋이: 독도 7시 26분, 울산 간절곶 7시 31분, 포항 호미곶·부산 해운대 7시 32분, 강릉 정동진 7시 39분, 서울 7시 47분 (한국천문연구원)
· 31일 올해 마지막 해넘이 서울 오후 5시 23분

✔ 해 뜨기 전부터 기다리니 손·엉덩이·발을 따뜻하게

🔗 해돋이 따뜻템: 품번 {K[HAND]} · {K[SEAT]} · {K[SOLE]} → 프로필 링크에서 번호 검색

출처: 톱스타뉴스(2026.12.29) — 기상청 · 국제뉴스(2026.12.24) — 한국천문연구원

#광고 #생활뉴스 #해돋이 #새해 #오늘날씨""",
    "products": [prod(1, HAND, N_HAND, "A"), prod(2, SEAT, N_SEAT, "A"), prod(3, SOLE, N_SOLE, "A")],
})

# ═════════ A2 · 퇴근길 18:00 — 새해 목표 '경제적 안정' (릴스) ═════════
SRC_D = "출처: 스타데일리뉴스(12/30) — 듀오·마크로밀엠브레인"
n = 5
a2 = [
    a_slide(1, n, """<div class="tag">생활 · 설문</div>
<h1>2030 미혼 <span class="hl">절반 넘게</span><br>새해 목표는<br>'돈'</h1>
<p class="lead">경제적 안정 54%<br>1년 전보다 6%p↑</p>""", SRC_D, DL),
    a_slide(2, n, """<h2>2027 <span class="hl">새해 목표</span></h2>
<div class="fig"><div><small>경제적 안정</small><strong>54%</strong></div><div><small>커리어 성장</small><strong>17%</strong></div></div>
<div class="box">연애·결혼 <b class="hl">15%</b><br>건강 관리 8%<br>작년 경제적 안정은 48%</div>""", SRC_D, DL),
    a_slide(3, n, """<h2>돈 목표는 <span class="hl">이렇게</span></h2>
<div class="fig"><div><small>자산 본격적으로 늘리기</small><strong>51%</strong></div><div><small>저축·소비 균형</small><strong>32%</strong></div></div>
<div class="box">'저축과 소비의 균형'은<br>1년 전 28%에서 <b class="hl">32%로</b></div>""", SRC_D, DL),
    a_slide(4, n, """<h2>2027을 <span class="hl">한 단어로</span></h2>
<ul class="chk"><li>도전 · 전환점<br><span class="hl">각 21%</span></li><li>안정 <span class="hl">15%</span><br>4위 → 3위</li><li>조사: 25~39세 미혼남녀<br><span class="hl">1,000명</span> · 12/16~21</li></ul>""", SRC_D, DL),
    a_slide(5, n, f"""<h2>돈 모으는 <span class="hl">재미템</span></h2>
<ol class="prod"><li><b>1</b><img src="{img(JAR)}"><div>디지털 카운팅 저금통<span>품번 {K[JAR]} · 금액 표시</span></div></li>
<li><b>2</b><img src="{img(BIND)}"><div>목돈 만들기 바인더<span>품번 {K[BIND]} · 현금 챌린지</span></div></li>
<li><b>3</b><img src="{img(BOOK)}"><div>2027 가계부<span>품번 {K[BOOK]} · 캐시북</span></div></li></ol>
<p class="lead" style="font-size:36px">🔗 프로필 링크 → 품번 검색</p>""", "", DL),
]
write(DATE, "A2", a2, {
    "title": "2030 미혼 절반 넘게, 새해 목표는 '경제적 안정'",
    "caption": f"""{DISC}

새해엔 돈 모으자던 친구한테 보내주세요 💰 [생활정보] 2030 미혼 54%, 새해 목표는 '경제적 안정'

· 2027 새해 목표: 경제적 안정 54%(1년 전 48%), 커리어 성장 17%, 연애·결혼 15%, 건강 관리 8%
· 경제 목표: '자산을 본격적으로 늘리고 싶다' 51%, '저축과 소비의 균형' 32%(1년 전 28%)
· 2027을 표현하는 단어: 도전·전환점 각 21%, 안정 15%, 희망 12%
· 조사: 결혼정보회사 듀오·마크로밀엠브레인, 전국 25~39세 미혼남녀 1,000명, 12월 16~21일

🔗 돈 모으는 재미템: 품번 {K[JAR]} · {K[BIND]} · {K[BOOK]} → 프로필 링크에서 번호 검색

출처: 스타데일리뉴스(2026.12.30) — 듀오·마크로밀엠브레인

#광고 #생활정보 #새해목표 #저축 #가계부""",
    "products": [prod(1, JAR, N_JAR, "A"), prod(2, BIND, N_BIND, "A"), prod(3, BOOK, N_BOOK, "A")],
}, reel={"style": "A", "scenes": [
    {"type": "hook", "tag": "새해 목표", "title": "2030 미혼<br><em>2명 중 1명</em><br>올해는 '돈'", "sub": "경제적 안정 54%"},
    {"type": "fact", "label": "새해 목표 '경제적 안정'", "value": "54%", "note": "1년 전 48%보다 늘었어요",
     "src": "스타데일리뉴스 12/30 · 듀오"},
    {"type": "fact", "label": "'저축과 소비의 균형'", "value": "32%", "note": "1년 전 28%",
     "src": "스타데일리뉴스 12/30 · 듀오"},
    {"type": "fact", "label": "2027을 한 단어로", "value": "도전", "note": "전환점과 함께 각 21%",
     "src": "스타데일리뉴스 12/30 · 듀오"},
    {"type": "cta", "title": "올해는<br><em>재밌게</em> 모으기", "pids": [JAR, BIND, BOOK]},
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


write(DATE, "B", [poll("해돋이 기다릴 때 🌅<br>제일 먼저 얼어붙는 곳?", "1월 1일 아침 -15~-2도 (기상청)",
                       [("손가락", "사진 찍다 감각 실종"), ("귀·코끝", "빨개지는 건 기본"),
                        ("발가락", "운동화 신고 온 죄"), ("엉덩이", f"엉뜨 방석 · 품번 {K[SEAT]}")], SEAT)], {
    "title": "해돋이 기다릴 때 제일 먼저 얼어붙는 곳은? 투표",
    "caption": f"""{DISC}

해돋이 메이트 태그 🌅 해 뜨길 기다릴 때 제일 먼저 얼어붙는 곳은?
댓글에 번호로 투표해주세요!

1️⃣ 손가락
2️⃣ 귀·코끝
3️⃣ 발가락
4️⃣ 엉덩이

※ 1월 1일 아침 -15~-2도 (톱스타뉴스 12/29, 기상청) · 첫 해 서울 7시 47분 (국제뉴스 12/24, 한국천문연구원)

🔗 4번 휴대용 엉뜨 방석 품번 {K[SEAT]} → 프로필 링크에서 번호 검색

#광고 #투표 #공감 #해돋이 #새해""",
    "products": [prod(1, SEAT, N_SEAT, "B")],
})

write(DATE, "B2", [poll("2027 돈 모으기 💰<br>나는 어떤 스타일?", "2030 미혼 54% 새해 목표 '경제적 안정' (듀오)",
                        [("월급날 자동이체", "있는 줄 모르고 모으기"), ("무지출 챌린지", "냉장고 파먹기"),
                         ("앱테크 출석체크", "티끌 모아 티끌"), ("현금 봉투 바인더", f"목돈 바인더 · 품번 {K[BIND]}")], BIND)], {
    "title": "2027 돈 모으기, 나는 어떤 스타일? 투표",
    "caption": f"""{DISC}

올해 같이 돈 모을 친구 태그 💰 2027 돈 모으기, 나는 어떤 스타일?
댓글에 번호로 투표해주세요!

1️⃣ 월급날 자동이체
2️⃣ 무지출 챌린지
3️⃣ 앱테크 출석체크
4️⃣ 현금 봉투 바인더

※ 25~39세 미혼남녀 54%가 새해 목표로 '경제적 안정' (스타데일리뉴스 12/30, 듀오)

🔗 4번 목돈 만들기 현금 바인더 품번 {K[BIND]} → 프로필 링크에서 번호 검색

#광고 #투표 #공감 #새해목표 #저축""",
    "products": [prod(1, BIND, N_BIND, "B")],
}, reel={"style": "B", "scenes": [
    {"type": "hook", "tag": "오늘의 투표", "title": "올해 돈 모으기<br>나는<br><em>몇 번?</em>", "sub": "새해 목표 1위 '경제적 안정'"},
    {"type": "poll", "title": "2027 돈 모으기 스타일은?", "options": ["월급날 자동이체", "무지출 챌린지", "앱테크 출석체크", "현금 봉투 바인더"], "pid": BIND},
    {"type": "cta", "title": "4번 고른 분<br><em>봉투 채우기</em>", "pids": [BIND]},
]})

# ═════════ C · 상품소개 ═════════
NOTE = "12/30 쿠팡 검색 기준 · 가격은 바뀔 수 있어요"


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
    c_cover("새해 첫날 아침 영하 15도 🌅", "해돋이", "따뜻템", "BEST3", [HAND, SEAT, SOLE]),
    c_prod(1, K[HAND], HAND, "충전식<br>손난로", ["핫뜨하트 오로라 듀얼", "손난로 + 보조배터리 겸용", "해 뜨기 전 손 녹이기"],
           ["💰 3만원대", "🚀 로켓배송"]),
    c_prod(2, K[SEAT], SEAT, "휴대용<br>엉뜨 방석", ["아이리버 USB 온열 방석", "차가운 바위·벤치 위에", "작게 들고 다니는 크기"],
           ["💰 3만원대", "🚀 로켓배송"]),
    c_prod(3, K[SOLE], SOLE, "USB<br>온열깔창", ["홈스타 카본 충전형", "신발 크기에 맞게 잘라 쓰는", "발끝 시린 날"],
           ["💰 4만원대", "🚀 로켓배송"]),
    c_howto(f"{K[HAND]} · {K[SEAT]} · {K[SOLE]}"),
], {
    "title": "해돋이 따뜻템 BEST3",
    "caption": f"""{DISC}

해돋이 보러 가는 친구한테 보내주세요 🌅 새해 첫날 아침 영하 15도 — 해돋이 따뜻템 BEST3

❤️구매 방법❤️
프로필 링크 클릭 → 품번 검색

1. {N_HAND} 💛 품번 {K[HAND]}
손난로와 보조배터리를 한 번에. 로켓배송.

2. {N_SEAT} 💛 품번 {K[SEAT]}
차가운 벤치·바위 위에 깔고 앉는 USB 온열 방석. 로켓배송.

3. {N_SOLE} 💛 품번 {K[SOLE]}
신발 크기에 맞게 잘라 쓰는 온열깔창. 로켓배송.

✔ 1월 1일 아침 -15~-2도, 낮에도 -9~0도
✔ 첫 해 독도 7시 26분 · 정동진 7시 39분 · 서울 7시 47분

※ 톱스타뉴스(12/29) — 기상청 · 국제뉴스(12/24) — 한국천문연구원
※ {NOTE}

#광고 #쿠팡추천템 #해돋이 #방한용품 #특이템""",
    "products": [prod(1, HAND, N_HAND, "C"), prod(2, SEAT, N_SEAT, "C"), prod(3, SOLE, N_SOLE, "C")],
})

write(DATE, "C2", [
    c_cover("새해 목표 1위 '경제적 안정' 💰", "돈 모으는", "재미템", "BEST3", [JAR, BIND, BOOK]),
    c_prod(1, K[JAR], JAR, "디지털<br>카운팅 저금통", ["동전 넣으면 금액 표시", "모인 돈이 바로 보이는", "항아리 모양"],
           ["💰 1만원대", "📦 무료배송"]),
    c_prod(2, K[BIND], BIND, "목돈 만들기<br>바인더", ["아윤 2천만원 목돈 만들기", "현금 봉투 챌린지용", "한 권으로 채워 가기"],
           ["💰 1만원대", "🚀 로켓배송"]),
    c_prod(3, K[BOOK], BOOK, "2027<br>가계부", ["맘앤맘 부자되기 프로젝트", "캐시북 개별봉투 포함", "1월부터 새로 쓰기"],
           ["💰 1만원 미만", "📒 2027년판"]),
    c_howto(f"{K[JAR]} · {K[BIND]} · {K[BOOK]}"),
], {
    "title": "돈 모으는 재미템 BEST3",
    "caption": f"""{DISC}

올해는 꼭 모으자는 친구한테 보내주세요 💰 새해 목표 1위 '경제적 안정' — 돈 모으는 재미템 BEST3

❤️구매 방법❤️
프로필 링크 클릭 → 품번 검색

1. {N_JAR} 💛 품번 {K[JAR]}
동전을 넣으면 모인 금액이 화면에 보이는 저금통. 무료배송.

2. {N_BIND} 💛 품번 {K[BIND]}
현금 봉투 챌린지로 목돈 채워 가는 바인더. 로켓배송.

3. {N_BOOK} 💛 품번 {K[BOOK]}
캐시북 개별봉투가 들어 있는 2027년 가계부.

✔ 25~39세 미혼남녀 54%가 새해 목표로 '경제적 안정'(1년 전 48%)
✔ '저축과 소비의 균형' 32%(1년 전 28%)

※ 스타데일리뉴스(12/30) — 듀오·마크로밀엠브레인
※ {NOTE}

#광고 #쿠팡추천템 #새해목표 #저금통 #가계부""",
    "products": [prod(1, JAR, N_JAR, "C"), prod(2, BIND, N_BIND, "C"), prod(3, BOOK, N_BOOK, "C")],
}, reel={"style": "C", "scenes": [
    {"type": "hook", "tag": "BEST 3", "title": "올해는<br><em>모으는 재미</em>", "sub": "새해 목표 1위 '경제적 안정'",
     "pids": [JAR, BIND, BOOK]},
    {"type": "prod", "pid": JAR, "name": "디지털 카운팅 저금통", "point": "모인 금액이 화면에", "meta": "1만원대"},
    {"type": "prod", "pid": BIND, "name": "목돈 만들기 바인더", "point": "현금 봉투 챌린지", "meta": "1만원대 · 로켓배송"},
    {"type": "prod", "pid": BOOK, "name": "2027 가계부", "point": "캐시북 봉투 포함", "meta": "1만원 미만"},
    {"type": "cta", "title": "마음에 드는<br><em>번호</em> 저장!", "pids": [JAR, BIND, BOOK]},
]})
print("ok", K)
