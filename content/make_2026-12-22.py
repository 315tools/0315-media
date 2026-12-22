"""2026-12-22(화, 식품의 날) 게시물 6개 → docs/posts/2026-12-22/{A,B,C,A2,B2,C2}
점심: 오늘 동지(중동지) · 팥죽 남으면 보관법 → 동지 팥 간식 / 퇴근길: 딸기값 작년보다 17.6%↓ → 집에서 딸기 디저트
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from templates import (A_CSS, AD, B_CSS, C_CSS, DISC, ROOT, a_slide, c_foot, c_prod, img, page, write)  # noqa: E402,F401

DATE = "2026-12-22"
DL = "2026.12.22 (화)"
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


JUK, TTEOK, YANG = "7458528018", "8273036053", "8243615531"
BERRY, MILK, CREAM = "7708594893", "6137287622", "205405469"
N_JUK = "본죽 냉장 통단팥죽 270g 6+1컵"
N_TTEOK = "농가살리기 30년 전통 통팥호박찰시루떡"
N_YANG = "해태제과 연양갱"
N_BERRY = "설향 딸기 대과"
N_MILK = "서울우유 연유"
N_CREAM = "서울우유 신선한크림으로 만든 휘핑크림"

# ═════════ A · 점심 12:00 — 오늘 동지, 팥죽 보관 ═════════
SRC1 = "출처: 위키트리(12/8) — 한국천문연구원"
SRC1B = "출처: 위키트리(11/29) — 식품의약품안전처"
n = 5
a1 = [
    a_slide(1, n, """<div class="tag">생활 · 절기</div>
<h1>오늘은 동지<br><span class="hl">팥죽 남으면 이렇게</span></h1>
<p class="lead">1년 중 밤이 가장 긴 날<br>쑤어 둔 팥죽, 식히고 보관하는 법</p>""", SRC1, DL),
    a_slide(2, n, """<h2>2026년 <span class="hl">동지</span></h2>
<div class="fig"><div><small>절입 시각</small><strong>05:50</strong></div><div><small>음력</small><strong>11월 14일</strong></div></div>
<div class="box">음력 11월 10일 이후라 올해는 <b class="hl">중동지</b><br>팥죽을 쑤어 먹어도 무방<br>팥죽이나 팥떡 중 하나를 먹는 풍습</div>""", SRC1, DL),
    a_slide(3, n, """<h2>식힐 땐 <span class="hl">얕고 넓게</span></h2>
<div class="fig"><div><small>세균 잘 자라는 온도</small><strong>4~60도</strong></div><div><small>조리 음식은</small><strong>2시간 안에</strong></div></div>
<div class="box">깊은 냄비째 두면 <b class="hl">가운데가 늦게 식어요</b><br>여러 통에 얕게 나눠 저어 김 빼고<br>김이 잦아들면 바로 뚜껑 덮어 냉장</div>""", SRC1B, DL),
    a_slide(4, n, """<h2>보관 <span class="hl">체크</span></h2>
<ul class="chk"><li>냉장은 <span class="hl">5도 이하</span>, 안쪽 칸에</li><li>오래 둘 건 1회분씩 <span class="hl">영하 18도 냉동</span></li><li>새알심은 <span class="hl">따로</span> 담기</li><li>해동은 냉장에서, <span class="hl">상온 해동 X</span><br>데울 땐 속까지 한 번만</li></ul>""", SRC1B, DL),
    a_slide(5, n, f"""<h2>동지 <span class="hl">팥 간식</span></h2>
<ol class="prod"><li><b>1</b><img src="{img(JUK)}"><div>본죽 냉장 통단팥죽<span>270g · 6+1컵</span></div></li>
<li><b>2</b><img src="{img(TTEOK)}"><div>통팥호박찰시루떡<span>팥떡으로 동지 챙기기</span></div></li>
<li><b>3</b><img src="{img(YANG)}"><div>해태 연양갱<span>한 손에 쏙 팥 간식</span></div></li></ol>
<p class="lead" style="font-size:36px">🔗 프로필 링크 → 12/22 점심 ①~③</p>""", "", DL),
]
write(DATE, "A", a1, {
    "title": "오늘은 동지, 팥죽 남으면 이렇게 보관",
    "slot": 1,
    "caption": f"""{DISC}

[생활뉴스] 오늘은 동지 🥣 팥죽 남으면 이렇게 보관하세요

