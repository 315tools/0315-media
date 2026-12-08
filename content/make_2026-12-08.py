"""2026-12-08(화, 식품의 날) 게시물 6개 → docs/posts/2026-12-08/{A,B,C,A2,B2,C2}
점심: 12월 겨울장마, 전국 비 → 비 오는 날 국물 간편식 / 퇴근길: 해수부 12월 이달의 수산물 굴 → 굴 요리템
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from templates import (A_CSS, AD, B_CSS, C_CSS, DISC, ROOT, a_slide, c_foot, c_prod, img, page, write)  # noqa: E402,F401

DATE = "2026-12-08"
DL = "2026.12.08 (화)"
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




FISH, KAL, UDON = "7635399805", "1435992638", "9718932070"
GUL, MAE, JEON = "6495197405", "1231874764", "8943585469"
N_FISH = "대림선 진한어묵탕"
N_KAL = "하림 닭한마리 칼국수 밀키트"
N_UDON = "키다리식품 휴게소 일품 가락우동 2인분 (냉동)"
N_GUL = "신선작 생굴 (냉동) 1kg"
N_MAE = "청조푸드 가마솥 매생이 굴국 (냉장)"
N_JEON = "정감밥상 한입 굴전 (냉동)"

# ═════════ A · 점심 12:00 — 12월 겨울장마 ═════════
SRC1 = "출처: 월요신문·뉴스에듀신문·더페어(12/8) — 기상청"
n = 5
a1 = [
    a_slide(1, n, """<div class="tag">생활 · 날씨</div>
<h1>12월인데<br><span class="hl">겨울장마</span></h1>
<p class="lead">오늘도 전국 흐리고 비<br>점심은 따끈한 국물로</p>""", SRC1, DL),
    a_slide(2, n, """<h2>오늘 <span class="hl">전국 기온</span></h2>
<div class="fig"><div><small>아침 최저</small><strong>5~14도</strong></div><div><small>낮 최고</small><strong>7~17도</strong></div></div>
<div class="box">서울 아침 <b class="hl">7도</b> · 낮 <b class="hl">9도</b><br>평년 낮 최고 <b class="hl">4~11도</b></div>""", SRC1, DL),
    a_slide(3, n, """<h2>7~8일 <span class="hl">예상 비</span></h2>
<div class="fig"><div><small>강원 동해안·산지</small><strong>30~80㎜</strong></div><div><small>서울·인천·경기</small><strong>5~30㎜</strong></div></div>
<div class="box">강원 동해안·산지 많은 곳<br><b class="hl">100㎜ 이상</b></div>""", SRC1, DL),
    a_slide(4, n, """<h2>오늘 <span class="hl">이것도 체크</span></h2>
<ul class="chk"><li>수도권 비 <span class="hl">오후 3~6시</span> 그쳐</li><li>강원 중·북부 산지 눈 <span class="hl">3~8㎝</span></li><li>9~10일 다시 <span class="hl">비·눈</span></li><li>미세먼지는 <span class="hl">'좋음'</span></li></ul>""", SRC1, DL),
    a_slide(5, n, f"""<h2>비 오는 날 <span class="hl">국물템</span></h2>
<ol class="prod"><li><b>1</b><img src="{img(FISH)}"><div>진한 어묵탕<span>대림선</span></div></li>
<li><b>2</b><img src="{img(KAL)}"><div>닭한마리 칼국수<span>하림 · 밀키트</span></div></li>
<li><b>3</b><img src="{img(UDON)}"><div>휴게소 가락우동<span>키다리식품 · 2인분</span></div></li></ol>
<p class="lead" style="font-size:36px">🔗 프로필 링크 → 12/8 점심 ①~③</p>""", "", DL),
]
write(DATE, "A", a1, {
    "title": "12월인데 겨울장마, 8일도 전국 흐리고 비",
    "slot": 1,
    "caption": f"""{DISC}

[생활뉴스] 12월인데 겨울장마 ☔ 오늘도 전국 흐리고 비

