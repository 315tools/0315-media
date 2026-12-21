"""2026-12-21(월, 생활용품의 날) 게시물 6개 → docs/posts/2026-12-21/{A,B,C,A2,B2,C2}
점심: 월요일 출근길 아침 영하 8도·빙판길 주의 → 빙판길 출근 생활템 / 퇴근길: 영하권 아침 창문 결로·곰팡이 관리 → 결로·습기 생활템
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from templates import (A_CSS, AD, B_CSS, C_CSS, DISC, ROOT, a_slide, c_foot, c_prod, img, page, write)  # noqa: E402,F401

DATE = "2026-12-21"
DL = "2026.12.21 (월)"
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


ICE, GLOVE, PACK = "8378546299", "9167951131", "6107428361"
TAPE, HAMA, HYGRO = "8599839412", "2788452", "9824214426"
N_ICE = "로라쉐 논슬립 3초착용 밴드 아이젠 7구 도시형"
N_GLOVE = "비크네 코지 남녀공용 니트 스마트폰 터치 장갑"
N_PACK = "충성 부착형 붙이는 핫팩 50g 80개 (국내생산)"
N_TAPE = "코멧 결로방지 물흡수 테이프 5cm x 5m"
N_HAMA = "물먹는하마 습기제거제 옷장용"
N_HYGRO = "휴비딕 디지털 온습도계 실내 미니"

# ═════════ A · 점심 12:00 — 월요일 출근길 영하 8도, 빙판길 ═════════
SRC1 = "출처: 월요신문(12/21) — 기상청"
SRC1B = "출처: 월요신문(12/21)·펜앤마이크(12/20) — 기상청"
SRC1C = "출처: 월요신문(12/21)·비건뉴스(12/20) — 기상청"
n = 5
a1 = [
    a_slide(1, n, """<div class="tag">생활 · 날씨</div>
<h1>월요일 아침 영하 8도<br><span class="hl">빙판길 주의</span></h1>
<p class="lead">밤사이 내린 눈·비가 얼어붙은 길<br>미끄럼 막는 출근길 생활템</p>""", SRC1, DL),
    a_slide(2, n, """<h2>오늘 <span class="hl">아침 기온</span></h2>
<div class="fig"><div><small>21일(월) 아침 전국</small><strong>-8~2도</strong></div><div><small>서울 · 인천 아침</small><strong>-4 · -5도</strong></div></div>
<div class="box">낮 최고 <b class="hl">2~9도</b> (서울 3도)<br>수원·춘천·대전 아침 영하 5도<br>하루 종일 쌀쌀한 월요일</div>""", SRC1, DL),
    a_slide(3, n, """<h2>밤사이 <span class="hl">눈·비</span></h2>
<div class="fig"><div><small>경북 중부내륙 적설</small><strong>2~7㎝</strong></div><div><small>강원 중·남부 산지</small><strong>1~5㎝</strong></div></div>
<div class="box">부산·울산·경남·경북 동해안 <b class="hl">5~20㎜</b><br>(20~21일 합계)<br>오후 인천·경기 서해안 빗방울·눈날림</div>""", SRC1B, DL),
    a_slide(4, n, """<h2>빙판길 출근 <span class="hl">체크</span></h2>
<ul class="chk"><li>눈·비 온 곳은 <span class="hl">도로 살얼음</span></li><li>다리 위·그늘진 길은<br><span class="hl">특히 미끄러워요</span></li><li>주머니에 <span class="hl">손 넣고 걷지 않기</span></li><li>붙이는 핫팩은 <span class="hl">옷 위에</span><br>(피부에 직접 X)</li></ul>""", SRC1C, DL),
    a_slide(5, n, f"""<h2>빙판길 출근 <span class="hl">생활템</span></h2>
<ol class="prod"><li><b>1</b><img src="{img(ICE)}"><div>밴드형 도시 아이젠<span>3초 착용 · 7구 논슬립</span></div></li>
<li><b>2</b><img src="{img(GLOVE)}"><div>스마트폰 터치 장갑<span>니트 · 남녀공용</span></div></li>
<li><b>3</b><img src="{img(PACK)}"><div>붙이는 핫팩 80개<span>부착형 50g · 국내생산</span></div></li></ol>
<p class="lead" style="font-size:36px">🔗 프로필 링크 → 12/21 점심 ①~③</p>""", "", DL),
]
write(DATE, "A", a1, {
    "title": "월요일 아침 영하 8도, 빙판길 주의",
    "slot": 1,
    "caption": f"""{DISC}

