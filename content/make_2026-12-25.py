"""2026-12-25(금, 식품의 날) 게시물 6개 → docs/posts/2026-12-25/{A,B,C,A2,B2,C2}
점심: 주말 서울 아침 영하 12도, 겨울 간식은 집에서(호빵 온라인 매출 31%↑) → 데워 먹는 겨울 간식
퇴근길(릴스): 귤값 1년 전보다 17.4% 내렸다, 사과도 생산 10.8%↑ → 값 내린 겨울 과일
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from templates import (A_CSS, AD, B_CSS, C_CSS, DISC, ROOT, a_slide, c_foot, c_prod, code_for, img, page, write)  # noqa: E402,F401

DATE = "2026-12-25"
DL = "2026.12.25 (금)"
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


HOB, HOT, FISH = "9141856844", "9795446418", "9592526675"
TAN, APL, HAL = "9742388618", "9854263272", "9876612164"
N_HOB = "삼립호빵 정통단팥·야채·피자 3봉"
N_HOT = "안흥식품 수제 얇은피 왕호떡 (냉동)"
N_FISH = "숙미언니네 미니붕어빵 단팥 1kg (냉동)"
N_TAN = "고당도 제주 감귤 로얄과 5kg"
N_APL = "고당도 부사 못난이사과 5kg 가정용"
N_HAL = "고당도 제주 한라봉 2kg"
K = {p: code_for(p) for p in (HOB, HOT, FISH, TAN, APL, HAL)}

# ═════════ A · 점심 12:00 — 주말 한파, 겨울 간식은 집에서 ═════════
SRC1 = "출처: 세계일보(12/23) · SBS Biz(12/22) — 기상청"
SRC1B = "출처: 세계일보(12/9) — 삼립·컬리·GS25"
n = 5
a1 = [
    a_slide(1, n, """<div class="tag">생활 · 먹거리</div>
<h1>붕어빵 찾아<br>골목 돌던 시절<br><span class="hl">이젠 집에서</span></h1>
<p class="lead">주말 서울 아침 영하 12도<br>겨울 간식, 집에서 데워 먹는다</p>""", "출처: 세계일보(12/9 · 12/23) — 기상청·삼립", DL),
    a_slide(2, n, """<h2>이번 주말 <span class="hl">한파</span></h2>
<div class="fig"><div><small>26일(토) 서울 아침</small><strong>-12도</strong></div><div><small>27일(일) 서울 아침</small><strong>-11도</strong></div></div>
<div class="box">26일부터 아침 최저기온<br><b class="hl">영하 15도</b>까지 떨어지는 곳도<br>주말 외출 전 단단히 대비</div>""", SRC1, DL),
    a_slide(3, n, """<h2>집에서 먹는 <span class="hl">겨울 간식</span></h2>
<div class="fig"><div><small>삼립호빵 온라인</small><strong>+31%</strong></div><div><small>컬리 호떡 거래액</small><strong>+168%</strong></div></div>
<div class="box">소형 붕어빵 거래액 <b class="hl">+77%</b><br>배민 B마트 호빵 매출 +133%<br>(모두 작년 같은 기간보다)</div>""", SRC1B, DL),
    a_slide(4, n, """<h2>편의점도 <span class="hl">겨울 먹거리</span></h2>
<ul class="chk"><li>GS25 겨울 먹거리 매출<br><span class="hl">85.6% 증가</span> (10/1~25)</li><li>쿠팡 호빵 매출 <span class="hl">28%</span> 증가</li><li>나가기 추운 주말엔<br>냉동실에 <span class="hl">쟁여두기</span></li></ul>""", SRC1B, DL),
    a_slide(5, n, f"""<h2>데워 먹는 <span class="hl">겨울 간식</span></h2>
