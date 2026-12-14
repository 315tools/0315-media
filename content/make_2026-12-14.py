"""2026-12-14(월, 생활용품의 날) 게시물 6개 → docs/posts/2026-12-14/{A,B,C,A2,B2,C2}
점심: 강원 산지 최대 40㎝ 눈·전국 강풍·빙판길 → 눈길 출근 대비 생활템 / 퇴근길: 난방 켠 방 습도 30~40%대, 적정 40~50% → 건조한 방 보습 생활템
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from templates import (A_CSS, AD, B_CSS, C_CSS, DISC, ROOT, a_slide, c_foot, c_prod, img, page, write)  # noqa: E402,F401

DATE = "2026-12-14"
DL = "2026.12.14 (월)"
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






BRUSH, SALT, GLOVE = "9778084353", "9205061303", "9774193313"
MASK, LOTION, LIP = "9088671641", "7164345502", "1946659295"
N_BRUSH = "GEF 3in1 제설 스노우 브러시 (3단 분리형·스크래퍼·눈삽)"
N_SALT = "티스 눈길 제설 염화칼슘 74% 10kg"
N_GLOVE = "아쿠아 캐치그립 윈터 방수 기모 장갑 2개"
N_MASK = "숨숲 베이직 기내용·수면용 가습 마스크"
N_LOTION = "세타필 모이스춰라이징 로션 1.25L"
N_LIP = "바세린 립테라피 스틱"

# ═════════ A · 점심 12:00 — 강원 산지 최대 40㎝ 눈, 전국 강풍·빙판길 ═════════
SRC1 = "출처: 아시아경제·서울경제·경향신문(12/14) — 기상청"
n = 5
a1 = [
    a_slide(1, n, """<div class="tag">생활 · 날씨</div>
<h1>강원 산지<br><span class="hl">최대 40㎝ 눈</span></h1>
<p class="lead">전국 강한 바람 · 외투 두툼하게<br>밤사이 빙판길 조심</p>""", SRC1, DL),
    a_slide(2, n, """<h2>오늘(월) <span class="hl">기온</span></h2>
<div class="fig"><div><small>서울 아침</small><strong>4도</strong></div><div><small>서울 낮</small><strong>7도</strong></div></div>
<div class="box">춘천 3~6도 · 대전 4~10도<br>강릉 3~4도 · 부산 8~11도</div>""", SRC1, DL),
    a_slide(3, n, """<h2>눈·비·바람 <span class="hl">얼마나</span></h2>
<div class="fig"><div><small>강원 산지 눈</small><strong>10~30㎝</strong></div><div><small>순간풍속</small><strong>초속 15m</strong></div></div>
<div class="box">강원 산지 많은 곳 <b class="hl">40㎝ 이상</b><br>산지 바람 초속 20m 안팎</div>""", SRC1, DL),
    a_slide(4, n, """<h2>오늘 <span class="hl">체크</span></h2>
<ul class="chk"><li>낮에 녹은 눈, <span class="hl">밤사이 다시 얼어요</span></li><li>눈길 운전은 <span class="hl">감속 운행</span></li><li>강원 동해안·산지 비 <span class="hl">30~80㎜</span></li><li>강풍에 외투 <span class="hl">두툼하게</span></li></ul>""", SRC1, DL),
    a_slide(5, n, f"""<h2>눈길 <span class="hl">출근 대비</span> 생활템</h2>
<ol class="prod"><li><b>1</b><img src="{img(BRUSH)}"><div>3in1 제설 브러시<span>GEF · 브러시·스크래퍼·눈삽</span></div></li>
<li><b>2</b><img src="{img(SALT)}"><div>제설 염화칼슘 10kg<span>티스 · 순도 74%</span></div></li>
<li><b>3</b><img src="{img(GLOVE)}"><div>방수 기모 장갑 2개<span>아쿠아 캐치그립 윈터</span></div></li></ol>
<p class="lead" style="font-size:36px">🔗 프로필 링크 → 12/14 점심 ①~③</p>""", "", DL),
]
write(DATE, "A", a1, {
    "title": "강원 산지 최대 40㎝ 눈, 전국 강풍·빙판길",
    "slot": 1,
    "caption": f"""{DISC}