[생활뉴스] 월요일 아침 영하 8도 🧊 출근길 빙판길 주의

· 21일(월) 아침 최저 전국 -8~2도(서울 -4도, 인천 -5도, 수원·춘천·대전 -5도), 낮 최고 2~9도(서울 3도)
· 20~21일 적설: 경북 중부내륙 2~7㎝, 강원 중·남부 산지 1~5㎝ / 강수: 부산·울산·경남·경북 동해안 5~20㎜
· 오후엔 인천·경기 서해안에 빗방울이나 눈날림

✔ 눈·비 온 곳은 도로 살얼음, 다리 위·그늘진 길 조심
✔ 주머니에 손 넣고 걷지 않기
✔ 붙이는 핫팩은 피부 말고 옷 위에

🔗 빙판길 출근 생활템 ①~③은 프로필 링크에 있어요
🛒 더 많은 생활템은 @0315_pick

출처: 월요신문(2026.12.21) — 기상청 / 펜앤마이크·비건뉴스(2026.12.20) — 기상청

#광고 #생활뉴스 #오늘날씨 #빙판길 #출근길 #아이젠 #겨울생활템""",
    "products": [prod(1, ICE, N_ICE, "A"), prod(2, GLOVE, N_GLOVE, "A"), prod(3, PACK, N_PACK, "A")],
})