<ol class="prod"><li><b>1</b><img src="{img(HOB)}"><div>삼립호빵 3봉<span>품번 {K[HOB]} · 단팥·야채·피자</span></div></li>
<li><b>2</b><img src="{img(HOT)}"><div>얇은피 왕호떡<span>품번 {K[HOT]} · 냉동</span></div></li>
<li><b>3</b><img src="{img(FISH)}"><div>미니붕어빵 1kg<span>품번 {K[FISH]} · 단팥 · 냉동</span></div></li></ol>
<p class="lead" style="font-size:36px">🔗 프로필 링크 → 품번 검색</p>""", "", DL),
]
write(DATE, "A", a1, {
    "title": "주말 서울 영하 12도, 겨울 간식은 집에서",
    "caption": f"""{DISC}

붕어빵 같이 사러 다니던 친구한테 보내주세요 🐟 [생활뉴스] 주말 서울 영하 12도, 겨울 간식은 집에서

· 26일(토) 서울 아침 -12도, 27일(일) -11도 — 26일부터 아침 최저 영하 15도까지 떨어지는 곳도
· 삼립호빵 온라인 누적 매출 작년 같은 기간보다 31%↑ (11월~12월 첫째 주) / 배민 B마트 133%↑, 쿠팡 28%↑
· 컬리 호떡 거래액 168%↑(11/15~30), 소형 붕어빵 거래액 77%↑
· GS25 겨울 먹거리 매출 85.6%↑ (10/1~25)

✔ 추운 주말, 나가지 말고 냉동실에서 꺼내 데우기

🔗 데워 먹는 겨울 간식: 품번 {K[HOB]} · {K[HOT]} · {K[FISH]} → 프로필 링크에서 번호 검색

출처: 세계일보(2026.12.9 · 12.23) · SBS Biz(2026.12.22) — 기상청

#광고 #생활뉴스 #겨울간식 #호빵 #붕어빵""",
    "products": [prod(1, HOB, N_HOB, "A"), prod(2, HOT, N_HOT, "A"), prod(3, FISH, N_FISH, "A")],
})

