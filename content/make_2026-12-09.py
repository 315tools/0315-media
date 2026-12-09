"""2026-12-09(수, 특이한 상품의 날) 게시물 6개 → docs/posts/2026-12-09/{A,B,C,A2,B2,C2}
점심: 수요일도 전국 겨울비·강원 산지 많은 눈 → 겨울비 특이템 / 퇴근길: 올겨울 귤·딸기·사과 값 내린다 → 과일 손질 특이템
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from templates import (A_CSS, AD, B_CSS, C_CSS, DISC, ROOT, a_slide, c_foot, c_prod, img, page, write)  # noqa: E402,F401

DATE = "2026-12-09"
DL = "2026.12.09 (수)"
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


UMB, POUCH, ICE = "8560821513", "8805282571", "9161317197"
HULL, PEEL, APPLE = "8904574514", "8680352842", "9579476217"
N_UMB = "하니모아 거꾸로 원터치 3단 자동 우산"
N_POUCH = "체크 극세사 우산 커버 파우치 (빗물 제거)"
N_ICE = "브레베네 미끄럼방지 아이젠 10핀 스파이크"
N_HULL = "고나비 다용도 과일 꼭지따개"
N_PEEL = "셀루앙드 스테인레스 오렌지 필러"
N_APPLE = "해보니 똑순이 과일 돌려까기 사과 깎는 기계"

# ═════════ A · 점심 12:00 — 수요일도 전국 겨울비, 강원 산지 많은 눈 ═════════
SRC1 = "출처: 월요신문·비건뉴스(12/9) — 기상청"
n = 5
a1 = [
    a_slide(1, n, """<div class="tag">생활 · 날씨</div>
<h1>수요일도<br><span class="hl">전국 겨울비</span></h1>
<p class="lead">강원 산지는 많은 눈<br>북부 산지 11일까지 30~50㎝</p>""", SRC1, DL),
    a_slide(2, n, """<h2>오늘 <span class="hl">서울 기온</span></h2>
<div class="fig"><div><small>아침 최저</small><strong>5도</strong></div><div><small>낮 최고</small><strong>7도</strong></div></div>
<div class="box">전국 낮 최고 <b class="hl">5~13도</b><br>부산 <b class="hl">10~12도</b> · 제주 낮 <b class="hl">15도</b></div>""", SRC1, DL),
    a_slide(3, n, """<h2>9~10일 <span class="hl">예상 비</span></h2>
<div class="fig"><div><small>강원 동해안·산지</small><strong>50~100㎜</strong></div><div><small>서울·인천·경기북부</small><strong>5~10㎜</strong></div></div>
<div class="box">강원 동해안·산지 많은 곳 <b class="hl">120㎜ 이상</b><br>경북 동해안 <b class="hl">30~80㎜</b> · 충청 <b class="hl">5~30㎜</b></div>""", SRC1, DL),
    a_slide(4, n, """<h2>오늘 <span class="hl">이것도 체크</span></h2>
<ul class="chk"><li>강원 북부 산지 눈 <span class="hl">30~50㎝</span>(~11일)</li><li>동해 바다 물결 <span class="hl">최고 5m</span>, 너울</li><li>서울·경기 북부 <span class="hl">오후 한때</span> 그쳐</li><li>젖은 길 <span class="hl">미끄럼·시야</span> 주의</li></ul>""", SRC1, DL),
    a_slide(5, n, f"""<h2>겨울비 <span class="hl">특이템</span></h2>
<ol class="prod"><li><b>1</b><img src="{img(UMB)}"><div>거꾸로 접히는 우산<span>하니모아 · 원터치 3단</span></div></li>
<li><b>2</b><img src="{img(POUCH)}"><div>젖은 우산 쏙 파우치<span>극세사 · 빗물 제거</span></div></li>
<li><b>3</b><img src="{img(ICE)}"><div>신발에 끼우는 아이젠<span>브레베네 · 10핀</span></div></li></ol>
<p class="lead" style="font-size:36px">🔗 프로필 링크 → 12/9 점심 ①~③</p>""", "", DL),
]
write(DATE, "A", a1, {
    "title": "수요일도 전국 겨울비, 강원 산지 많은 눈",
    "slot": 1,
    "caption": f"""{DISC}

[생활뉴스] 수요일도 전국 겨울비 ☔ 강원 산지는 많은 눈