# ═════════ A2 · 퇴근길 18:00 — 창문 결로·곰팡이 ═════════
SRC2 = "출처: 아던트뉴스(12/4)·세계일보(12/7)"
SRC2B = "출처: 아던트뉴스(12/4) — 한국소비자원"
n = 5
a2 = [
    a_slide(1, n, """<div class="tag">생활 · 집</div>
<h1>아침마다 창문에 물방울<br><span class="hl">결로, 닦기만 하면 끝?</span></h1>
<p class="lead">따뜻한 실내 공기가 찬 유리에 닿으면 결로<br>물기 남으면 곰팡이로 이어져요</p>""", SRC2, DL),
    a_slide(2, n, """<h2>겨울 <span class="hl">실내 습도</span></h2>
<div class="fig"><div><small>겨울 쾌적 습도</small><strong>40~60%</strong></div><div><small>美 CDC 권고</small><strong>50% 이하</strong></div></div>
<div class="box">곰팡이는 <b class="hl">수분 많은 곳</b>에서 잘 자라요<br>온습도계로 확인하고<br>계속 높으면 제습</div>""", SRC2, DL),
    a_slide(3, n, """<h2>추워도 <span class="hl">환기</span></h2>
<div class="fig"><div><small>하루</small><strong>2번 이상</strong></div><div><small>한 번에</small><strong>10분 안팎</strong></div></div>
<div class="box">창문 하나 조금보다<br><b class="hl">여러 개 잠깐 활짝</b>이 효율적<br>요리·샤워 뒤엔 후드·환풍기</div>""", SRC2B, DL),
    a_slide(4, n, """<h2>결로 <span class="hl">관리 순서</span></h2>
<ul class="chk"><li>물방울은 <span class="hl">마른 수건</span>으로</li><li>물 고이는 <span class="hl">창틀·실리콘</span>까지 닦기</li><li>가구는 벽에서 <span class="hl">조금 띄우고</span><br>커튼은 창에 붙지 않게</li><li>젖은 물건은 <span class="hl">24~48시간 안에</span> 말리기</li></ul>""", SRC2, DL),
    a_slide(5, n, f"""<h2>결로·습기 <span class="hl">생활템</span></h2>
<ol class="prod"><li><b>1</b><img src="{img(TAPE)}"><div>결로방지 물흡수 테이프<span>코멧 · 5cm x 5m</span></div></li>
<li><b>2</b><img src="{img(HAMA)}"><div>물먹는하마 옷장용<span>습기제거제</span></div></li>
<li><b>3</b><img src="{img(HYGRO)}"><div>휴비딕 디지털 온습도계<span>실내 미니 · 습도 확인</span></div></li></ol>
<p class="lead" style="font-size:36px">🔗 프로필 링크 → 12/21 저녁 ①~③</p>""", "", DL),
]
write(DATE, "A2", a2, {
    "title": "아침마다 창문에 물방울, 결로 관리법",
    "slot": 2,
    "caption": f"""{DISC}

[생활뉴스] 아침마다 창문에 물방울 💧 결로, 닦기만 하면 끝?

· 따뜻한 실내 공기가 찬 창문·벽에 닿으면 결로, 물기가 남으면 곰팡이로 이어짐
· 겨울 쾌적 실내 습도 40~60% (아던트뉴스) / 미국 CDC는 실내 습도 50% 이하 권고 (세계일보)
· 한국소비자원: 하루 2번 이상, 한 번에 10분 안팎 창문 열어 환기

✔ 물방울은 마른 수건으로, 창틀·실리콘에 고인 물까지
✔ 가구는 벽에서 조금 띄우고, 커튼은 창에 붙지 않게
✔ 젖은 물건은 24~48시간 안에 말리기

🔗 결로·습기 생활템 ①~③은 프로필 링크에 있어요
🛒 더 많은 생활템은 @0315_pick

출처: 아던트뉴스(2026.12.4) — 한국소비자원 / 세계일보(2026.12.7) — 미국 CDC

#광고 #생활뉴스 #결로 #곰팡이 #겨울환기 #결로테이프 #온습도계""",
    "products": [prod(1, TAPE, N_TAPE, "A"), prod(2, HAMA, N_HAMA, "A"), prod(3, HYGRO, N_HYGRO, "A")],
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


write(DATE, "B", [poll("영하 8도 빙판길 출근 🧊<br>나의 생존법은?", "21일 아침 전국 -8~2도 · 월요신문(기상청)",
                       [("펭귄 걸음", "보폭 줄이고 종종종"), ("버스 한 정거장 더", "걷는 길 최소화"),
                        ("마음만은 재택", "월요일이라 더 춥다"), ("신발에 아이젠", "밴드형 3초 착용")], ICE)], {
    "title": "영하 8도 빙판길 출근, 나의 생존법 투표",
    "slot": 1,
    "caption": f"""{DISC}

📊 영하 8도 빙판길 출근 🧊 나의 생존법은?
댓글에 번호로 투표해주세요!

1️⃣ 펭귄 걸음
2️⃣ 버스 한 정거장 더
3️⃣ 마음만은 재택
4️⃣ 신발에 아이젠

※ 21일(월) 아침 최저 전국 -8~2도, 눈·비 온 곳 도로 살얼음 주의 (월요신문 12/21, 기상청)

🔗 4번 로라쉐 밴드 아이젠 링크는 프로필에
👥 빙판길에서 맨날 미끄러지는 친구 태그

#광고 #투표 #공감 #오늘날씨 #빙판길 #아이젠""",
    "products": [prod(1, ICE, N_ICE, "B")],
})

write(DATE, "B2", [poll("아침 창문에 물방울 💧<br>우리 집은?", "겨울 쾌적 습도 40~60% · 아던트뉴스",
                        [("손가락으로 낙서", "김 서린 창 = 스케치북"), ("못 본 척 출근", "저녁엔 마르겠지"),
                         ("매일 수건으로 닦기", "아침 루틴 추가"), ("결로 테이프 붙임", "물기는 테이프가 흡수")], TAPE)], {
    "title": "아침 창문에 물방울, 우리 집은 투표",
    "slot": 2,
    "caption": f"""{DISC}

📊 아침 창문에 물방울 💧 우리 집은?
댓글에 번호로 투표해주세요!

1️⃣ 손가락으로 낙서
2️⃣ 못 본 척 출근
3️⃣ 매일 수건으로 닦기
4️⃣ 결로 테이프 붙임

※ 겨울 쾌적 실내 습도 40~60%, 하루 2번 이상 10분 안팎 환기 (아던트뉴스 12/4, 한국소비자원)

🔗 4번 코멧 결로방지 물흡수 테이프 링크는 프로필에
👥 창문에 낙서하는 친구 태그

#광고 #투표 #공감 #결로 #겨울환기 #결로테이프""",
    "products": [prod(1, TAPE, N_TAPE, "B")],
})

# ═════════ C · 상품소개 ═════════
NOTE = "12/21 쿠팡 검색 기준 · 가격은 바뀔 수 있어요"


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
    c_cover("출근길 영하 8도 🧊", "빙판길 출근", "생활템", "BEST3", [ICE, GLOVE, PACK]),
    c_prod(1, "0358", ICE, "밴드형<br>도시 아이젠", ["신발에 끼우는 밴드형", "3초 착용 · 7구 논슬립", "빙판길 출퇴근용"],
           ["💰 1만원대", "🚀 로켓배송"]),
    c_prod(2, "0359", GLOVE, "스마트폰<br>터치 장갑", ["장갑 낀 채 폰 터치", "니트 소재 · 남녀공용", "주머니 대신 장갑"],
           ["💰 8천원대", "🚀 로켓배송"]),
    c_prod(3, "0360", PACK, "붙이는 핫팩<br>80개", ["옷 위에 붙이는 부착형", "50g · 국내생산", "겨울 내내 넉넉한 80개"],
           ["💰 2만원대", "🚚 무료배송"]),
    c_howto("0358~0360"),
], {
    "title": "빙판길 출근 생활템 BEST3",
    "slot": 1,
    "caption": f"""{DISC}

출근길 영하 8도 🧊 빙판길 출근 생활템 BEST3

❤️구매 방법❤️
프로필 링크 클릭 → 품번 검색

1. 로라쉐 논슬립 3초착용 밴드 아이젠 7구 도시형 💛 품번 0358
신발에 끼우는 밴드형 도시 아이젠. 로켓배송.

2. 비크네 코지 남녀공용 니트 스마트폰 터치 장갑 💛 품번 0359
장갑 낀 채로 폰 터치. 로켓배송.

3. 충성 부착형 붙이는 핫팩 50g 80개 💛 품번 0360
옷 위에 붙이는 국내생산 핫팩. 무료배송.

✔ 붙이는 핫팩은 피부에 직접 붙이지 말고 옷 위에

※ 날씨: 월요신문(12/21) — 기상청
※ {NOTE}

#광고 #쿠팡추천템 #생활용품 #아이젠 #터치장갑 #핫팩 #겨울생활템""",
    "products": [prod(1, ICE, N_ICE, "C", "0358"), prod(2, GLOVE, N_GLOVE, "C", "0359"), prod(3, PACK, N_PACK, "C", "0360")],
})

