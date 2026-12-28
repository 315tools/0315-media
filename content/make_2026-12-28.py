"""2026-12-28(월, 생활용품의 날) 게시물 6개 → docs/posts/2026-12-28/{A,B,C,A2,B2,C2}
점심: 출근길 눈(서울 구로 4.6㎝)·빙판, 내일 아침 다시 영하 12도 → 눈 쌓인 아침 생활템
퇴근길(릴스): 다시 한파, 겨울 실내 빨래 쉰내 없이 말리는 법 → 빨래 뽀송템
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from templates import (A_CSS, AD, B_CSS, C_CSS, DISC, ROOT, a_slide, c_foot, c_prod, code_for, img, page, write)  # noqa: E402,F401

DATE = "2026-12-28"
DL = "2026.12.28 (월)"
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




BRUSH, SHOVEL, COVER = "9793998608", "8092599140", "9735967220"
RACK, DET, OXY = "9490567861", "9711973763", "8042877855"
N_BRUSH = "비바어스 차량 눈 치우는 도구 성에제거 눈쓸개"
N_SHOVEL = "크린메이트 다용도 P삽 스틱"
N_COVER = "디오디프 두꺼운 차량용 앞유리 덮개 성에방지커버"
N_RACK = "접이식 4단 대형 이동식 빨래건조대"
N_DET = "액츠 퍼펙트 실내건조 액상세제"
N_OXY = "가성비가브랜드다 과탄산소다 용기형 1kg"
K = {p: code_for(p) for p in (BRUSH, SHOVEL, COVER, RACK, DET, OXY)}

# ═════════ A · 점심 12:00 — 출근길 눈, 내일 다시 한파 ═════════
SRC1 = "출처: 이비엔(12/28) · 세계일보(12/28) — 기상청"
n = 5
a1 = [
    a_slide(1, n, """<div class="tag">생활 · 날씨</div>
<h1>출근길 눈<br>서울 구로<br><span class="hl">4.6㎝</span></h1>
<p class="lead">낮엔 풀려도<br>내일 아침 다시 영하 12도</p>""", SRC1, DL),
    a_slide(2, n, """<h2>오늘(28일) 아침 <span class="hl">서울</span></h2>
<div class="fig"><div><small>오전 7시 기온</small><strong>-0.3도</strong></div><div><small>체감온도</small><strong>-3.1도</strong></div></div>
<div class="box">오전 6시까지 쌓인 눈<br>인천 옹진 <b class="hl">7.8㎝</b> · 가평 5.7㎝<br>서울 구로 4.6㎝ · 도봉 4.2㎝</div>""", "출처: 이비엔(12/28) — 기상청", DL),
    a_slide(3, n, """<h2>눈은 <span class="hl">오전까지</span></h2>
<ul class="chk"><li>서울·인천·경기<br>더 쌓이는 눈 <span class="hl">1~3㎝</span></li><li>경기북동부·강원내륙·전북내륙<br><span class="hl">1~5㎝</span></li><li>낮 최고 1~8도<br>서울은 <span class="hl">2도</span></li></ul>""", SRC1, DL),
    a_slide(4, n, """<h2>내일은 <span class="hl">다시 한파</span></h2>
<div class="fig"><div><small>29일 아침</small><strong>-12~0도</strong></div><div><small>30일 아침</small><strong>-10~-1도</strong></div></div>
<div class="box">녹은 눈이 <b class="hl">살얼음</b>으로<br>교량·고가도로·터널 입출구<br>속도 줄이고 거리 넉넉히</div>""", "출처: 세계일보(12/28) · 이비엔(12/28) — 기상청", DL),
    a_slide(5, n, f"""<h2>눈 쌓인 아침 <span class="hl">생활템</span></h2>