· 2026년 동지: 12월 22일(화) 오전 5시 50분, 음력 11월 14일 → 올해는 중동지, 팥죽을 쑤어 먹어도 무방
· 팥죽이나 팥떡 가운데 하나를 해 먹는 풍습
· 식약처: 세균이 잘 자라는 온도 약 4~60도, 조리 음식은 2시간 안에

✔ 깊은 냄비째 두지 말고 얕고 넓은 용기 여러 개에 나눠 식히기
✔ 냉장 5도 이하, 오래 둘 건 1회분씩 영하 18도 냉동
✔ 새알심은 따로 / 해동은 냉장에서 / 데울 땐 속까지 한 번만
✔ 시큼한 냄새·거품·끈적임 있으면 맛보지 말고 버리기

🔗 동지 팥 간식 ①~③은 프로필 링크에 있어요
🛒 더 많은 먹거리는 @0315_pick

출처: 위키트리(2026.12.8) — 한국천문연구원 / 위키트리(2026.11.29) — 식품의약품안전처

#광고 #생활뉴스 #동지 #동지팥죽 #팥죽보관 #팥시루떡 #겨울간식""",
    "products": [prod(1, JUK, N_JUK, "A"), prod(2, TTEOK, N_TTEOK, "A"), prod(3, YANG, N_YANG, "A")],
})