write(DATE, "C2", [
    c_cover("아침마다 창문에 물방울 💧", "결로·습기", "생활템", "BEST3", [TAPE, HAMA, HYGRO]),
    c_prod(1, "0361", TAPE, "결로방지<br>물흡수 테이프", ["창문 아래에 붙이는 테이프", "흘러내린 물기를 흡수", "5cm x 5m"],
           ["💰 5천원대", "🚀 로켓배송"]),
    c_prod(2, "0362", HAMA, "물먹는하마<br>옷장용", ["옷장에 두는 습기제거제", "겨울 옷장 눅눅함 관리", "익숙한 그 하마"],
           ["💰 1만원대", "🚀 로켓배송"]),
    c_prod(3, "0363", HYGRO, "휴비딕<br>디지털 온습도계", ["실내 온도·습도 한눈에", "40~60% 맞추기 확인용", "작은 미니 사이즈"],
           ["💰 5천원대", "🚀 로켓배송"]),
    c_howto("0361~0363"),
], {
    "title": "결로·습기 생활템 BEST3",
    "slot": 2,
    "caption": f"""{DISC}

아침마다 창문에 물방울 💧 결로·습기 생활템 BEST3

❤️구매 방법❤️
프로필 링크 클릭 → 품번 검색

1. 코멧 결로방지 물흡수 테이프 5cm x 5m 💛 품번 0361
창문 아래 붙여 물기를 흡수. 로켓배송.

2. 물먹는하마 습기제거제 옷장용 💛 품번 0362
옷장에 두는 습기제거제. 로켓배송.

3. 휴비딕 디지털 온습도계 실내 미니 💛 품번 0363
실내 온도·습도 확인용 미니 온습도계. 로켓배송.

✔ 겨울 쾌적 실내 습도 40~60%, 하루 2번 이상 10분 안팎 환기

※ 결로: 아던트뉴스(12/4) — 한국소비자원
※ {NOTE}

#광고 #쿠팡추천템 #생활용품 #결로 #결로테이프 #제습제 #온습도계""",
    "products": [prod(1, TAPE, N_TAPE, "C", "0361"), prod(2, HAMA, N_HAMA, "C", "0362"), prod(3, HYGRO, N_HYGRO, "C", "0363")],
})
print("ok")