· 8일(화) 아침 최저 5~14도, 낮 최고 7~17도 — 평년(낮 4~11도)보다 포근
· 서울 아침 7도, 낮 9도
· 7~8일 예상 강수량: 강원 동해안·산지 30~80㎜(많은 곳 100㎜ 이상)
· 서울·인천·경기 5~30㎜
· 수도권 비는 오후 3~6시쯤 그칠 전망
· 강원 중·북부 산지 8일 오후~밤 눈 3~8㎝
· 9~10일 다시 비·눈 소식, 미세먼지는 '좋음'

✔ 우산 챙기고, 가벼운 겉옷 하나 더
✔ 비 오는 날 점심은 따끈한 국물로

🔗 비 오는 날 국물템 ①~③은 프로필 링크에 있어요
🛒 더 많은 먹거리는 @0315_pick

출처: 월요신문·뉴스에듀신문·더페어(2026.12.08) — 기상청 예보

#광고 #생활뉴스 #날씨 #겨울장마 #겨울비 #어묵탕 #칼국수 #식품""",
    "products": [prod(1, FISH, N_FISH, "A"), prod(2, KAL, N_KAL, "A"), prod(3, UDON, N_UDON, "A")],
})

# ═════════ A2 · 퇴근길 18:00 — 12월 이달의 수산물 굴 ═════════
SRC2 = "출처: 머니투데이(12/1)·위키트리(12/2) — 해양수산부"
n = 5
a2 = [
    a_slide(1, n, """<div class="tag">생활 · 제철</div>
<h1>12월은<br><span class="hl">굴의 계절</span></h1>
<p class="lead">해수부 '이달의 수산물'<br>굴·숭어 선정</p>""", SRC2, DL),
    a_slide(2, n, """<h2>굴 100g <span class="hl">영양</span></h2>
<div class="fig"><div><small>단백질</small><strong>약 10.3g</strong></div><div><small>아연</small><strong>약 13.2㎎</strong></div></div>
<div class="box">성인 남성 하루 아연 권장 <b class="hl">10㎎</b><br>열량은 약 <b class="hl">70㎉</b></div>""", SRC2, DL),
    a_slide(3, n, """<h2>왜 <span class="hl">겨울 굴</span>일까</h2>
<div class="box" style="margin-top:40px">겨울엔 <b class="hl">글리코겐</b> 등 함량이 늘어<br>맛이 한층 좋아져요</div>
<div class="box">'바다의 우유'<br><b class="hl">남해안</b> 중심으로 양식</div>""", SRC2, DL),
    a_slide(4, n, """<h2>굴 <span class="hl">이렇게 챙기기</span></h2>
<ul class="chk"><li>익힐 땐 <span class="hl">85도 이상 1분</span> 이상</li><li>씻을 땐 <span class="hl">3% 소금물</span></li><li>냉장은 <span class="hl">2~3일</span>, 오래 두면 냉동</li><li>굴국밥·굴전·<span class="hl">굴무침</span>으로</li></ul>""", SRC2, DL),
    a_slide(5, n, f"""<h2>제철 맞은 <span class="hl">굴 요리템</span></h2>
<ol class="prod"><li><b>1</b><img src="{img(GUL)}"><div>냉동 생굴 1kg<span>신선작 · 익혀 드세요</span></div></li>
<li><b>2</b><img src="{img(MAE)}"><div>매생이 굴국<span>청조푸드 · 냉장</span></div></li>
<li><b>3</b><img src="{img(JEON)}"><div>한입 굴전<span>정감밥상 · 냉동</span></div></li></ol>
<p class="lead" style="font-size:36px">🔗 프로필 링크 → 12/8 저녁 ①~③</p>""", "", DL),
]
write(DATE, "A2", a2, {
    "title": "12월 이달의 수산물 굴, 겨울에 더 맛있는 이유",
    "slot": 2,
    "caption": f"""{DISC}

[생활뉴스] 12월은 굴의 계절 🦪 해수부 '이달의 수산물' 굴·숭어

· 해양수산부, 12월 이달의 수산물로 굴과 숭어 선정
· 굴은 겨울철 글리코겐 등 함량이 늘어 맛이 한층 좋아지고 '바다의 우유'로 불려요
· 굴 100g: 단백질 약 10.3g, 아연 약 13.2㎎, 철분 약 5.1㎎, 약 70㎉
· 성인 남성 하루 아연 권장량 10㎎을 굴 100g으로 채울 수 있어요
· 숭어 100g 단백질 약 20g

✔ 익혀 먹을 땐 85도 이상에서 1분 이상 가열
✔ 3% 소금물에 씻고, 냉장은 2~3일 · 오래 두면 냉동
✔ 굴국밥·굴전·굴무침으로

🔗 제철 굴 요리템 ①~③은 프로필 링크에 있어요
🛒 더 많은 먹거리는 @0315_pick

출처: 머니투데이(2026.12.01)·위키트리(2026.12.02) — 해양수산부 '이달의 수산물'

#광고 #생활뉴스 #제철음식 #굴 #이달의수산물 #굴전 #굴국 #식품""",
    "products": [prod(1, GUL, N_GUL, "A"), prod(2, MAE, N_MAE, "A"), prod(3, JEON, N_JEON, "A")],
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


write(DATE, "B", [poll("12월에 웬 장마 ☔<br>비 오는 날 점심은?", "8일 전국 흐리고 비 · 기상청",
                       [("뜨끈한 국밥집", "비 맞아도 간다"), ("짬뽕 배달", "배달비는 눈 감기"),
                        ("편의점 컵라면", "나가기 싫어"), ("집에서 어묵탕", "끓이기만 하면 끝")], FISH)], {
    "title": "비 오는 날 점심 투표",
    "slot": 1,
    "caption": f"""{DISC}

📊 12월에 웬 장마 ☔ 비 오는 날 점심은?
댓글에 번호로 투표해주세요!

1️⃣ 뜨끈한 국밥집
2️⃣ 짬뽕 배달
3️⃣ 편의점 컵라면
4️⃣ 집에서 어묵탕

※ 8일 전국 흐리고 비, 9~10일 다시 비·눈 (기상청 예보, 월요신문·뉴스에듀신문 12/8)

🔗 4번 대림선 진한어묵탕 링크는 프로필에
👥 점심 메뉴 못 고르는 친구 태그

#광고 #투표 #공감 #겨울장마 #점심메뉴 #어묵탕""",
    "products": [prod(1, FISH, N_FISH, "B")],
})

write(DATE, "B2", [poll("12월은 굴의 계절 🦪<br>굴은 어떻게?", "해수부 12월 이달의 수산물 · 굴·숭어",
                        [("굴은 패스", "식감이 좀…"), ("굴국밥 한 그릇", "국물이 시원"),
                         ("굴전 부쳐서", "막 부친 게 최고"), ("냉동 굴 쟁여두기", "먹을 때 꺼내 요리")], GUL)], {
    "title": "굴 먹는 법 투표",
    "slot": 2,
    "caption": f"""{DISC}

📊 12월은 굴의 계절 🦪 굴은 어떻게 드세요?
댓글에 번호로 투표해주세요!

1️⃣ 굴은 패스
2️⃣ 굴국밥 한 그릇
3️⃣ 굴전 부쳐서
4️⃣ 냉동 굴 쟁여두기

※ 해양수산부 12월 이달의 수산물: 굴·숭어 (머니투데이 12/1)
※ 익혀 먹을 땐 85도 이상 1분 이상 (위키트리 12/2)

🔗 4번 신선작 냉동 생굴 링크는 프로필에
👥 굴 좋아하는 친구 태그

#광고 #투표 #공감 #굴 #제철음식 #굴전""",
    "products": [prod(1, GUL, N_GUL, "B")],
})

# ═════════ C · 상품소개 ═════════
NOTE = "12/8 쿠팡 검색 기준 · 가격은 바뀔 수 있어요"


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
    c_cover("12월에 웬 장마 ☔", "비 오는 날", "국물템", "BEST3", [FISH, KAL, UDON]),
    c_prod(1, "0280", FISH, "진한<br>어묵탕", ["대림선", "진한어묵탕", "끓이기만 하면 끝"],
           ["💰 1만원대", "📦 로켓배송"]),
    c_prod(2, "0281", KAL, "닭한마리<br>칼국수", ["하림", "닭한마리 칼국수", "밀키트"],
           ["💰 1만원대", "📦 로켓배송"]),
    c_prod(3, "0282", UDON, "휴게소<br>가락우동", ["키다리식품", "휴게소 일품 가락우동", "2인분 · 냉동"],
           ["💰 1만원대", "📦 로켓배송"]),
    c_howto("0280~0282"),
], {
    "title": "비 오는 날 국물템 BEST3",
    "slot": 1,
    "caption": f"""{DISC}

12월에 웬 장마 ☔ 비 오는 날 국물템 BEST3

❤️구매 방법❤️
프로필 링크 클릭 → 품번 검색

1. 대림선 진한어묵탕 💛 품번 0280
어묵에 국물까지, 끓이기만 하면 끝.

2. 하림 닭한마리 칼국수 밀키트 💛 품번 0281
닭한마리 국물에 칼국수까지.

3. 키다리식품 휴게소 일품 가락우동 2인분 (냉동) 💛 품번 0282
휴게소 그 가락우동, 집에서 2인분.

✔ 8일 전국 흐리고 비, 9~10일 다시 비·눈

※ 날씨: 기상청 예보(월요신문·뉴스에듀신문 12/8)
※ {NOTE}

#광고 #쿠팡추천템 #식품 #어묵탕 #칼국수 #우동 #겨울장마""",
    "products": [prod(1, FISH, N_FISH, "C", "0280"), prod(2, KAL, N_KAL, "C", "0281"), prod(3, UDON, N_UDON, "C", "0282")],
})

