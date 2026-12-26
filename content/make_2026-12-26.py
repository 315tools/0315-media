"""2026-12-26(토, 소형가전의 날) 게시물 6개 → docs/posts/2026-12-26/{A,B,C,A2,B2,C2}
점심: 올겨울 최강 한파, 서울 아침 영하 13도·낮에도 영하 7도 → 집콕하며 따뜻한 한 그릇·한 잔 주방 소형가전
퇴근길(릴스): 난방 켠 방 실내 습도 20%대까지, 적정 40~60% → 방마다 고르는 가습기
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from templates import (A_CSS, AD, B_CSS, C_CSS, DISC, ROOT, a_slide, c_foot, c_prod, code_for, img, page, write)  # noqa: E402,F401

DATE = "2026-12-26"
DL = "2026.12.26 (토)"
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


MC, SOY, MILK = "6285419828", "8209129102", "6647620977"
IRIS, FORN, MOR = "6781092371", "9172341319", "9794062803"
N_MC = "키친아트 사각 전기 멀티쿠커 KNG-440NK"
N_SOY = "키친아트 대용량 두유제조기 1L"
N_MILK = "알로꼬 전동 라떼 우유거품기"
N_IRIS = "아이리스 가열식 가습기 SHM-260R1"
N_FORN = "포른 올스텐 무선 미니 가습기 400ml"
N_MOR = "모리츠 퓨어블럭 손세척 복합식 가습기 4L"
K = {p: code_for(p) for p in (MC, SOY, MILK, IRIS, FORN, MOR)}

# ═════════ A · 점심 12:00 — 올겨울 최강 한파 ═════════
SRC1 = "출처: 더페어 · 톱스타뉴스(12/26) — 기상청"
n = 5
a1 = [
    a_slide(1, n, """<div class="tag">생활 · 날씨</div>
<h1>오늘은<br>낮에도<br><span class="hl">영하 7도</span></h1>
<p class="lead">서울 아침 영하 13도 한파<br>따뜻한 한 그릇, 집에서</p>""", SRC1, DL),
    a_slide(2, n, """<h2>오늘(26일) <span class="hl">서울</span></h2>
<div class="fig"><div><small>아침 최저</small><strong>-13도</strong></div><div><small>낮 최고</small><strong>-7도</strong></div></div>
<div class="box">전날보다 기온이<br><b class="hl">10도 안팎</b> 떨어졌어요<br>바람 불어 체감은 더 낮게</div>""", SRC1, DL),
    a_slide(3, n, """<h2>전국이 <span class="hl">영하권</span></h2>
<div class="fig"><div><small>전국 아침 최저</small><strong>-16~-4도</strong></div><div><small>춘천 아침</small><strong>-14도</strong></div></div>
<div class="box">인천·수원 아침 <b class="hl">-12도</b><br>대전·대구 아침 -10도<br>부산도 아침 -6도</div>""", SRC1, DL),
    a_slide(4, n, """<h2>내일은 <span class="hl">눈 소식</span></h2>
<ul class="chk"><li>27일(일) 오후 수도권 눈<br><span class="hl">1~5㎝</span> (28일 새벽까지)</li><li>28일(월) 수도권 낮<br><span class="hl">2~6도</span>로 풀려요</li><li>주말 이틀은 <span class="hl">집콕</span> 추천</li></ul>""", SRC1, DL),
    a_slide(5, n, f"""<h2>집콕 <span class="hl">따뜻한 한 그릇</span></h2>
<ol class="prod"><li><b>1</b><img src="{img(MC)}"><div>사각 전기 멀티쿠커<span>품번 {K[MC]} · 키친아트</span></div></li>
<li><b>2</b><img src="{img(SOY)}"><div>두유제조기 1L<span>품번 {K[SOY]} · 키친아트</span></div></li>
<li><b>3</b><img src="{img(MILK)}"><div>전동 우유거품기<span>품번 {K[MILK]} · 라떼용</span></div></li></ol>
<p class="lead" style="font-size:36px">🔗 프로필 링크 → 품번 검색</p>""", "", DL),
]
write(DATE, "A", a1, {
    "title": "올겨울 최강 한파, 서울 아침 영하 13도",
    "caption": f"""{DISC}

