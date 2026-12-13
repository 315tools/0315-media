"""2026-12-13(일, 특이한 상품의 날) 게시물 6개 → docs/posts/2026-12-13/{A,B,C,A2,B2,C2}
점심: 강원 산지 최대 30㎝ 눈·남부 제주 비 → 겨울 눈놀이 특이템 / 퇴근길: 올해 트리는 작게·벽에(미니 트리·벽트리 거래 급증) → 크리스마스 홈데코 특이템
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from templates import (A_CSS, AD, B_CSS, C_CSS, DISC, ROOT, a_slide, c_foot, c_prod, img, page, write)  # noqa: E402,F401

DATE = "2026-12-13"
DL = "2026.12.13 (일)"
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




DUCK, SLED, SNOW = "7659891535", "8391814348", "9781699950"
MINI, WALL, ORGEL = "9819670252", "9766952096", "9161045567"
N_DUCK = "HOONYS 눈오리집게 4종세트 (큰눈오리·소형오리·눈사람·하트)"
N_SLED = "1인용 썰매 빨강 + 파랑 세트"
N_SNOW = "툴바이트 눈사람 만들기 DIY 5개 세트"
N_MINI = "크리스마스 탁상용 미니트리 풀세트 (전구·오너먼트)"
N_WALL = "루시아이 행잉 크리스마스 벽트리 풀세트 USB 전구"
N_ORGEL = "루시아이 크리스마스 스노우볼 오르골 LED 워터볼"

# ═════════ A · 점심 12:00 — 강원 산지 최대 30㎝ 눈, 남부·제주 비 ═════════
SRC1 = "출처: 국제뉴스(12/13)·톱스타뉴스·아시아경제(12/12) — 기상청"
n = 5
a1 = [
    a_slide(1, n, """<div class="tag">생활 · 날씨</div>
<h1>강원 산지<br><span class="hl">최대 30㎝ 눈</span></h1>
<p class="lead">오늘부터 남부·제주 비<br>내일 출근길 빙판길 조심</p>""", SRC1, DL),
    a_slide(2, n, """<h2>오늘(일) <span class="hl">기온</span></h2>
<div class="fig"><div><small>서울 아침</small><strong>1도</strong></div><div><small>서울 낮</small><strong>8도</strong></div></div>
<div class="box">춘천 -1~7도 · 대전 1~9도<br>부산 7~13도 · 오전 내륙 <b class="hl">짙은 안개</b></div>""", SRC1, DL),
    a_slide(3, n, """<h2>눈·비 <span class="hl">얼마나</span></h2>
<div class="fig"><div><small>강원 산지 눈</small><strong>5~20㎝</strong></div><div><small>제주 비</small><strong>10~50㎜</strong></div></div>
<div class="box">강원 산지 많은 곳 <b class="hl">30㎝ 이상</b><br>오늘 밤부터 시간당 1~3㎝ 무거운 눈</div>""", SRC1, DL),
    a_slide(4, n, """<h2>이번 주 <span class="hl">체크</span></h2>
<ul class="chk"><li>월요일 출근길 <span class="hl">빙판길·살얼음</span></li><li>동해안 너울, <span class="hl">해안 접근 자제</span></li><li>16~17일 <span class="hl">전국 다시 비</span></li><li>18일부터 아침 <span class="hl">영하권</span></li></ul>""", SRC1, DL),
    a_slide(5, n, f"""<h2>겨울 <span class="hl">눈놀이</span> 특이템</h2>
<ol class="prod"><li><b>1</b><img src="{img(DUCK)}"><div>눈오리 집게 4종<span>HOONYS · 오리·눈사람·하트</span></div></li>
<li><b>2</b><img src="{img(SLED)}"><div>1인용 썰매 2개<span>빨강 + 파랑 세트</span></div></li>
<li><b>3</b><img src="{img(SNOW)}"><div>눈사람 만들기 DIY<span>툴바이트 · 5개 세트</span></div></li></ol>
<p class="lead" style="font-size:36px">🔗 프로필 링크 → 12/13 점심 ①~③</p>""", "", DL),
]
write(DATE, "A", a1, {
    "title": "강원 산지 최대 30㎝ 눈, 남부·제주 비",
    "slot": 1,
    "caption": f"""{DISC}