[생활뉴스] 강원 산지 최대 40㎝ 눈 ❄️ 전국 강풍, 밤사이 빙판길 조심

· 14일(월) 아침 서울 4도, 춘천 3도, 대전 4도, 부산 8도 / 낮 서울 7도, 춘천 6도, 대전 10도, 부산 11도
· 15일까지 강원 산지 눈 10~30㎝(많은 곳 40㎝ 이상), 강원 북부 동해안 3~10㎝
· 비: 강원 동해안·산지 30~80㎜, 제주 10~60㎜
· 전국 대부분 순간풍속 초속 15m 안팎, 산지 초속 20m 안팎

✔ 낮에 녹은 눈이 밤사이 다시 얼어 빙판길 될 수 있어요
✔ 눈길 운전은 감속 운행
✔ 바람이 차가워요, 외투는 두툼하게

🔗 눈길 출근 대비 생활템 ①~③은 프로필 링크에 있어요
🛒 더 많은 생활템은 @0315_pick

출처: 아시아경제·서울경제·경향신문(2026.12.14) — 기상청 예보

#광고 #생활뉴스 #날씨 #눈 #강풍 #빙판길 #제설""",
    "products": [prod(1, BRUSH, N_BRUSH, "A"), prod(2, SALT, N_SALT, "A"), prod(3, GLOVE, N_GLOVE, "A")],
})