· 9일(수) 전국 대체로 흐리고 비, 낮 최고 5~13도
· 서울 아침 5도·낮 7도, 부산 10~12도, 제주 낮 15도
· 9~10일 예상 비: 강원 동해안·산지 50~100㎜(많은 곳 120㎜ 이상)
· 경북 동해안·북동 산지 30~80㎜, 서울·인천·경기 북부 5~10㎜
· 11일까지 강원 북부 산지 눈 30~50㎝, 중·남부 산지 10~30㎝
· 동해 바다 물결 최고 5m, 해안가 너울 주의
· 서울·경기 북부는 오후 한때 비 그쳐

✔ 젖은 길은 미끄럽고 시야도 짧아요 — 운전·보행 조심
✔ 산간 도로는 출발 전 통제 여부 확인

🔗 겨울비 특이템 ①~③은 프로필 링크에 있어요
🛒 더 많은 특이템은 @0315_pick

출처: 월요신문·비건뉴스(2026.12.09) — 기상청 예보

#광고 #생활뉴스 #날씨 #겨울비 #거꾸로우산 #아이젠 #특이템""",
    "products": [prod(1, UMB, N_UMB, "A"), prod(2, POUCH, N_POUCH, "A"), prod(3, ICE, N_ICE, "A")],
})