<ol class="prod"><li><b>1</b><img src="{img(BRUSH)}"><div>차량 눈 제거 브러시<span>품번 {K[BRUSH]} · 성에제거</span></div></li>
<li><b>2</b><img src="{img(COVER)}"><div>앞유리 성에방지 덮개<span>품번 {K[COVER]} · 밤에 덮기</span></div></li>
<li><b>3</b><img src="{img(SHOVEL)}"><div>다용도 P삽<span>품번 {K[SHOVEL]} · 집 앞 눈</span></div></li></ol>
<p class="lead" style="font-size:36px">🔗 프로필 링크 → 품번 검색</p>""", "", DL),
]
write(DATE, "A", a1, {
    "title": "출근길 눈 서울 구로 4.6㎝, 내일 아침 다시 영하 12도",
    "caption": f"""{DISC}

차 끌고 출근하는 친구한테 보내주세요 🚗❄️ [생활뉴스] 출근길 눈, 내일 아침 다시 영하 12도

· 28일(월) 오전 7시 서울 -0.3도, 체감 -3.1도
· 오전 6시까지 적설: 인천 옹진 덕적북리 7.8㎝, 가평 북면 5.7㎝, 서울 구로 4.6㎝, 도봉 4.2㎝
· 더 쌓이는 눈: 서울·인천·경기 1~3㎝, 경기북동부·강원내륙·산지·전북내륙 1~5㎝
· 낮 최고 1~8도(서울 2도), 29일 아침 -12~0도·30일 -10~-1도 다시 한파
· 교량·고가도로·터널 입출구 살얼음 — 속도 줄이고 안전거리 넉넉히 (기상청)

✔ 오늘 밤 차 앞유리 덮어두면 내일 아침이 편해요

🔗 눈 쌓인 아침 생활템: 품번 {K[BRUSH]} · {K[COVER]} · {K[SHOVEL]} → 프로필 링크에서 번호 검색

출처: 이비엔(2026.12.28) · 세계일보(2026.12.28) — 기상청

#광고 #생활뉴스 #출근길 #오늘날씨 #빙판길""",
    "products": [prod(1, BRUSH, N_BRUSH, "A"), prod(2, COVER, N_COVER, "A"), prod(3, SHOVEL, N_SHOVEL, "A")],
})