# ═════════ A2 · 퇴근길 18:00 — 난방 켠 방 습도 30~40%대 ═════════
SRC2 = "출처: 세계일보(12/1·12/7) — 질병관리청·국민건강보험공단 안내"
n = 5
a2 = [
    a_slide(1, n, """<div class="tag">생활 · 건강</div>
<h1>난방 켠 방<br>습도 <span class="hl">30~40%대</span></h1>
<p class="lead">아침에 목이 칼칼하다면<br>습도부터 확인하세요</p>""", SRC2, DL),
    a_slide(2, n, """<h2>겨울 실내 <span class="hl">적정 기준</span></h2>
<div class="fig"><div><small>적정 온도</small><strong>18~20℃</strong></div><div><small>적정 습도</small><strong>40~50%</strong></div></div>
<div class="box">질병관리청 국가건강정보포털 권고<br>난방 오래 켜면 <b class="hl">30~40% 안팎</b>까지 낮아져요</div>""", SRC2, DL),
    a_slide(3, n, """<h2>너무 높아도 <span class="hl">문제</span></h2>
<div class="fig"><div><small>곰팡이 예방</small><strong>50% 이하</strong></div><div><small>젖은 자재 말리기</small><strong>24~48시간</strong></div></div>
<div class="box">50% 넘으면 <b class="hl">결로·곰팡이</b> 주의<br>서울대 국민건강지식센터 · 미국 CDC</div>""", SRC2, DL),
    a_slide(4, n, """<h2>오늘 밤 <span class="hl">체크</span></h2>
<ul class="chk"><li>난방 온도 <span class="hl">1~2℃만 낮추기</span></li><li>하루 3번, <span class="hl">10~30분 환기</span></li><li>젖은 수건은 <span class="hl">50% 안 넘게</span></li><li>습도계는 <span class="hl">1~1.5m 높이</span>에</li></ul>""", SRC2, DL),
    a_slide(5, n, f"""<h2>건조한 방 <span class="hl">보습</span> 생활템</h2>
<ol class="prod"><li><b>1</b><img src="{img(MASK)}"><div>수면용 가습 마스크<span>숨숲 · 기내용·수면용</span></div></li>
<li><b>2</b><img src="{img(LOTION)}"><div>대용량 바디로션<span>세타필 · 1.25L</span></div></li>
<li><b>3</b><img src="{img(LIP)}"><div>립테라피 스틱<span>바세린 · 립밤</span></div></li></ol>
<p class="lead" style="font-size:36px">🔗 프로필 링크 → 12/14 저녁 ①~③</p>""", "", DL),
]
write(DATE, "A2", a2, {
    "title": "난방 켠 방 습도 30~40%대, 적정은 40~50%",
    "slot": 2,
    "caption": f"""{DISC}

[생활뉴스] 난방 켠 방, 습도 30~40%대까지 뚝 💧 겨울 적정 습도는 40~50%

· 난방을 오래 켜고 문을 닫아두면 실내 습도가 30~40% 안팎까지 낮아지기 쉬워요
· 질병관리청 국가건강정보포털: 겨울철 실내 적정 온도 18~20℃, 습도 40~50%
· 반대로 50%를 넘으면 결로·곰팡이 주의(서울대 국민건강지식센터), 미국 CDC도 실내 습도 50% 이하 권고

✔ 난방 온도는 1~2℃만 낮춰도 덜 건조해요
✔ 국민건강보험공단 안내: 출퇴근 시간 피해 하루 3번, 10~30분 맞바람 환기
✔ 젖은 수건은 습도 50% 넘지 않게, 습도계는 1~1.5m 높이에

🔗 건조한 방 보습 생활템 ①~③은 프로필 링크에 있어요
🛒 더 많은 생활템은 @0315_pick

출처: 세계일보(2026.12.1, 2026.12.7)

#광고 #생활뉴스 #실내습도 #겨울건조 #난방 #환기 #보습""",
    "products": [prod(1, MASK, N_MASK, "A"), prod(2, LOTION, N_LOTION, "A"), prod(3, LIP, N_LIP, "A")],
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


write(DATE, "B", [poll("아침에 차 위에 ❄️<br>눈이 쌓였다면?", "강원 산지 최대 40㎝ 눈 · 기상청",
                       [("와이퍼로 대충 출발", "앞만 보이면 됨"), ("소매로 쓱쓱", "패딩 희생"),
                        ("오늘은 대중교통", "차는 쉬는 날"), ("제설 브러시로 싹", "지붕까지 깔끔")], BRUSH)], {
    "title": "차에 눈 쌓였을 때 투표",
    "slot": 1,
    "caption": f"""{DISC}

📊 아침에 차 위에 ❄️ 눈이 쌓였다면?
댓글에 번호로 투표해주세요!

1️⃣ 와이퍼로 대충 출발
2️⃣ 소매로 쓱쓱
3️⃣ 오늘은 대중교통
4️⃣ 제설 브러시로 싹

※ 15일까지 강원 산지 눈 10~30㎝, 많은 곳 40㎝ 이상 (기상청 예보, 아시아경제 12/14)

🔗 4번 GEF 3in1 제설 스노우 브러시 링크는 프로필에
👥 겨울마다 차 눈 치우는 친구 태그

#광고 #투표 #공감 #눈 #출근길 #겨울""",
    "products": [prod(1, BRUSH, N_BRUSH, "B")],
})

write(DATE, "B2", [poll("난방 켜고 잔 다음 날<br>목이 칼칼하면? 💧", "겨울 적정 습도 40~50% · 질병관리청",
                        [("물 한 잔 원샷", "일단 수분 보충"), ("젖은 수건 걸어두기", "자취생 가습기"),
                         ("난방 온도 내리기", "춥지만 참는다"), ("가습 마스크 쓰고 자기", "목은 내가 지킨다")], MASK)], {
    "title": "난방 후 목 칼칼할 때 투표",
    "slot": 2,
    "caption": f"""{DISC}

📊 난방 켜고 잔 다음 날 💧 목이 칼칼하면?
댓글에 번호로 투표해주세요!

1️⃣ 물 한 잔 원샷
2️⃣ 젖은 수건 걸어두기
3️⃣ 난방 온도 내리기
4️⃣ 가습 마스크 쓰고 자기

※ 겨울철 실내 적정 온도 18~20℃, 습도 40~50% (질병관리청 국가건강정보포털, 세계일보 12/1)

🔗 4번 숨숲 수면용 가습 마스크 링크는 프로필에
👥 아침마다 목 잠기는 친구 태그

#광고 #투표 #공감 #겨울건조 #난방 #습도""",
    "products": [prod(1, MASK, N_MASK, "B")],
})

# ═════════ C · 상품소개 ═════════
NOTE = "12/14 쿠팡 검색 기준 · 가격은 바뀔 수 있어요"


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
    c_cover("강원 산지 최대 40㎝ 눈 ❄️", "눈길", "출근 대비템", "BEST3", [BRUSH, SALT, GLOVE]),
    c_prod(1, "0316", BRUSH, "3in1<br>제설 브러시", ["GEF 3단 분리형", "브러시·스크래퍼·눈삽", "차 지붕 눈까지"],
           ["💰 1만원대", "🚀 로켓배송"]),
    c_prod(2, "0317", SALT, "제설<br>염화칼슘", ["티스 순도 74%", "10kg 대용량", "현관 앞·계단 눈길에"],
           ["💰 5천원대", "🚀 로켓배송"]),
    c_prod(3, "0318", GLOVE, "방수<br>기모 장갑", ["아쿠아 캐치그립 윈터", "라텍스 코팅 + 기모", "2개 묶음"],
           ["💰 1만원대", "🚀 로켓배송"]),
    c_howto("0316~0318"),
], {
    "title": "눈길 출근 대비 생활템 BEST3",
    "slot": 1,
    "caption": f"""{DISC}

강원 산지 최대 40㎝ 눈 ❄️ 눈길 출근 대비 생활템 BEST3

❤️구매 방법❤️
프로필 링크 클릭 → 품번 검색

1. GEF 3in1 제설 스노우 브러시 💛 품번 0316
브러시·스크래퍼·눈삽 3단 분리형, 차 지붕 눈까지.

2. 티스 눈길 제설 염화칼슘 74% 10kg 💛 품번 0317
현관 앞·계단 눈길에 뿌리는 제설제.

3. 아쿠아 캐치그립 윈터 방수 기모 장갑 💛 품번 0318
라텍스 코팅 방수 + 기모 안감, 2개 묶음.

✔ 15일까지 강원 산지 눈 10~30㎝(많은 곳 40㎝ 이상), 밤사이 빙판길 주의

※ 날씨: 기상청 예보(아시아경제·서울경제 12/14)
※ {NOTE}

#광고 #쿠팡추천템 #생활용품 #제설 #스노우브러시 #염화칼슘 #방한장갑""",
    "products": [prod(1, BRUSH, N_BRUSH, "C", "0316"), prod(2, SALT, N_SALT, "C", "0317"), prod(3, GLOVE, N_GLOVE, "C", "0318")],
})