# ═════════ A2 · 퇴근길 18:00 — 올겨울 귤·딸기·사과 값 내린다 ═════════
SRC2 = "출처: 연합뉴스·SBS Biz(12/9) — 농촌경제연구원·aT"
n = 5
a2 = [
    a_slide(1, n, """<div class="tag">생활 · 물가</div>
<h1>올겨울 귤·딸기<br><span class="hl">값 내린다</span></h1>
<p class="lead">사과까지 작년보다 저렴<br>생산·출하량 늘어</p>""", SRC2, DL),
    a_slide(2, n, """<h2>지금 <span class="hl">소비자 가격</span></h2>
<div class="fig"><div><small>노지감귤 10개</small><strong>3577원</strong></div><div><small>딸기(설향) 500g</small><strong>1만2308원</strong></div></div>
<div class="box">1년 전보다 감귤 <b class="hl">17.4%↓</b><br>딸기 <b class="hl">14.4%↓</b> · aT 12월 7일 기준</div>""", SRC2, DL),
    a_slide(3, n, """<h2>12월 <span class="hl">도매가 전망</span></h2>
<div class="fig"><div><small>감귤 5㎏</small><strong>1만4천원</strong></div><div><small>딸기 2㎏</small><strong>3만8천원</strong></div></div>
<div class="box">작년 같은 달 감귤 <b class="hl">1만6500원</b> · 딸기 <b class="hl">4만100원</b><br>사과(후지) 10㎏ <b class="hl">5만5천원</b> ← 8만3300원</div>""", SRC2, DL),
    a_slide(4, n, """<h2>값이 <span class="hl">내린 이유</span></h2>
<ul class="chk"><li>감귤 생산 <span class="hl">43만2천톤</span>, 5.1%↑</li><li>사과 생산 <span class="hl">50만2천톤</span>, 12.1%↑</li><li>딸기 출하 <span class="hl">7.7%↑</span>, 모종 피해 적어</li><li>잦은 비·일조량 부족 → <span class="hl">내년 봄</span> 오를 수도</li></ul>""", SRC2, DL),
    a_slide(5, n, f"""<h2>과일 손질 <span class="hl">특이템</span></h2>
<ol class="prod"><li><b>1</b><img src="{img(HULL)}"><div>딸기 꼭지 집게<span>고나비 · 다용도</span></div></li>
<li><b>2</b><img src="{img(PEEL)}"><div>귤·오렌지 껍질 필러<span>셀루앙드 · 스테인리스</span></div></li>
<li><b>3</b><img src="{img(APPLE)}"><div>돌려 깎는 사과 기계<span>해보니 · 커터 포함</span></div></li></ol>
<p class="lead" style="font-size:36px">🔗 프로필 링크 → 12/9 저녁 ①~③</p>""", "", DL),
]
write(DATE, "A2", a2, {
    "title": "올겨울 귤·딸기·사과 값 작년보다 내린다",
    "slot": 2,
    "caption": f"""{DISC}

[생활뉴스] 올겨울 귤·딸기·사과 값 내린다 🍊🍓🍎

· 노지감귤 10개 3577원 — 1년 전보다 17.4% 저렴(aT, 12월 7일)
· 딸기(설향) 500g 1만2308원 — 1년 전보다 14.4% 저렴
· 12월 도매가 전망: 감귤 5㎏ 1만4천원 안팎(작년 1만6500원)
· 딸기 2㎏ 3만8천원 안팎(작년 4만100원)
· 사과(후지) 10㎏ 5만5천원(전년 8만3300원)
· 감귤 생산 43만2천톤(5.1%↑), 사과 50만2천톤(12.1%↑), 딸기 출하 7.7%↑
· 딸기 모종 고사율 평년 30% 안팎 → 올해 5% 내외

✔ 다만 잦은 비·일조량 부족이 변수 — 내년 봄엔 다시 오를 수도
✔ 쌀 때 제철 과일 챙겨 드세요

🔗 과일 손질 특이템 ①~③은 프로필 링크에 있어요
🛒 더 많은 특이템은 @0315_pick

출처: 연합뉴스·SBS Biz(2026.12.09) — 한국농촌경제연구원 관측, aT

#광고 #생활뉴스 #과일값 #귤 #딸기 #사과 #특이템""",
    "products": [prod(1, HULL, N_HULL, "A"), prod(2, PEEL, N_PEEL, "A"), prod(3, APPLE, N_APPLE, "A")],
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


write(DATE, "B", [poll("수요일도 겨울비 ☔<br>젖은 우산, 어떻게 들고 타?", "9일 전국 흐리고 비, 강원 산지 많은 눈 · 기상청",
                       [("그냥 들고 탄다", "바지는 내가 막는다"), ("탈탈 털고 접기", "주변 사람 미안"),
                        ("비닐 우산커버", "입구에 있으면 다행"), ("극세사 우산 파우치에 쏙", "빗물까지 흡수")], POUCH)], {
    "title": "젖은 우산 들고 타기 투표",
    "slot": 1,
    "caption": f"""{DISC}

📊 수요일도 겨울비 ☔ 젖은 우산, 어떻게 들고 타?
댓글에 번호로 투표해주세요!

1️⃣ 그냥 들고 탄다
2️⃣ 탈탈 털고 접기
3️⃣ 비닐 우산커버
4️⃣ 극세사 우산 파우치에 쏙

※ 9일 전국 대체로 흐리고 비, 강원 산지 많은 눈 (기상청 예보, 월요신문 12/9)

🔗 4번 극세사 우산 커버 파우치 링크는 프로필에
👥 우산 맨날 놓고 오는 친구 태그

#광고 #투표 #공감 #겨울비 #우산 #출근길""",
    "products": [prod(1, POUCH, N_POUCH, "B")],
})

write(DATE, "B2", [poll("귤값 17% 내렸다 🍊<br>나의 귤 까는 법은?", "노지감귤 10개 3577원, 1년 전보다 17.4%↓ · aT",
                        [("배꼽부터 손으로", "정석 중의 정석"), ("꼭지부터 손으로", "이게 더 잘 까짐"),
                         ("반 갈라서 한입에", "귀찮은 건 싫어"), ("필러로 쓱 한 번에", "손톱 노래질 걱정 끝")], PEEL)], {
    "title": "귤 까는 법 투표",
    "slot": 2,
    "caption": f"""{DISC}

📊 귤값 17% 내렸다 🍊 나의 귤 까는 법은?
댓글에 번호로 투표해주세요!

1️⃣ 배꼽부터 손으로
2️⃣ 꼭지부터 손으로
3️⃣ 반 갈라서 한입에
4️⃣ 필러로 쓱 한 번에

※ 노지감귤 10개 평균 3577원, 1년 전보다 17.4% 저렴 (aT 12/7 기준, 연합뉴스 12/9)

🔗 4번 셀루앙드 오렌지 필러 링크는 프로필에
👥 귤 한 박스 순삭하는 친구 태그

#광고 #투표 #공감 #귤 #귤까기 #겨울간식""",
    "products": [prod(1, PEEL, N_PEEL, "B")],
})

# ═════════ C · 상품소개 ═════════
NOTE = "12/9 쿠팡 검색 기준 · 가격은 바뀔 수 있어요"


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
    c_cover("수요일도 전국 겨울비 ☔", "비·눈 오는 날", "특이템", "BEST3", [UMB, POUCH, ICE]),
    c_prod(1, "0286", UMB, "거꾸로<br>3단 우산", ["하니모아 원터치 자동 우산", "젖은 면이 안으로 접혀", "UV 차단 양산 겸용"],
           ["💰 1만원대", "📦 로켓배송"]),
    c_prod(2, "0287", POUCH, "극세사<br>우산 파우치", ["체크 우산 커버 파우치", "극세사가 빗물 흡수", "젖은 우산 담아 보관"],
           ["💰 1만원 이하", "📦 로켓배송"]),
    c_prod(3, "0288", ICE, "신발<br>아이젠", ["브레베네 미끄럼방지", "10핀 스파이크", "신발에 끼우기만"],
           ["💰 1만원 이하", "📦 로켓배송"]),
    c_howto("0286~0288"),
], {
    "title": "비·눈 오는 날 특이템 BEST3",
    "slot": 1,
    "caption": f"""{DISC}

수요일도 전국 겨울비 ☔ 비·눈 오는 날 특이템 BEST3

❤️구매 방법❤️
프로필 링크 클릭 → 품번 검색

1. 하니모아 거꾸로 원터치 3단 자동 우산 💛 품번 0286
젖은 면이 안쪽으로 접히는 거꾸로 우산, 양산 겸용.

2. 체크 극세사 우산 커버 파우치 💛 품번 0287
젖은 우산을 쏙, 극세사가 빗물을 흡수해요.

3. 브레베네 미끄럼방지 아이젠 10핀 💛 품번 0288
신발에 끼우는 스파이크, 눈길·빙판길 대비.

✔ 9일 전국 비, 11일까지 강원 북부 산지 눈 30~50㎝

※ 날씨: 기상청 예보(월요신문·비건뉴스 12/9)
※ {NOTE}

#광고 #쿠팡추천템 #특이한상품 #거꾸로우산 #우산파우치 #아이젠 #겨울비""",
    "products": [prod(1, UMB, N_UMB, "C", "0286"), prod(2, POUCH, N_POUCH, "C", "0287"), prod(3, ICE, N_ICE, "C", "0288")],
})