[생활뉴스] 강원 산지 최대 30㎝ 눈 ❄️ 오늘 오후부터 남부·제주 비

· 13일(일) 아침 서울 1도, 춘천 -1도, 대전 1도, 부산 7도 / 낮 서울 8도, 대전 9도, 부산 13도
· 오전 10시까지 강원 내륙·충북·경북 내륙 등 짙은 안개(가시거리 1㎞ 미만)
· 제주 오전부터 비, 오후 전남·광주, 밤 부산·경남·전북·강원으로 확대
· 14일까지 강원 산지 눈 5~20㎝(많은 곳 30㎝ 이상), 오늘 밤부터 시간당 1~3㎝
· 비: 강원 동해안·산지 20~60㎜, 제주 10~50㎜, 부산·경남·전남·광주 5~10㎜

✔ 14일(월) 출근길 빙판길·도로 살얼음 조심
✔ 동해안 너울, 해안 접근은 자제
✔ 16~17일 전국 다시 비, 18일부터 아침 영하권

🔗 겨울 눈놀이 특이템 ①~③은 프로필 링크에 있어요
🛒 더 많은 생활템은 @0315_pick

출처: 국제뉴스(2026.12.13), 톱스타뉴스·아시아경제(2026.12.12) — 기상청 예보

#광고 #생활뉴스 #날씨 #눈 #겨울비 #눈오리 #눈놀이""",
    "products": [prod(1, DUCK, N_DUCK, "A"), prod(2, SLED, N_SLED, "A"), prod(3, SNOW, N_SNOW, "A")],
})