write(DATE, "C2", [
    c_cover("난방 켠 방 습도 30~40%대 💧", "건조한 방", "보습 생활템", "BEST3", [MASK, LOTION, LIP]),
    c_prod(1, "0319", MASK, "수면용<br>가습 마스크", ["숨숲 베이직", "클라우드블랙", "잘 때·기내에서"],
           ["💰 1만원대", "🚀 로켓배송"]),
    c_prod(2, "0320", LOTION, "대용량<br>바디로션", ["세타필 모이스춰라이징", "1.25L 대용량", "온 가족 같이"],
           ["💰 2만원대", "🚀 로켓배송"]),
    c_prod(3, "0321", LIP, "립테라피<br>스틱", ["바세린 립밤", "주머니에 쏙", "건조한 입술에"],
           ["💰 4천원대", "🚀 로켓배송"]),
    c_howto("0319~0321"),
], {
    "title": "건조한 방 보습 생활템 BEST3",
    "slot": 2,
    "caption": f"""{DISC}

난방 켠 방 습도 30~40%대 💧 건조한 방 보습 생활템 BEST3

❤️구매 방법❤️
프로필 링크 클릭 → 품번 검색

1. 숨숲 베이직 수면용 가습 마스크 💛 품번 0319
잘 때·기내에서 쓰는 가습 마스크.

2. 세타필 모이스춰라이징 로션 1.25L 💛 품번 0320
온 가족이 같이 쓰는 1.25L 대용량.

3. 바세린 립테라피 스틱 💛 품번 0321
주머니에 쏙 들어가는 스틱 립밤.

✔ 겨울철 실내 적정 습도 40~50%, 50% 넘으면 결로·곰팡이 주의

※ 출처: 세계일보(12/1·12/7) — 질병관리청 국가건강정보포털
※ {NOTE}

#광고 #쿠팡추천템 #생활용품 #겨울건조 #가습마스크 #바디로션 #립밤""",
    "products": [prod(1, MASK, N_MASK, "C", "0319"), prod(2, LOTION, N_LOTION, "C", "0320"), prod(3, LIP, N_LIP, "C", "0321")],
})
print("ok")