# ═════════ A2 · 퇴근길 18:00 — 귤·사과값 내렸다 (릴스) ═════════
SRC2 = "출처: 뉴스1(12/9) — aT · SBS Biz(11/5) — 농업관측센터"
n = 5
a2 = [
    a_slide(1, n, """<div class="tag">생활 · 물가</div>
<h1>올겨울 귤값<br><span class="hl">작년보다 17.4%↓</span></h1>
<p class="lead">사과도 생산 늘어 가격 안정<br>겨울 과일 부담 덜었다</p>""", SRC2, DL),
    a_slide(2, n, """<h2>노지감귤 <span class="hl">10개</span></h2>
<div class="fig"><div><small>소비자 평균 (12/7)</small><strong>3,577원</strong></div><div><small>1년 전보다</small><strong>-17.4%</strong></div></div>
<div class="box">노지감귤 생산량 <b class="hl">43만3천t</b><br>작년보다 5.6% 늘었어요<br>12월 출하량도 +5.2% 전망</div>""", SRC2, DL),
    a_slide(3, n, """<h2>사과도 <span class="hl">내렸다</span></h2>
<div class="fig"><div><small>사과 생산량</small><strong>+10.8%</strong></div><div><small>후지 10개 (11/3)</small><strong>-21.0%</strong></div></div>
<div class="box">생산량 <b class="hl">49만6천t</b><br>후지 10개 평균 2만1,571원<br>(1년 전보다 21.0% 낮음)</div>""", SRC2, DL),
    a_slide(4, n, """<h2>겨울 과일 <span class="hl">이렇게</span></h2>
<ul class="chk"><li>귤은 <span class="hl">박스째</span> 사도 부담 덜해요</li><li>모양 덜 예쁜 <span class="hl">가정용</span>은<br>더 저렴하게</li><li>딸기 출하량도 7.7% 증가</li></ul>""", SRC2, DL),
    a_slide(5, n, f"""<h2>값 내린 <span class="hl">겨울 과일</span></h2>
<ol class="prod"><li><b>1</b><img src="{img(TAN)}"><div>제주 감귤 5kg<span>품번 {K[TAN]} · 로얄과</span></div></li>
<li><b>2</b><img src="{img(APL)}"><div>부사 못난이사과 5kg<span>품번 {K[APL]} · 가정용</span></div></li>
<li><b>3</b><img src="{img(HAL)}"><div>제주 한라봉 2kg<span>품번 {K[HAL]}</span></div></li></ol>
<p class="lead" style="font-size:36px">🔗 프로필 링크 → 품번 검색</p>""", "", DL),
]
write(DATE, "A2", a2, {
    "title": "귤값 1년 전보다 17.4% 내렸다, 사과도 안정",
    "caption": f"""{DISC}

귤 박스째 먹는 친구한테 보내주세요 🍊 [생활뉴스] 올겨울 귤값, 작년보다 17.4% 내렸다

· 노지감귤 10개 소비자 평균 3,577원 — 1년 전보다 17.4% 저렴 (aT, 12/7 기준)
· 노지감귤 생산량 43만3천t, 작년보다 5.6%↑ / 12월 출하량 5.2%↑ 전망
· 사과 생산량 49만6천t, 작년보다 10.8%↑ / 후지 10개 평균 2만1,571원, 1년 전보다 21.0%↓ (11/3 기준)
· 딸기 이달 출하량도 지난해보다 7.7%↑

✔ 모양 덜 예쁜 가정용·못난이 과일로 더 알뜰하게

🔗 값 내린 겨울 과일: 품번 {K[TAN]} · {K[APL]} · {K[HAL]} → 프로필 링크에서 번호 검색

출처: 뉴스1(2026.12.9) · SBS Biz(2026.11.5)

#광고 #생활뉴스 #귤 #겨울과일 #물가""",
    "products": [prod(1, TAN, N_TAN, "A"), prod(2, APL, N_APL, "A"), prod(3, HAL, N_HAL, "A")],
}, reel={"style": "A", "scenes": [
    {"type": "hook", "tag": "생활뉴스", "title": "올겨울 귤<br><em>작년보다</em><br>싸졌어요", "sub": "귤 좋아하는 사람 손!"},
    {"type": "fact", "label": "노지감귤 10개", "value": "3,577원", "note": "1년 전보다 17.4%↓",
     "src": "뉴스1 12/9 · aT"},
    {"type": "fact", "label": "사과 생산량 증가", "value": "10.8%", "note": "후지 사과값은 21%↓",
     "src": "SBS Biz 11/5 · 농업관측센터"},
    {"type": "fact", "label": "감귤 생산량 증가", "value": "5.6%", "note": "작년보다 늘었어요",
     "src": "SBS Biz 11/5 · 농업관측센터"},
    {"type": "cta", "title": "올겨울은<br><em>박스째</em>", "pids": [TAN, APL, HAL]},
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


write(DATE, "B", [poll("주말 서울 -12도 🥶<br>집에서 먹을 겨울 간식은?", "소형 붕어빵 거래액 77%↑ · 세계일보 12/9",
                       [("호빵 데워 먹기", "단팥 vs 야채 논쟁 시작"), ("호떡 프라이팬에 굽기", "설탕 꿀 조심"),
                        ("군고구마 에어프라이어", "껍질까지 맛있음"), ("미니 붕어빵 한 봉지", f"단팥 1kg · 품번 {K[FISH]}")], FISH)], {
    "title": "주말 서울 영하 12도, 집에서 먹을 겨울 간식 투표",
    "caption": f"""{DISC}

붕어빵 머리부터 먹는 친구 태그 🐟 주말 서울 -12도, 집에서 먹을 겨울 간식은?
댓글에 번호로 투표해주세요!

1️⃣ 호빵 데워 먹기
2️⃣ 호떡 프라이팬에 굽기
3️⃣ 군고구마 에어프라이어
4️⃣ 미니 붕어빵 한 봉지

※ 26일(토) 서울 아침 -12도 (세계일보 12/23, 기상청) / 소형 붕어빵 거래액 작년보다 77%↑ (세계일보 12/9)

🔗 4번 미니붕어빵 품번 {K[FISH]} → 프로필 링크에서 번호 검색

#광고 #투표 #공감 #겨울간식 #붕어빵""",
    "products": [prod(1, FISH, N_FISH, "B")],
})

write(DATE, "B2", [poll("귤 한 번 까기 시작하면 🍊<br>나는 몇 개?", "귤값 1년 전보다 17.4%↓ · 뉴스1(aT) 12/9",
                        [("딱 1~2개", "절제력 만렙"), ("3~5개", "손이 노래지기 직전"),
                         ("한 봉지 순삭", "정신 차리면 껍질 산"), ("박스째 쟁여두기", f"감귤 5kg · 품번 {K[TAN]}")], TAN)], {
    "title": "귤 한 번 까면 나는 몇 개? 투표",
    "caption": f"""{DISC}

손 노래질 때까지 귤 까는 친구 태그 🍊 귤 한 번 까기 시작하면 나는 몇 개?
댓글에 번호로 투표해주세요!

1️⃣ 딱 1~2개
2️⃣ 3~5개
3️⃣ 한 봉지 순삭
4️⃣ 박스째 쟁여두기

※ 노지감귤 10개 소비자 평균 3,577원, 1년 전보다 17.4% 저렴 (뉴스1 12/9, aT 12/7 기준)

🔗 4번 제주 감귤 5kg 품번 {K[TAN]} → 프로필 링크에서 번호 검색

#광고 #투표 #공감 #귤 #겨울과일""",
    "products": [prod(1, TAN, N_TAN, "B")],
}, reel={"style": "B", "scenes": [
    {"type": "hook", "tag": "오늘의 투표", "title": "귤 까기<br>시작하면<br><em>몇 개?</em>", "sub": "솔직하게 번호만 골라주세요"},
    {"type": "poll", "title": "귤 한 번 까면 나는?", "options": ["딱 1~2개", "3~5개", "한 봉지 순삭", "박스째 쟁여두기"], "pid": TAN},
    {"type": "fact", "label": "올겨울 귤값", "value": "-17.4%", "note": "1년 전보다 내렸어요", "src": "뉴스1 12/9 · aT"},
    {"type": "cta", "title": "4번 고른 분은<br><em>5kg 박스로</em>", "pids": [TAN]},
]})

# ═════════ C · 상품소개 ═════════
NOTE = "12/25 쿠팡 검색 기준 · 가격은 바뀔 수 있어요"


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
    c_cover("주말 서울 아침 -12도 🥶", "집에서 데워", "겨울 간식", "BEST3", [HOB, HOT, FISH]),
    c_prod(1, K[HOB], HOB, "삼립호빵<br>3봉 세트", ["정통단팥·야채·피자 한 봉씩", "전자레인지에 데우면 끝", "골라 먹는 재미"],
           ["💰 1만원대", "🚚 무료배송"]),
    c_prod(2, K[HOT], HOT, "얇은피<br>왕호떡", ["얇은 피 수제 호떡 (냉동)", "프라이팬·에어프라이어로", "길거리 호떡 집에서"],
           ["💰 9천원대", "🚀 로켓배송"]),
    c_prod(3, K[FISH], FISH, "미니붕어빵<br>단팥 1kg", ["한입 크기 미니 붕어빵 (냉동)", "에어프라이어에 바삭하게", "1kg 넉넉하게 쟁여두기"],
           ["💰 1만원대", "🚚 무료배송"]),
    c_howto(f"{K[HOB]} · {K[HOT]} · {K[FISH]}"),
], {
    "title": "집에서 데워 먹는 겨울 간식 BEST3",
    "caption": f"""{DISC}

이번 주말 집콕하는 친구한테 보내주세요 🐟 집에서 데워 먹는 겨울 간식 BEST3

❤️구매 방법❤️
프로필 링크 클릭 → 품번 검색

1. {N_HOB} 💛 품번 {K[HOB]}
정통단팥·야채·피자 호빵 한 봉씩. 전자레인지에 데우기만. 무료배송.

2. {N_HOT} 💛 품번 {K[HOT]}
얇은 피 수제 왕호떡(냉동). 프라이팬에 데워 길거리 호떡 그대로. 로켓배송.

3. {N_FISH} 💛 품번 {K[FISH]}
한입 크기 단팥 미니붕어빵 1kg(냉동). 에어프라이어에 바삭하게. 무료배송.

✔ 26일(토) 서울 아침 -12도, 27일(일) -11도
✔ 삼립호빵 온라인 매출 31%↑, 소형 붕어빵 거래액 77%↑ — 겨울 간식은 집에서

※ 세계일보(12/9 · 12/23) — 기상청·삼립·컬리
※ {NOTE}

#광고 #쿠팡추천템 #겨울간식 #호빵 #붕어빵""",
    "products": [prod(1, HOB, N_HOB, "C"), prod(2, HOT, N_HOT, "C"), prod(3, FISH, N_FISH, "C")],
})

write(DATE, "C2", [
    c_cover("귤값 1년 전보다 17.4%↓", "값 내린", "겨울 과일", "BEST3", [TAN, APL, HAL]),
    c_prod(1, K[TAN], TAN, "제주 감귤<br>로얄과 5kg", ["고당도 제주 감귤", "로얄과 5kg 박스", "까먹기 좋은 겨울 간식"],
           ["💰 1만원대", "🚚 무료배송"]),
    c_prod(2, K[APL], APL, "부사<br>못난이사과 5kg", ["고당도 부사 가정용", "모양 대신 가격을 챙긴 못난이", "아침 사과 한 알"],
           ["💰 2만원대", "🚚 무료배송"]),
    c_prod(3, K[HAL], HAL, "제주<br>한라봉 2kg", ["고당도 제주 한라봉", "2kg 맛보기 박스", "새콤달콤 겨울 제철"],
           ["💰 1만원대", "🚚 무료배송"]),
    c_howto(f"{K[TAN]} · {K[APL]} · {K[HAL]}"),
], {
    "title": "값 내린 겨울 과일 BEST3",
    "caption": f"""{DISC}

과일 좋아하는 친구한테 보내주세요 🍊 값 내린 겨울 과일 BEST3

❤️구매 방법❤️
프로필 링크 클릭 → 품번 검색

1. {N_TAN} 💛 품번 {K[TAN]}
고당도 제주 감귤 로얄과 5kg 박스. 무료배송.

2. {N_APL} 💛 품번 {K[APL]}
고당도 부사 가정용 못난이사과 5kg. 무료배송.

3. {N_HAL} 💛 품번 {K[HAL]}
고당도 제주 한라봉 2kg. 무료배송.

✔ 노지감귤 10개 3,577원, 1년 전보다 17.4% 저렴 (aT 12/7 기준)
✔ 사과 생산량 10.8%↑, 후지 10개 값 1년 전보다 21.0%↓ (11/3 기준)

※ 뉴스1(12/9) · SBS Biz(11/5)
※ {NOTE}

#광고 #쿠팡추천템 #겨울과일 #귤 #제철과일""",
    "products": [prod(1, TAN, N_TAN, "C"), prod(2, APL, N_APL, "C"), prod(3, HAL, N_HAL, "C")],
}, reel={"style": "C", "scenes": [
    {"type": "hook", "tag": "BEST 3", "title": "값 내린<br><em>겨울 과일</em>", "sub": "귤값 1년 전보다 17.4%↓ (aT 12/7)",
     "pids": [TAN, APL, HAL]},
    {"type": "prod", "pid": TAN, "name": "제주 감귤 5kg", "point": "고당도 로얄과 한 박스", "meta": "1만원대 · 무료배송"},
    {"type": "prod", "pid": APL, "name": "부사 못난이사과 5kg", "point": "모양 대신 가격 챙긴 가정용", "meta": "2만원대 · 무료배송"},
    {"type": "prod", "pid": HAL, "name": "제주 한라봉 2kg", "point": "새콤달콤 겨울 제철", "meta": "1만원대 · 무료배송"},
    {"type": "cta", "title": "마음에 든<br><em>번호</em> 저장!", "pids": [TAN, APL, HAL]},
]})
print("ok", K)