# ═════════ A2 · 퇴근길 18:00 — 올해 트리는 작게·벽에 ═════════
SRC2 = "출처: 아이뉴스24·뉴스1(12/8)·핀포인트뉴스(12/3)"
n = 5
a2 = [
    a_slide(1, n, """<div class="tag">생활 · 소비</div>
<h1>올해 트리는<br><span class="hl">작게, 벽에</span></h1>
<p class="lead">미니 트리·벽트리 거래 급증<br>설치 쉬운 크리스마스</p>""", SRC2, DL),
    a_slide(2, n, """<h2>지그재그 <span class="hl">거래액</span></h2>
<div class="fig"><div><small>트리 풀세트</small><strong>963%↑</strong></div><div><small>벽트리</small><strong>321%↑</strong></div></div>
<div class="box">11/3~12/2, 지난해 같은 기간 대비<br>원터치 트리 <b class="hl">검색량 261%↑</b></div>""", SRC2, DL),
    a_slide(3, n, """<h2>29CM <span class="hl">미니 트리</span></h2>
<div class="fig"><div><small>미니·탁상형 트리</small><strong>147%↑</strong></div><div><small>홀리데이 상품</small><strong>40%+↑</strong></div></div>
<div class="box">11/15~30, 지난해 같은 기간 대비<br>오르골·스노우볼 등 소품 <b class="hl">40% 이상↑</b></div>""", SRC2, DL),
    a_slide(4, n, """<h2>요즘 <span class="hl">홈데코</span></h2>
<ul class="chk"><li>큰 트리 대신 <span class="hl">탁상형</span></li><li>바닥 대신 <span class="hl">벽에 걸기</span></li><li>장식 한 번에 <span class="hl">풀세트</span></li><li>은은한 <span class="hl">조명</span>(지그재그 129%↑)</li></ul>""", SRC2, DL),
    a_slide(5, n, f"""<h2>크리스마스 <span class="hl">홈데코</span></h2>
<ol class="prod"><li><b>1</b><img src="{img(MINI)}"><div>탁상용 미니트리<span>전구·오너먼트 풀세트</span></div></li>
<li><b>2</b><img src="{img(WALL)}"><div>행잉 벽트리<span>루시아이 · USB 전구</span></div></li>
<li><b>3</b><img src="{img(ORGEL)}"><div>스노우볼 오르골<span>루시아이 · LED 워터볼</span></div></li></ol>
<p class="lead" style="font-size:36px">🔗 프로필 링크 → 12/13 저녁 ①~③</p>""", "", DL),
]
write(DATE, "A2", a2, {
    "title": "올해 트리는 작게, 벽에",
    "slot": 2,
    "caption": f"""{DISC}

[생활뉴스] 올해 트리는 작게, 벽에 🎄 미니 트리·벽트리 거래 급증

· 지그재그(11/3~12/2, 전년 대비): 트리 풀세트 거래액 963%, 벽트리 321%, 미니 트리 111% 증가
· 원터치 트리 검색량 261%, 조명 129%, 크리스마스 리스 77%, 오르골 55% 증가
· 29CM(11/15~30, 전년 대비): 미니·탁상형 트리 거래액 147% 증가
· 크리스마스·홀리데이 테마 상품, 오르골·스노우볼 등 소품도 40% 이상 늘어

✔ 큰 트리 대신 탁상형, 바닥 대신 벽에
✔ 설치 귀찮다면 장식까지 들어 있는 풀세트

🔗 크리스마스 홈데코 ①~③은 프로필 링크에 있어요
🛒 더 많은 생활템은 @0315_pick

출처: 아이뉴스24·뉴스1(2026.12.8), 핀포인트뉴스(2026.12.3)

#광고 #생활뉴스 #크리스마스 #미니트리 #벽트리 #홈데코 #스노우볼""",
    "products": [prod(1, MINI, N_MINI, "A"), prod(2, WALL, N_WALL, "A"), prod(3, ORGEL, N_ORGEL, "A")],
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


write(DATE, "B", [poll("눈 오는 날 ❄️<br>제일 먼저 하는 건?", "강원 산지 최대 30㎝ 눈 · 기상청",
                       [("눈사람 만들기", "근본 of 근본"), ("사진 찍고 바로 실내로", "구경만 할게요"),
                        ("눈싸움 선빵", "친구 등 뒤 조심"), ("눈오리 군단 만들기", "줄 세우는 맛")], DUCK)], {
    "title": "눈 오는 날 제일 먼저 하는 것 투표",
    "slot": 1,
    "caption": f"""{DISC}

📊 눈 오는 날 ❄️ 제일 먼저 하는 건?
댓글에 번호로 투표해주세요!

1️⃣ 눈사람 만들기
2️⃣ 사진 찍고 바로 실내로
3️⃣ 눈싸움 선빵
4️⃣ 눈오리 군단 만들기

※ 14일까지 강원 산지 눈 5~20㎝, 많은 곳 30㎝ 이상 (기상청 예보, 국제뉴스 12/13)

🔗 4번 HOONYS 눈오리집게 4종세트 링크는 프로필에
👥 눈 오면 제일 신나는 친구 태그

#광고 #투표 #공감 #눈 #눈오리 #겨울""",
    "products": [prod(1, DUCK, N_DUCK, "B")],
})

write(DATE, "B2", [poll("올해 우리 집 🎄<br>크리스마스 트리는?", "미니 트리 거래액 147%↑ · 29CM",
                        [("거실에 큰 트리", "매년 꺼내는 정성"), ("트리? 없어요", "마음속에 있음"),
                         ("전구만 칭칭", "그래도 반짝"), ("책상 위 미니 트리", "작아도 갖출 건 다")], MINI)], {
    "title": "올해 크리스마스 트리 투표",
    "slot": 2,
    "caption": f"""{DISC}

📊 올해 우리 집 🎄 크리스마스 트리는?
댓글에 번호로 투표해주세요!

1️⃣ 거실에 큰 트리
2️⃣ 트리? 없어요
3️⃣ 전구만 칭칭
4️⃣ 책상 위 미니 트리

※ 29CM 미니·탁상형 트리 거래액 147% 증가 (11/15~30, 전년 대비, 핀포인트뉴스 12/3)

🔗 4번 탁상용 미니트리 풀세트 링크는 프로필에
👥 해마다 트리 고민하는 친구 태그

#광고 #투표 #공감 #크리스마스 #미니트리 #연말""",
    "products": [prod(1, MINI, N_MINI, "B")],
})

# ═════════ C · 상품소개 ═════════
NOTE = "12/13 쿠팡 검색 기준 · 가격은 바뀔 수 있어요"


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
    c_cover("강원 산지 최대 30㎝ 눈 ❄️", "겨울", "눈놀이 특이템", "BEST3", [DUCK, SLED, SNOW]),
    c_prod(1, "0310", DUCK, "눈오리<br>집게", ["HOONYS 4종세트", "큰눈오리·소형오리", "눈사람·하트 모양"],
           ["💰 9천원대", "🚀 로켓배송"]),
    c_prod(2, "0311", SLED, "1인용<br>썰매", ["빨강 + 파랑 2개 세트", "손잡이 달린 엉덩이 썰매", "눈 쌓인 언덕에서"],
           ["💰 6천원대", "🚀 로켓배송"]),
    c_prod(3, "0312", SNOW, "눈사람<br>만들기", ["툴바이트 DIY 5개 세트", "모자·목도리·단추까지", "비 오는 날 집에서"],
           ["💰 1만원대", "🚀 로켓배송"]),
    c_howto("0310~0312"),
], {
    "title": "겨울 눈놀이 특이템 BEST3",
    "slot": 1,
    "caption": f"""{DISC}

강원 산지 최대 30㎝ 눈 ❄️ 겨울 눈놀이 특이템 BEST3

❤️구매 방법❤️
프로필 링크 클릭 → 품번 검색

1. HOONYS 눈오리집게 4종세트 💛 품번 0310
큰눈오리·소형오리·눈사람·하트 모양 눈집게.

2. 1인용 썰매 빨강 + 파랑 세트 💛 품번 0311
손잡이 달린 엉덩이 썰매 2개.

3. 툴바이트 눈사람 만들기 DIY 5개 세트 💛 품번 0312
눈 대신 비 오는 날엔 집에서 만드는 눈사람.

✔ 14일까지 강원 산지 눈 5~20㎝(많은 곳 30㎝ 이상), 남부·제주는 비

※ 날씨: 기상청 예보(국제뉴스 12/13·톱스타뉴스 12/12)
※ {NOTE}

#광고 #쿠팡추천템 #특이한상품 #눈오리 #눈썰매 #눈사람 #겨울놀이""",
    "products": [prod(1, DUCK, N_DUCK, "C", "0310"), prod(2, SLED, N_SLED, "C", "0311"), prod(3, SNOW, N_SNOW, "C", "0312")],
})