write(DATE, "C2", [
    c_cover("귤·딸기·사과 값 내린다 🍊", "제철 과일", "손질템", "BEST3", [HULL, PEEL, APPLE]),
    c_prod(1, "0289", HULL, "딸기<br>꼭지따개", ["고나비 다용도 꼭지따개", "집게처럼 쏙 집어서", "딸기·토마토 꼭지"],
           ["💰 1만원 이하", "📦 로켓배송"]),
    c_prod(2, "0290", PEEL, "오렌지<br>껍질 필러", ["셀루앙드 스테인리스 필러", "껍질 사이로 넣어 쓱", "귤·오렌지·자몽"],
           ["💰 1만원 이하", "📦 로켓배송"]),
    c_prod(3, "0291", APPLE, "사과 돌려<br>깎는 기계", ["해보니 똑순이 돌려까기", "손잡이 돌리면 껍질 쏙", "사과 커터 포함"],
           ["💰 1만원 이하", "📦 로켓배송"]),
    c_howto("0289~0291"),
], {
    "title": "제철 과일 손질템 BEST3",
    "slot": 2,
    "caption": f"""{DISC}

귤·딸기·사과 값 내린다 🍊 제철 과일 손질템 BEST3

❤️구매 방법❤️
프로필 링크 클릭 → 품번 검색

1. 고나비 다용도 과일 꼭지따개 💛 품번 0289
집게처럼 집어서 딸기·토마토 꼭지를 쏙.

2. 셀루앙드 스테인레스 오렌지 필러 💛 품번 0290
껍질 사이로 넣어 쓱, 귤·오렌지 껍질 벗기기.

3. 해보니 똑순이 과일 돌려까기 사과 깎는 기계 💛 품번 0291
손잡이를 돌리면 껍질이 깎여요, 커터 포함.

✔ 노지감귤 1년 전보다 17.4%, 딸기 14.4% 저렴(aT 12/7)

※ 과일값: 연합뉴스·SBS Biz(12/9) — 한국농촌경제연구원, aT
※ {NOTE}

#광고 #쿠팡추천템 #특이한상품 #과일손질 #딸기꼭지 #귤까기 #사과깎기""",
    "products": [prod(1, HULL, N_HULL, "C", "0289"), prod(2, PEEL, N_PEEL, "C", "0290"), prod(3, APPLE, N_APPLE, "C", "0291")],
})
print("ok")