write(DATE, "C2", [
    c_cover("해수부 12월 수산물 🦪", "제철 맞은", "굴 요리", "BEST3", [GUL, MAE, JEON]),
    c_prod(1, "0283", GUL, "냉동<br>생굴", ["신선작", "생굴 (냉동) 1kg", "익혀서 굴국·굴전으로"],
           ["💰 1만원대", "📦 로켓배송"]),
    c_prod(2, "0284", MAE, "매생이<br>굴국", ["청조푸드", "가마솥 매생이 굴국", "냉장"],
           ["💰 1만원대", "📦 로켓배송"]),
    c_prod(3, "0285", JEON, "한입<br>굴전", ["정감밥상", "한입 굴전", "냉동 · 데우기만"],
           ["💰 9천원대", "📦 로켓배송"]),
    c_howto("0283~0285"),
], {
    "title": "제철 굴 요리 BEST3",
    "slot": 2,
    "caption": f"""{DISC}

해수부 12월 수산물 🦪 제철 맞은 굴 요리 BEST3

❤️구매 방법❤️
프로필 링크 클릭 → 품번 검색

1. 신선작 생굴 (냉동) 1kg 💛 품번 0283
쟁여두고 굴국·굴전에. 85도 이상 1분 이상 익혀서.

2. 청조푸드 가마솥 매생이 굴국 (냉장) 💛 품번 0284
매생이에 굴, 데우기만 하면 한 그릇.

3. 정감밥상 한입 굴전 (냉동) 💛 품번 0285
한입 크기 굴전, 데우기만.

✔ 해수부 12월 이달의 수산물: 굴·숭어

※ 머니투데이(12/1)·위키트리(12/2)
※ {NOTE}

#광고 #쿠팡추천템 #식품 #굴 #제철음식 #굴전 #매생이굴국""",
    "products": [prod(1, GUL, N_GUL, "C", "0283"), prod(2, MAE, N_MAE, "C", "0284"), prod(3, JEON, N_JEON, "C", "0285")],
})
print("ok")