# ═════════ A2 · 퇴근길 18:00 — 딸기값 17.6% 하락 ═════════
SRC2 = "출처: 위키트리(12/17) — 한국농수산식품유통공사(aT)"
SRC2B = "출처: 위키트리(12/17) — aT·한국농촌경제연구원"
SRC2C = "출처: 머니투데이(12/4)·비즈니스워치(12/10)"
n = 5
a2 = [
    a_slide(1, n, """<div class="tag">생활 · 물가</div>
<h1>딸기값 작년보다<br><span class="hl">17.6% 내렸다</span></h1>
<p class="lead">크리스마스 앞두고 출하 본격화<br>올겨울은 딸기 부담 덜해요</p>""", SRC2, DL),
    a_slide(2, n, """<h2>설향 <span class="hl">500g 소매가</span></h2>
<div class="fig"><div><small>12월 16일 평균</small><strong>9,968원</strong></div><div><small>1년 전</small><strong>12,104원</strong></div></div>
<div class="box">평년(11,482원)보다도 <b class="hl">13.2% 낮아요</b><br>12월 1일 14,909원 → 16일 9,968원<br>보름 사이 33% 하락</div>""", SRC2, DL),
    a_slide(3, n, """<h2>왜 <span class="hl">내렸나</span></h2>
<div class="fig"><div><small>12월 출하량 (전년比)</small><strong>+7.7%</strong></div><div><small>모종 고사율</small><strong>약 5%</strong></div></div>
<div class="box">평년 30% 안팎이던 모종 피해가 줄어<br><b class="hl">출하량이 늘었어요</b><br>한편 케이크 업계는 딸기케이크 경쟁 중</div>""", SRC2B, DL),
    a_slide(4, n, """<h2>딸기 <span class="hl">이렇게</span></h2>
<ul class="chk"><li>보관은 <span class="hl">냉장 0~4도</span></li><li>씻는 건 먹기 직전<br><span class="hl">1분 담갔다 30초 헹굼</span></li><li>설향 100g 비타민C <span class="hl">67.1㎎</span></li><li>호텔 케이크 최고 <span class="hl">60만원</span><br>집에서 생크림 딸기도 방법</li></ul>""", "출처: 위키트리(12/17) · 비즈니스워치(12/10)", DL),
    a_slide(5, n, f"""<h2>집에서 <span class="hl">딸기 디저트</span></h2>
<ol class="prod"><li><b>1</b><img src="{img(BERRY)}"><div>설향 딸기 대과<span>로켓배송 · 큼직한 대과</span></div></li>
<li><b>2</b><img src="{img(MILK)}"><div>서울우유 연유<span>딸기 찍어 먹기</span></div></li>
<li><b>3</b><img src="{img(CREAM)}"><div>서울우유 휘핑크림<span>생크림 딸기 디저트</span></div></li></ol>
<p class="lead" style="font-size:36px">🔗 프로필 링크 → 12/22 저녁 ①~③</p>""", "", DL),
]
write(DATE, "A2", a2, {
    "title": "딸기값 작년보다 17.6% 내렸다",
    "slot": 2,
    "caption": f"""{DISC}

[생활뉴스] 딸기값 작년보다 17.6% 내렸다 🍓

· 설향 딸기 500g 전국 평균 소매가 9,968원(12/16) — 1년 전 12,104원보다 17.6%, 평년 11,482원보다 13.2% 낮음
· 12월 1일 14,909원 → 16일 9,968원, 보름 새 33% 하락
· 12월 출하량 전년보다 7.7% 증가 전망(한국농촌경제연구원), 모종 고사율 약 5%로 평년(30% 안팎)보다 낮음
· 연말 딸기케이크 경쟁 속 호텔 크리스마스 케이크는 최고 60만원

✔ 딸기 보관은 냉장 0~4도
✔ 씻는 건 먹기 직전, 1분 담갔다 30초 헹굼
✔ 설향 100g 비타민C 67.1㎎

🔗 집에서 딸기 디저트 ①~③은 프로필 링크에 있어요
🛒 더 많은 먹거리는 @0315_pick

출처: 위키트리(2026.12.17) — 한국농수산식품유통공사(aT)·한국농촌경제연구원 / 머니투데이(2026.12.4) / 비즈니스워치(2026.12.10)

#광고 #생활뉴스 #딸기 #설향딸기 #딸기디저트 #연말홈파티 #제철과일""",
    "products": [prod(1, BERRY, N_BERRY, "A"), prod(2, MILK, N_MILK, "A"), prod(3, CREAM, N_CREAM, "A")],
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


write(DATE, "B", [poll("오늘 동지 🥣<br>나의 팥 메뉴는?", "올해는 중동지 · 팥죽이나 팥떡 중 하나 · 위키트리",
                       [("새알심 듬뿍 팥죽", "동지는 역시 팥죽"), ("팥시루떡 한 조각", "올해는 팥떡도 OK"),
                        ("동지가 오늘이었어?", "달력 보고 알았다"), ("데우기만 하는 컵 팥죽", "본죽 통단팥죽")], JUK)], {
    "title": "오늘 동지, 나의 팥 메뉴 투표",
    "slot": 1,
    "caption": f"""{DISC}

📊 오늘 동지 🥣 나의 팥 메뉴는?
댓글에 번호로 투표해주세요!

1️⃣ 새알심 듬뿍 팥죽
2️⃣ 팥시루떡 한 조각
3️⃣ 동지가 오늘이었어?
4️⃣ 데우기만 하는 컵 팥죽

※ 2026년 동지는 12월 22일(음력 11월 14일) 중동지, 팥죽이나 팥떡 가운데 하나를 먹는 풍습 (위키트리 12/8)

🔗 4번 본죽 냉장 통단팥죽 링크는 프로필에
👥 팥죽 같이 먹을 친구 태그

#광고 #투표 #공감 #동지 #동지팥죽 #팥죽""",
    "products": [prod(1, JUK, N_JUK, "B")],
})

write(DATE, "B2", [poll("딸기값 내렸대 🍓<br>나는 어떻게 먹어?", "설향 500g 9,968원 · 작년보다 17.6%↓ · 위키트리(aT)",
                        [("연유에 콕 찍먹", "단짠 아니고 단단"), ("케이크 사러 줄 서기", "크리스마스니까"),
                         ("아직 비싼 줄 알았음", "금딸기 기억"), ("한 팩 통째로 혼자", "설향 딸기 대과")], BERRY)], {
    "title": "딸기값 내렸대, 나는 어떻게 먹어 투표",
    "slot": 2,
    "caption": f"""{DISC}

📊 딸기값 내렸대 🍓 나는 어떻게 먹어?
댓글에 번호로 투표해주세요!

1️⃣ 연유에 콕 찍먹
2️⃣ 케이크 사러 줄 서기
3️⃣ 아직 비싼 줄 알았음
4️⃣ 한 팩 통째로 혼자

※ 설향 딸기 500g 평균 소매가 9,968원(12/16), 1년 전보다 17.6% 낮음 (위키트리 12/17, aT)

🔗 4번 설향 딸기 대과 링크는 프로필에
👥 딸기 혼자 다 먹는 친구 태그

#광고 #투표 #공감 #딸기 #설향딸기 #겨울과일""",
    "products": [prod(1, BERRY, N_BERRY, "B")],
})

# ═════════ C · 상품소개 ═════════
NOTE = "12/22 쿠팡 검색 기준 · 가격은 바뀔 수 있어요"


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
    c_cover("오늘은 동지 🥣", "동지에 먹는", "팥 간식", "BEST3", [JUK, TTEOK, YANG]),
    c_prod(1, "0364", JUK, "본죽<br>냉장 통단팥죽", ["데우기만 하면 되는 컵 팥죽", "270g 6+1컵 · 7개", "동지 팥죽 간편하게"],
           ["💰 2만원대", "❄️ 냉장"]),
    c_prod(2, "0365", TTEOK, "통팥호박<br>찰시루떡", ["통팥 올린 호박 찰시루떡", "팥죽 대신 팥떡으로", "30년 전통 떡집"],
           ["💰 1만원대", "🚚 무료배송"]),
    c_prod(3, "0366", YANG, "해태제과<br>연양갱", ["오래 사랑받은 팥 양갱", "한 손에 쏙 간식", "가방에 하나씩"],
           ["💰 1만원대", "🚀 로켓배송"]),
    c_howto("0364~0366"),
], {
    "title": "동지에 먹는 팥 간식 BEST3",
    "slot": 1,
    "caption": f"""{DISC}

오늘은 동지 🥣 동지에 먹는 팥 간식 BEST3

❤️구매 방법❤️
프로필 링크 클릭 → 품번 검색

1. 본죽 냉장 통단팥죽 270g 6+1컵 💛 품번 0364
데우기만 하면 되는 컵 팥죽. 냉장 상품.

2. 농가살리기 30년 전통 통팥호박찰시루떡 💛 품번 0365
팥죽 대신 팥떡으로 동지 챙기기. 무료배송.

3. 해태제과 연양갱 💛 품번 0366
한 손에 쏙 들어가는 팥 간식. 로켓배송.

✔ 2026년 동지는 중동지 — 팥죽이나 팥떡 중 하나를 먹는 풍습
✔ 남은 팥죽은 얕은 용기에 나눠 식혀 냉장

※ 동지: 위키트리(12/8) — 한국천문연구원
※ {NOTE}

#광고 #쿠팡추천템 #식품 #동지 #팥죽 #팥시루떡 #양갱""",
    "products": [prod(1, JUK, N_JUK, "C", "0364"), prod(2, TTEOK, N_TTEOK, "C", "0365"), prod(3, YANG, N_YANG, "C", "0366")],
})