write(DATE, "C2", [
    c_cover("올해 트리는 작게, 벽에 🎄", "크리스마스", "홈데코", "BEST3", [MINI, WALL, ORGEL]),
    c_prod(1, "0313", MINI, "탁상용<br>미니트리", ["전구·오너먼트 풀세트", "책상·테이블 위에", "꾸미기 한 번에"],
           ["💰 1만원대", "🚀 로켓배송"]),
    c_prod(2, "0314", WALL, "행잉<br>벽트리", ["루시아이 벽트리 풀세트", "USB 전구·리본·오너먼트", "바닥 자리 없이 벽에"],
           ["💰 3만원대", "🚀 로켓배송"]),
    c_prod(3, "0315", ORGEL, "스노우볼<br>오르골", ["루시아이 LED 워터볼", "크리스마스 스노우볼", "오르골 + 조명"],
           ["💰 2만원대", "🚀 로켓배송"]),
    c_howto("0313~0315"),
], {
    "title": "크리스마스 홈데코 특이템 BEST3",
    "slot": 2,
    "caption": f"""{DISC}

올해 트리는 작게, 벽에 🎄 크리스마스 홈데코 BEST3

❤️구매 방법❤️
프로필 링크 클릭 → 품번 검색

1. 크리스마스 탁상용 미니트리 풀세트 💛 품번 0313
전구·오너먼트까지 한 번에, 책상 위 미니 트리.

2. 루시아이 행잉 크리스마스 벽트리 풀세트 💛 품번 0314
USB 전구·리본·오너먼트, 바닥 자리 없이 벽에.

3. 루시아이 크리스마스 스노우볼 오르골 💛 품번 0315
LED 조명이 들어오는 워터볼 오르골.

✔ 미니·탁상형 트리 거래액 147%↑(29CM), 벽트리 321%↑(지그재그)

※ 출처: 핀포인트뉴스(12/3)·아이뉴스24(12/8)
※ {NOTE}

#광고 #쿠팡추천템 #특이한상품 #크리스마스 #미니트리 #벽트리 #스노우볼""",
    "products": [prod(1, MINI, N_MINI, "C", "0313"), prod(2, WALL, N_WALL, "C", "0314"), prod(3, ORGEL, N_ORGEL, "C", "0315")],
})
print("ok")