# ═════════ A2 · 퇴근길 18:00 — 겨울 실내 빨래 (릴스) ═════════
SRC2 = "출처: 국제뉴스(12/11) · 세계일보(12/28)"
n = 5
a2 = [
    a_slide(1, n, """<div class="tag">생활 · 살림</div>
<h1>겨울 빨래<br><span class="hl">쉰내</span> 안 나게<br>말리는 법</h1>
<p class="lead">내일부터 다시 한파<br>빨래는 집 안에서 말려요</p>""", SRC2, DL),
    a_slide(2, n, """<h2>집 안 빨래의 <span class="hl">함정</span></h2>
<div class="fig"><div><small>빨래 널면 습도</small><strong>약 10%↑</strong></div><div><small>습도 60%↑ 집 곰팡이</small><strong>2.7배</strong></div></div>
<div class="box">겨울 실내 습도는 <b class="hl">40~60%</b><br>널기 전 습도 확인<br>1~2시간마다 다시 보기</div>""", "출처: 국제뉴스(12/11) — 보건복지부·국립환경과학원", DL),
    a_slide(3, n, """<h2>이렇게 <span class="hl">널어요</span></h2>
<ul class="chk"><li>옷 사이 <span class="hl">5㎝ 이상</span><br>건조대 한 칸씩 건너뛰기</li><li>두꺼운 옷은 <span class="hl">바깥</span><br>얇은 속옷·양말은 안쪽</li><li>후드·바지는 <span class="hl">뒤집어서</span></li></ul>""", "출처: 국제뉴스(12/11)", DL),
    a_slide(4, n, """<h2>냄새 나면 <span class="hl">이렇게</span></h2>
<ul class="chk"><li>섬유유연제로 덮지 말고<br><span class="hl">다시 세탁</span></li><li>따뜻한 물 + 과탄산소다<br><span class="hl">30분</span> 불린 뒤 재세탁</li><li>전기히터·전기장판 위엔<br><span class="hl">널지 않기</span></li></ul>""", "출처: 국제뉴스(12/11)", DL),
    a_slide(5, n, f"""<h2>겨울 빨래 <span class="hl">뽀송템</span></h2>
<ol class="prod"><li><b>1</b><img src="{img(RACK)}"><div>접이식 4단 건조대<span>품번 {K[RACK]} · 대형</span></div></li>
<li><b>2</b><img src="{img(DET)}"><div>실내건조 액상세제<span>품번 {K[DET]} · 액츠</span></div></li>
<li><b>3</b><img src="{img(OXY)}"><div>과탄산소다 1kg<span>품번 {K[OXY]} · 용기형</span></div></li></ol>
<p class="lead" style="font-size:36px">🔗 프로필 링크 → 품번 검색</p>""", "", DL),
]
write(DATE, "A2", a2, {
    "title": "다시 한파, 겨울 실내 빨래 쉰내 없이 말리는 법",
    "caption": f"""{DISC}

빨래 쉰내로 고민하는 자취 친구한테 보내주세요 🧺 [생활정보] 겨울 실내 빨래, 쉰내 없이 말리는 법

· 29일 아침 -12~0도, 30일 -10~-1도 다시 한파 (세계일보 12/28)
· 실내에 빨래를 널면 습도가 약 10% 올라감
· 겨울 실내 습도는 40~60%, 60% 넘는 집은 공기 중 곰팡이 농도 2.7배
· 옷 사이 5㎝ 이상, 건조대 한 칸씩 건너뛰기 / 두꺼운 옷은 바깥, 후드·바지는 뒤집어서
· 냄새 나면 따뜻한 물+과탄산소다에 30분 불린 뒤 다시 세탁
· 전기히터·전기장판 위에 빨래 널지 않기, 말린 뒤 하루 3번 10분 이상 환기

🔗 겨울 빨래 뽀송템: 품번 {K[RACK]} · {K[DET]} · {K[OXY]} → 프로필 링크에서 번호 검색

출처: 국제뉴스(2026.12.11) · 세계일보(2026.12.28)

#광고 #생활정보 #빨래 #살림팁 #자취""",
    "products": [prod(1, RACK, N_RACK, "A"), prod(2, DET, N_DET, "A"), prod(3, OXY, N_OXY, "A")],
}, reel={"style": "A", "scenes": [
    {"type": "hook", "tag": "생활정보", "title": "방에 널은<br>빨래에서<br><em>쉰내</em> 나죠?", "sub": "내일부터 다시 영하 12도"},
    {"type": "fact", "label": "방에 빨래 널면 습도 약", "value": "10%↑", "note": "겨울 적정 습도는 40~60%",
     "src": "국제뉴스 12/11"},
    {"type": "fact", "label": "습도 60%↑ 집 곰팡이", "value": "2.7배", "note": "널기 전 습도부터 확인",
     "src": "국제뉴스 12/11"},
    {"type": "fact", "label": "옷과 옷 사이", "value": "5㎝", "note": "건조대 한 칸씩 건너뛰기",
     "src": "국제뉴스 12/11"},
    {"type": "cta", "title": "오늘 빨래는<br><em>뽀송하게</em>", "pids": [RACK, DET, OXY]},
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


write(DATE, "B", [poll("눈 쌓인 월요일 ❄️<br>나의 출근길은?", "서울 구로 4.6㎝ · 이비엔 12/28",
                       [("오늘은 대중교통", "차는 쉬는 날"), ("30분 일찍 집 나섬", "알람 두 개 맞춤"),
                        ("펭귄 걸음 출근", "미끄러질까 조심조심"), ("차 눈 치우다 지각", f"눈 제거 브러시 · 품번 {K[BRUSH]}")], BRUSH)], {
    "title": "눈 쌓인 월요일, 나의 출근길은? 투표",
    "caption": f"""{DISC}

오늘 지각할 뻔한 친구 태그 😂 눈 쌓인 월요일, 나의 출근길은?
댓글에 번호로 투표해주세요!

1️⃣ 오늘은 대중교통
2️⃣ 30분 일찍 집 나섬
3️⃣ 펭귄 걸음 출근
4️⃣ 차 눈 치우다 지각

※ 28일 오전 6시까지 서울 구로 4.6㎝·도봉 4.2㎝ 눈, 내일 아침 다시 영하 12도 (이비엔·세계일보 12/28, 기상청)

🔗 4번 차량 눈 제거 브러시 품번 {K[BRUSH]} → 프로필 링크에서 번호 검색

#광고 #투표 #공감 #출근길 #월요일""",
    "products": [prod(1, BRUSH, N_BRUSH, "B")],
})

write(DATE, "B2", [poll("다시 한파 🧺<br>우리 집 빨래는 어디?", "내일 아침 영하 12도 · 세계일보 12/28",
                        [("건조기에 맡김", "버튼 하나로 끝"), ("베란다에 그냥", "얼어서 뻣뻣"),
                         ("방에 널고 가습 효과", "일석이조라고 믿음"), ("거실 건조대 한가득", f"4단 건조대 · 품번 {K[RACK]}")], RACK)], {
    "title": "다시 한파, 우리 집 빨래는 어디에? 투표",
    "caption": f"""{DISC}

빨래 널 자리 없는 자취 친구 태그 🧺 다시 한파, 우리 집 빨래는 어디?
댓글에 번호로 투표해주세요!

1️⃣ 건조기에 맡김
2️⃣ 베란다에 그냥
3️⃣ 방에 널고 가습 효과
4️⃣ 거실 건조대 한가득

※ 29일 아침 -12~0도 다시 한파 (세계일보 12/28) · 빨래는 옷 사이 5㎝ 이상 띄워 널기 (국제뉴스 12/11)

🔗 4번 접이식 4단 빨래건조대 품번 {K[RACK]} → 프로필 링크에서 번호 검색

#광고 #투표 #공감 #빨래 #자취""",
    "products": [prod(1, RACK, N_RACK, "B")],
}, reel={"style": "B", "scenes": [
    {"type": "hook", "tag": "오늘의 투표", "title": "겨울 빨래<br>어디 널어<br><em>몇 번?</em>", "sub": "내일부터 다시 영하 12도"},
    {"type": "poll", "title": "우리 집 빨래는 어디?", "options": ["건조기에 맡김", "베란다에 그냥", "방에 널고 가습", "거실 건조대"], "pid": RACK},
    {"type": "cta", "title": "4번 고른 분<br><em>한 칸씩 띄워</em>", "pids": [RACK]},
]})

# ═════════ C · 상품소개 ═════════
NOTE = "12/28 쿠팡 검색 기준 · 가격은 바뀔 수 있어요"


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
    c_cover("출근길 눈, 내일 또 영하 12도 ❄️", "눈 쌓인 아침", "생활템", "BEST3", [BRUSH, COVER, SHOVEL]),
    c_prod(1, K[BRUSH], BRUSH, "차량 눈<br>제거 브러시", ["비바어스 눈쓸개", "차 위 눈 쓸고 성에 긁기", "스크래치세이프"],
           ["💰 1만원대", "🚀 로켓배송"]),
    c_prod(2, K[COVER], COVER, "앞유리<br>성에방지 덮개", ["디오디프 두꺼운 덮개", "전날 밤 앞유리에 덮기", "아침 성에 긁는 시간 줄이기"],
           ["💰 1만원대", "🚀 로켓배송"]),
    c_prod(3, K[SHOVEL], SHOVEL, "다용도<br>P삽 스틱", ["크린메이트 P삽", "집 앞·주차장 눈 치우기", "평소엔 마당·베란다 청소"],
           ["💰 1만원 미만", "🚀 로켓배송"]),
    c_howto(f"{K[BRUSH]} · {K[COVER]} · {K[SHOVEL]}"),
], {
    "title": "눈 쌓인 아침 생활템 BEST3",
    "caption": f"""{DISC}

차 위에 눈 쌓인 친구한테 보내주세요 🚗 출근길 눈, 내일 또 영하 12도 — 눈 쌓인 아침 생활템 BEST3

❤️구매 방법❤️
프로필 링크 클릭 → 품번 검색

1. {N_BRUSH} 💛 품번 {K[BRUSH]}
차 위 눈 쓸고 성에 긁는 눈쓸개. 로켓배송.

2. {N_COVER} 💛 품번 {K[COVER]}
전날 밤 앞유리에 덮어두는 성에방지 덮개. 로켓배송.

3. {N_SHOVEL} 💛 품번 {K[SHOVEL]}
집 앞·주차장 눈 치우는 다용도 P삽. 로켓배송.

✔ 28일 오전 6시까지 서울 구로 4.6㎝·도봉 4.2㎝ 눈
✔ 29일 아침 -12~0도 다시 한파, 살얼음 주의

※ 이비엔(12/28) · 세계일보(12/28) — 기상청
※ {NOTE}

#광고 #쿠팡추천템 #생활템 #눈오는날 #겨울템""",
    "products": [prod(1, BRUSH, N_BRUSH, "C"), prod(2, COVER, N_COVER, "C"), prod(3, SHOVEL, N_SHOVEL, "C")],
})

write(DATE, "C2", [
    c_cover("다시 한파, 빨래는 집 안에서 🧺", "겨울 빨래", "뽀송템", "BEST3", [RACK, DET, OXY]),
    c_prod(1, K[RACK], RACK, "접이식 4단<br>빨래건조대", ["대형 이동식 건조대", "옷 사이 5㎝ 띄워 널기", "안 쓸 땐 접어서 보관"],
           ["💰 2만원대", "🚀 로켓배송"]),
    c_prod(2, K[DET], DET, "실내건조<br>액상세제", ["액츠 퍼펙트 실내건조", "집 안에서 말리는 빨래용", "프레시 플로럴향"],
           ["💰 1만원대", "🚀 로켓배송"]),
    c_prod(3, K[OXY], OXY, "과탄산소다<br>1kg", ["용기형 산소계 표백제", "냄새 밴 빨래 불림용", "따뜻한 물에 30분"],
           ["💰 1만원 미만", "🚀 로켓배송"]),
    c_howto(f"{K[RACK]} · {K[DET]} · {K[OXY]}"),
], {
    "title": "겨울 빨래 뽀송템 BEST3",
    "caption": f"""{DISC}

빨래 쉰내 고민하는 친구한테 보내주세요 🧺 다시 한파, 겨울 빨래 뽀송템 BEST3

❤️구매 방법❤️
프로필 링크 클릭 → 품번 검색

1. {N_RACK} 💛 품번 {K[RACK]}
옷 사이 넉넉히 띄워 너는 대형 접이식 건조대. 로켓배송.

2. {N_DET} 💛 품번 {K[DET]}
집 안에서 말리는 빨래용 액상세제. 로켓배송.

3. {N_OXY} 💛 품번 {K[OXY]}
냄새 밴 빨래 불림용 산소계 표백제. 로켓배송.

✔ 실내에 빨래 널면 습도 약 10%↑ — 겨울 적정 습도 40~60%
✔ 냄새 나면 따뜻한 물+과탄산소다 30분 불린 뒤 재세탁

※ 국제뉴스(12/11) · 세계일보(12/28)
※ {NOTE}

#광고 #쿠팡추천템 #살림템 #빨래 #자취템""",
    "products": [prod(1, RACK, N_RACK, "C"), prod(2, DET, N_DET, "C"), prod(3, OXY, N_OXY, "C")],
}, reel={"style": "C", "scenes": [
    {"type": "hook", "tag": "BEST 3", "title": "빨래 쉰내<br><em>이걸로</em> 끝", "sub": "다시 한파 · 겨울 실내 빨래",
     "pids": [RACK, DET, OXY]},
    {"type": "prod", "pid": RACK, "name": "접이식 4단 건조대", "point": "옷 사이 넉넉히 띄워 널기", "meta": "2만원대"},
    {"type": "prod", "pid": DET, "name": "실내건조 액상세제", "point": "집 안에서 말리는 빨래용", "meta": "1만원대"},
    {"type": "prod", "pid": OXY, "name": "과탄산소다 1kg", "point": "냄새 밴 빨래 30분 불림", "meta": "1만원 미만"},
    {"type": "cta", "title": "마음에 드는<br><em>번호</em> 저장!", "pids": [RACK, DET, OXY]},
]})
print("ok", K)