write(DATE, "C2", [
    c_cover("딸기값 작년보다 17.6%↓ 🍓", "집에서 만드는", "딸기 디저트", "BEST3", [BERRY, MILK, CREAM]),
    c_prod(1, "0367", BERRY, "설향 딸기<br>대과", ["겨울 대표 딸기 설향", "큼직한 대과", "보관은 냉장 0~4도"],
           ["💰 9천원대", "🚀 로켓배송"]),
    c_prod(2, "0368", MILK, "서울우유<br>연유", ["딸기 찍어 먹는 연유", "짜서 쓰는 용기", "빙수·라떼에도"],
           ["💰 3천원대", "🚀 로켓배송"]),
    c_prod(3, "0369", CREAM, "서울우유<br>휘핑크림", ["신선한 크림으로 만든 휘핑크림", "휘핑해서 딸기 생크림 디저트", "케이크 대신 홈디저트"],
           ["💰 1만원대", "🚀 로켓배송"]),
    c_howto("0367~0369"),
], {
    "title": "집에서 만드는 딸기 디저트 BEST3",
    "slot": 2,
    "caption": f"""{DISC}

딸기값 작년보다 17.6%↓ 🍓 집에서 만드는 딸기 디저트 BEST3

❤️구매 방법❤️
프로필 링크 클릭 → 품번 검색

1. 설향 딸기 대과 💛 품번 0367
겨울 대표 품종 설향, 큼직한 대과. 로켓배송.

2. 서울우유 연유 💛 품번 0368
딸기 찍어 먹는 연유. 로켓배송.

3. 서울우유 신선한크림으로 만든 휘핑크림 💛 품번 0369
휘핑해서 딸기 생크림 디저트로. 로켓배송.

✔ 딸기는 냉장 0~4도 보관, 먹기 직전에 1분 담갔다 30초 헹굼

※ 딸기 가격: 위키트리(12/17) — aT, 설향 500g 9,968원(12/16)
※ {NOTE}

#광고 #쿠팡추천템 #식품 #딸기 #설향딸기 #연유 #휘핑크림""",
    "products": [prod(1, BERRY, N_BERRY, "C", "0367"), prod(2, MILK, N_MILK, "C", "0368"), prod(3, CREAM, N_CREAM, "C", "0369")],
})
print("ok")