오늘 약속 있는 친구한테 보내주세요 🥶 [생활뉴스] 서울 아침 영하 13도, 낮에도 영하 7도

· 26일(토) 서울 아침 최저 -13도, 낮 최고 -7도 — 전날보다 10도 안팎 낮아져
· 전국 아침 최저 -16~-4도 / 춘천 -14도, 인천·수원 -12도
· 27일(일) 오후부터 수도권 눈 1~5㎝, 28일 새벽까지 이어지는 곳도
· 28일(월) 수도권 낮 최고 2~6도로 풀려요

✔ 바람까지 강해 체감온도는 더 낮아요. 오늘은 집에서 따뜻하게

🔗 집콕 따뜻한 한 그릇: 품번 {K[MC]} · {K[SOY]} · {K[MILK]} → 프로필 링크에서 번호 검색

출처: 더페어 · 톱스타뉴스(2026.12.26) — 기상청

#광고 #생활뉴스 #한파 #오늘날씨 #집콕""",
    "products": [prod(1, MC, N_MC, "A"), prod(2, SOY, N_SOY, "A"), prod(3, MILK, N_MILK, "A")],
})

# ═════════ A2 · 퇴근길 18:00 — 난방 켠 방 습도 20%대 (릴스) ═════════
SRC2 = "출처: 공감신문(12/3) · 뉴스핌(12/2) — 지그재그"
n = 5
a2 = [
    a_slide(1, n, """<div class="tag">생활 · 건강</div>
<h1>난방 켠 방<br>습도 <span class="hl">20%대</span>까지</h1>
<p class="lead">겨울 실내 적정 습도는 40~60%<br>오늘 밤 우리 방은 몇 %?</p>""", SRC2, DL),
    a_slide(2, n, """<h2>겨울 방이 <span class="hl">마르는 이유</span></h2>
<div class="fig"><div><small>난방 중 실내 습도</small><strong>20%대</strong></div><div><small>적정 습도</small><strong>40~60%</strong></div></div>
<div class="box">전기장판·온풍기 오래 켠 방은<br>체감 습도 <b class="hl">10%대</b>까지<br>떨어지기도 해요</div>""", "출처: 공감신문(12/3)", DL),
    a_slide(3, n, """<h2>이렇게 <span class="hl">관리</span></h2>
<ul class="chk"><li>환기 <span class="hl">하루 3회</span> 이상<br>한 번에 10분 안팎 (환경부)</li><li>실내 온도는 <span class="hl">18~20도</span></li><li>가습기는 벽·가구에서<br><span class="hl">1m 이상</span> 떨어뜨리기</li></ul>""", "출처: 공감신문(12/3)", DL),
    a_slide(4, n, """<h2>요즘 <span class="hl">많이 사는</span> 겨울 가전</h2>
<div class="fig"><div><small>가습기 거래액</small><strong>+81%</strong></div><div><small>전기장판</small><strong>+665%</strong></div></div>
<div class="box">지그재그 11월 거래액<br>작년 같은 기간보다<br>미니 온풍기는 <b class="hl">18배</b> 넘게</div>""", "출처: 뉴스핌(12/2) — 지그재그", DL),
    a_slide(5, n, f"""<h2>방마다 고르는 <span class="hl">가습기</span></h2>
<ol class="prod"><li><b>1</b><img src="{img(IRIS)}"><div>가열식 가습기<span>품번 {K[IRIS]} · 아이리스</span></div></li>
<li><b>2</b><img src="{img(FORN)}"><div>무선 미니 가습기<span>품번 {K[FORN]} · 책상용 400ml</span></div></li>
<li><b>3</b><img src="{img(MOR)}"><div>복합식 가습기 4L<span>품번 {K[MOR]} · 손세척</span></div></li></ol>
<p class="lead" style="font-size:36px">🔗 프로필 링크 → 품번 검색</p>""", "", DL),
]
write(DATE, "A2", a2, {
    "title": "난방 켠 방 습도 20%대까지, 적정은 40~60%",
    "caption": f"""{DISC}

아침마다 목 칼칼하다는 친구한테 보내주세요 💧 [생활뉴스] 난방 켠 방, 습도 20%대까지 떨어진다

· 난방 중 실내 습도가 20%대까지 떨어지는 경우가 흔하고, 전기장판·온풍기를 오래 켠 방은 체감 습도 10%대까지
· 겨울철 실내 적정 습도는 보통 40~60%, 실내 온도는 18~20도
· 환기는 하루 3회 이상, 한 번에 10분 안팎 (환경부 권장)
· 가습기는 벽·가구에서 1m 이상 떨어뜨려 두기
· 지그재그 11월 거래액: 가습기 81%↑, 전기장판 665%↑ (작년 같은 기간보다)

✔ 오늘 밤 잘 때 가습기 + 짧은 환기

🔗 방마다 고르는 가습기: 품번 {K[IRIS]} · {K[FORN]} · {K[MOR]} → 프로필 링크에서 번호 검색

출처: 공감신문(2026.12.3) · 뉴스핌(2026.12.2) — 지그재그

#광고 #생활뉴스 #가습기 #실내습도 #겨울가전""",
    "products": [prod(1, IRIS, N_IRIS, "A"), prod(2, FORN, N_FORN, "A"), prod(3, MOR, N_MOR, "A")],
}, reel={"style": "A", "scenes": [
    {"type": "hook", "tag": "생활뉴스", "title": "자고 나면<br>목이 <em>칼칼</em>?", "sub": "난방 켠 우리 방 습도부터 보세요"},
    {"type": "fact", "label": "난방 중 실내 습도", "value": "20%대", "note": "이만큼 떨어지는 경우 흔해요",
     "src": "공감신문 12/3"},
    {"type": "fact", "label": "겨울 적정 습도", "value": "40%↑", "note": "40~60%가 적정 · 환기 하루 3회",
     "src": "공감신문 12/3 · 환경부"},
    {"type": "fact", "label": "11월 가습기 거래액", "value": "+81%", "note": "작년 같은 기간보다 (지그재그)",
     "src": "뉴스핌 12/2"},
    {"type": "cta", "title": "오늘 밤은<br><em>가습기 ON</em>", "pids": [IRIS, FORN, MOR]},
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


write(DATE, "B", [poll("서울 아침 -13도 🥶<br>이불 밖 첫 행동은?", "낮에도 -7도 · 더페어·톱스타뉴스 12/26",
                       [("다시 이불 속으로", "오늘은 토요일이니까"), ("보일러 온도부터 올리기", "가스비는 나중에 생각"),
                        ("뜨거운 물 한 잔", "속부터 데우기"), ("따뜻한 라떼 만들기", f"우유거품기 · 품번 {K[MILK]}")], MILK)], {
    "title": "서울 아침 영하 13도, 이불 밖 첫 행동 투표",
    "caption": f"""{DISC}

주말엔 이불 밖으로 안 나오는 친구 태그 🛌 서울 아침 -13도, 이불 밖 첫 행동은?
댓글에 번호로 투표해주세요!

1️⃣ 다시 이불 속으로
2️⃣ 보일러 온도부터 올리기
3️⃣ 뜨거운 물 한 잔
4️⃣ 따뜻한 라떼 만들기

※ 26일(토) 서울 아침 최저 -13도, 낮 최고 -7도 (더페어·톱스타뉴스 12/26, 기상청)

🔗 4번 전동 우유거품기 품번 {K[MILK]} → 프로필 링크에서 번호 검색

#광고 #투표 #공감 #한파 #주말""",
    "products": [prod(1, MILK, N_MILK, "B")],
})

write(DATE, "B2", [poll("자고 일어났을 때 💧<br>나는 어떤 타입?", "난방 켠 방 습도 20%대까지 · 공감신문 12/3",
                        [("멀쩡함", "건조함 모르는 체질"), ("목이 칼칼", "일어나자마자 물부터"),
                         ("젖은 수건 걸고 잠", "아침엔 바싹 말라 있음"), ("가습기 틀고 잠", f"가열식 · 품번 {K[IRIS]}")], IRIS)], {
    "title": "자고 일어났을 때 나는 어떤 타입? 투표",
    "caption": f"""{DISC}

방에 젖은 수건 걸어두는 친구 태그 💧 자고 일어났을 때 나는 어떤 타입?
댓글에 번호로 투표해주세요!

1️⃣ 멀쩡함
2️⃣ 목이 칼칼
3️⃣ 젖은 수건 걸고 잠
4️⃣ 가습기 틀고 잠

※ 난방 중 실내 습도 20%대까지 떨어지기도, 겨울 적정 습도는 40~60% (공감신문 12/3)

🔗 4번 가열식 가습기 품번 {K[IRIS]} → 프로필 링크에서 번호 검색

#광고 #투표 #공감 #가습기 #겨울""",
    "products": [prod(1, IRIS, N_IRIS, "B")],
}, reel={"style": "B", "scenes": [
    {"type": "hook", "tag": "오늘의 투표", "title": "아침에<br>목 상태<br><em>몇 번?</em>", "sub": "자고 일어났을 때 기준으로 골라주세요"},
    {"type": "poll", "title": "자고 일어났을 때 나는?", "options": ["멀쩡함", "목이 칼칼", "젖은 수건 걸고 잠", "가습기 틀고 잠"], "pid": IRIS},
    {"type": "fact", "label": "겨울 적정 습도", "value": "40%↑", "note": "40~60%가 적정 · 난방하면 20%대", "src": "공감신문 12/3"},
    {"type": "cta", "title": "4번 고른 분<br><em>잘하고 있어요</em>", "pids": [IRIS]},
]})

# ═════════ C · 상품소개 ═════════
NOTE = "12/26 쿠팡 검색 기준 · 가격은 바뀔 수 있어요"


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
    c_cover("낮에도 영하 7도 🥶", "집콕 주말", "주방가전", "BEST3", [MC, SOY, MILK]),
    c_prod(1, K[MC], MC, "사각 전기<br>멀티쿠커", ["키친아트 KNG-440NK", "냄비 하나로 끓이고 데우고", "식탁 위에서 바로 한 그릇"],
           ["💰 8만원대", "🚀 로켓배송"]),
    c_prod(2, K[SOY], SOY, "두유제조기<br>1L", ["키친아트 대용량 1L", "따뜻한 두유 집에서", "아침 한 잔 든든하게"],
           ["💰 4만원대", "🚀 로켓배송"]),
    c_prod(3, K[MILK], MILK, "전동<br>우유거품기", ["알로꼬 전동 라떼 거품기", "데운 우유로 홈카페 라떼", "1만원대 가볍게"],
           ["💰 1만원대", "🚀 로켓배송"]),
    c_howto(f"{K[MC]} · {K[SOY]} · {K[MILK]}"),
], {
    "title": "집콕 주말 따뜻한 주방가전 BEST3",
    "caption": f"""{DISC}

이번 주말 집콕하는 친구한테 보내주세요 ☕ 낮에도 영하 7도, 집콕 주말 따뜻한 주방가전 BEST3

❤️구매 방법❤️
프로필 링크 클릭 → 품번 검색

1. {N_MC} 💛 품번 {K[MC]}
냄비 하나로 끓이고 데우는 전기 멀티쿠커. 식탁 위에서 바로 한 그릇. 로켓배송.

2. {N_SOY} 💛 품번 {K[SOY]}
대용량 1L 두유제조기. 따뜻한 두유를 집에서. 로켓배송.

3. {N_MILK} 💛 품번 {K[MILK]}
데운 우유로 홈카페 라떼 거품. 로켓배송.

✔ 26일(토) 서울 아침 -13도, 낮 최고 -7도
✔ 27일(일) 오후 수도권 눈 1~5㎝ — 주말 이틀은 집에서 따뜻하게

※ 더페어 · 톱스타뉴스(12/26) — 기상청
※ {NOTE}

#광고 #쿠팡추천템 #주방가전 #집콕 #홈카페""",
    "products": [prod(1, MC, N_MC, "C"), prod(2, SOY, N_SOY, "C"), prod(3, MILK, N_MILK, "C")],
})

write(DATE, "C2", [
    c_cover("난방 켠 방 습도 20%대 💧", "방마다 고르는", "가습기", "BEST3", [IRIS, FORN, MOR]),
    c_prod(1, K[IRIS], IRIS, "가열식<br>가습기", ["아이리스 SHM-260R1", "물을 끓여 내보내는 가열식", "안방·침실용"],
           ["💰 2만원대", "🚀 로켓배송"]),
    c_prod(2, K[FORN], FORN, "무선 미니<br>가습기", ["포른 올스텐 400ml", "선 없이 책상 위에", "사무실·책상용"],
           ["💰 3만원대", "🚀 로켓배송"]),
    c_prod(3, K[MOR], MOR, "복합식<br>가습기 4L", ["모리츠 퓨어블럭", "손 넣어 씻는 손세척 구조", "거실용 4L"],
           ["💰 3만원대", "🚀 로켓배송"]),
    c_howto(f"{K[IRIS]} · {K[FORN]} · {K[MOR]}"),
], {
    "title": "방마다 고르는 가습기 BEST3",
    "caption": f"""{DISC}

아침마다 목 칼칼한 친구한테 보내주세요 💧 방마다 고르는 가습기 BEST3

❤️구매 방법❤️
프로필 링크 클릭 → 품번 검색

1. {N_IRIS} 💛 품번 {K[IRIS]}
물을 끓여 내보내는 가열식. 안방·침실용. 로켓배송.

2. {N_FORN} 💛 품번 {K[FORN]}
선 없이 쓰는 올스텐 미니 가습기 400ml. 책상·사무실용. 로켓배송.

3. {N_MOR} 💛 품번 {K[MOR]}
손 넣어 씻는 복합식 4L. 거실용. 로켓배송.

✔ 난방 중 실내 습도 20%대까지, 겨울 적정 습도는 40~60%
✔ 가습기는 벽·가구에서 1m 이상 떨어뜨려 두기

※ 공감신문(12/3)
※ {NOTE}

#광고 #쿠팡추천템 #가습기 #겨울가전 #실내습도""",
    "products": [prod(1, IRIS, N_IRIS, "C"), prod(2, FORN, N_FORN, "C"), prod(3, MOR, N_MOR, "C")],
}, reel={"style": "C", "scenes": [
    {"type": "hook", "tag": "BEST 3", "title": "방마다<br><em>가습기</em>", "sub": "난방 켠 방 습도 20%대 · 공감신문",
     "pids": [IRIS, FORN, MOR]},
    {"type": "prod", "pid": IRIS, "name": "가열식 가습기", "point": "안방·침실엔 물 끓이는 가열식", "meta": "2만원대 · 로켓배송"},
    {"type": "prod", "pid": FORN, "name": "무선 미니 가습기", "point": "책상 위엔 선 없는 400ml", "meta": "3만원대 · 로켓배송"},
    {"type": "prod", "pid": MOR, "name": "복합식 가습기 4L", "point": "거실엔 손세척 되는 4L", "meta": "3만원대 · 로켓배송"},
    {"type": "cta", "title": "우리 방에 맞는<br><em>번호</em> 저장!", "pids": [IRIS, FORN, MOR]},
]})
print("ok", K)
