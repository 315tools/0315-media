"""2026-12-24(목, 생활용품의 날) 게시물 6개 → docs/posts/2026-12-24/{A,B,C,A2,B2,C2}
점심: 성탄절 연휴 북극한파, 토요일 서울 아침 영하 12도 → 외풍 막는 한파 대비 생활용품
퇴근길(릴스): 호텔 연말 뷔페 4인 최대 94만원, '홈파티' 검색 2.7배 → 이브 홈파티 생활용품
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from templates import (A_CSS, AD, B_CSS, C_CSS, DISC, ROOT, a_slide, c_foot, c_prod, code_for, img, page, write)  # noqa: E402,F401

DATE = "2026-12-24"
DL = "2026.12.24 (목)"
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


CUR, GAP, BLK = "9738899241", "9614787060", "9181900035"
WINE, NAP, CDL = "9691201253", "8413008937", "7523204854"
N_CUR = "일상조각 외풍차단 벨크로 방풍비닐 자석 현관 자동닫힘"
N_GAP = "마켓플랜 소프트 쿠션 더블유 문틈 틈새막이"
N_BLK = "엠엔피 플리스 극세사 입는 담요 똑딱이 망토"
N_WINE = "생활센스 홈파티 일회용 플라스틱 와인잔(국내생산) 8개 240ml"
N_NAP = "크리스마스 냅킨 20매 세트"
N_CDL = "코멧 원형 LED 티라이트 캔들 전자초 24p"
K = {p: code_for(p) for p in (CUR, GAP, BLK, WINE, NAP, CDL)}

# ═════════ A · 점심 12:00 — 성탄절 연휴 북극한파 ═════════
SRC1 = "출처: bnt뉴스(12/24) · 이데일리(12/24) — 기상청"
n = 5
a1 = [
    a_slide(1, n, """<div class="tag">생활 · 날씨</div>
<h1>성탄절 연휴<br><span class="hl">북극한파 온다</span></h1>
<p class="lead">토요일 서울 아침 영하 12도<br>올겨울 들어 가장 추운 아침</p>""", SRC1, DL),
    a_slide(2, n, """<h2>성탄절 <span class="hl">25일(금)</span></h2>
<div class="fig"><div><small>전국 아침</small><strong>-4~6도</strong></div><div><small>전국 낮</small><strong>1~11도</strong></div></div>
<div class="box">오후부터 찬 공기 내려와 <b class="hl">기온 뚝</b><br>서해안 일부엔 눈 예보<br>서울·수도권은 눈 예보 없음</div>""", SRC1, DL),
    a_slide(3, n, """<h2>토요일 <span class="hl">26일 아침</span></h2>
<div class="fig"><div><small>서울 아침</small><strong>-12도</strong></div><div><small>서울 체감</small><strong>-18도</strong></div></div>
<div class="box">전국 아침 <b class="hl">-16~-4도</b>, 낮 -8~1도<br>수도권 일부 체감 <b class="hl">-22도</b>까지<br>27일(일)도 아침 -16~-5도</div>""", SRC1, DL),
    a_slide(4, n, """<h2>기상청 <span class="hl">당부</span></h2>
<ul class="chk"><li>급격한 기온 변화에 <span class="hl">건강 관리</span></li><li>수도·보일러 등<br><span class="hl">시설물 동파</span> 주의</li><li>빙판길·도로 살얼음 조심</li><li>창문·현관 <span class="hl">외풍</span>부터 막아두기</li></ul>""", SRC1, DL),
    a_slide(5, n, f"""<h2>외풍 막는 <span class="hl">한파템</span></h2>
<ol class="prod"><li><b>1</b><img src="{img(CUR)}"><div>자석 방풍비닐<span>품번 {K[CUR]} · 현관 바람막이</span></div></li>
<li><b>2</b><img src="{img(GAP)}"><div>문틈 틈새막이<span>품번 {K[GAP]} · 문 아래 쿠션</span></div></li>
<li><b>3</b><img src="{img(BLK)}"><div>입는 극세사 담요<span>품번 {K[BLK]} · 똑딱이 망토</span></div></li></ol>
<p class="lead" style="font-size:36px">🔗 프로필 링크 → 품번 검색</p>""", "", DL),
]
write(DATE, "A", a1, {
    "title": "성탄절 연휴 북극한파, 토요일 서울 아침 영하 12도",
    "caption": f"""{DISC}

주말 약속 있는 친구한테 꼭 보내주세요 🥶 [생활뉴스] 성탄절 연휴 북극한파

· 25일(금) 전국 아침 -4~6도, 낮 1~11도 — 오후부터 기온 뚝, 서울·수도권은 눈 예보 없음
· 26일(토) 서울 아침 -12도로 올겨울 가장 추운 아침, 체감 -18도 안팎 / 수도권 일부 체감 -22도까지
· 26일 전국 아침 -16~-4도, 낮 -8~1도 / 27일(일) 아침 -16~-5도, 낮 -4~3도
· 기상청: 건강 관리, 시설물 동파, 빙판길·도로 살얼음 각별히 유의

✔ 외출 전 수도·보일러 점검, 현관·문틈 외풍부터 막기

🔗 외풍 막는 한파템: 품번 {K[CUR]} · {K[GAP]} · {K[BLK]} → 프로필 링크에서 번호 검색

출처: bnt뉴스(2026.12.24) · 이데일리(2026.12.24) — 기상청

#광고 #생활뉴스 #한파 #크리스마스날씨 #외풍차단""",
    "products": [prod(1, CUR, N_CUR, "A"), prod(2, GAP, N_GAP, "A"), prod(3, BLK, N_BLK, "A")],
})

# ═════════ A2 · 퇴근길 18:00 — 호텔 뷔페 대신 홈파티 (릴스) ═════════
SRC2 = "출처: SBS Biz(12/4) — 각 호텔 · 네이버 데이터랩"
SRC2B = "출처: 비바100(12/16) · SBS Biz(12/4)"
n = 5
a2 = [
    a_slide(1, n, """<div class="tag">생활 · 소비</div>
<h1>호텔 연말 뷔페<br><span class="hl">4명이면 최대 94만원</span></h1>
<p class="lead">외식 대신 '홈파티'<br>올해 이브는 우리 집에서</p>""", SRC2, DL),
    a_slide(2, n, """<h2>호텔 뷔페 <span class="hl">1인 가격</span></h2>
<div class="fig"><div><small>웨스틴 조선 아리아</small><strong>23만원</strong></div><div><small>작년보다</small><strong>+12.2%</strong></div></div>
<div class="box">조선팰리스 콘스탄스 <b class="hl">+9.3%</b><br>신라 더 파크뷰·롯데 라세느 +4.4%<br>모두 1인 23만원대 (연말 디너)</div>""", SRC2, DL),
    a_slide(3, n, """<h2>'홈파티' <span class="hl">검색량</span></h2>
<div class="fig"><div><small>11월 넷째 주</small><strong>2.7배</strong></div><div><small>'크리스마스케이크'</small><strong>약 20배</strong></div></div>
<div class="box">10월 평균과 비교한 검색 지수<br>작년 12월 '홈파티' 검색은<br><b class="hl">11월의 약 3배</b></div>""", SRC2, DL),
    a_slide(4, n, """<h2>올해 <span class="hl">크리스마스 케이크</span></h2>
<ul class="chk"><li>호텔 케이크 최고 <span class="hl">60만원</span></li><li>편의점 미니 케이크는<br><span class="hl">4천원대</span>부터</li><li>와인 할인 최대 50~72%<br>(편의점 행사)</li></ul>""", SRC2B, DL),
    a_slide(5, n, f"""<h2>만원대로 <span class="hl">이브 홈파티</span></h2>
<ol class="prod"><li><b>1</b><img src="{img(WINE)}"><div>플라스틱 와인잔 8개<span>품번 {K[WINE]} · 240ml 국내생산</span></div></li>
<li><b>2</b><img src="{img(NAP)}"><div>크리스마스 냅킨<span>품번 {K[NAP]} · 20매 세트</span></div></li>
<li><b>3</b><img src="{img(CDL)}"><div>LED 티라이트 캔들<span>품번 {K[CDL]} · 불 없는 촛불 24p</span></div></li></ol>
<p class="lead" style="font-size:36px">🔗 프로필 링크 → 품번 검색</p>""", "", DL),
]
write(DATE, "A2", a2, {
    "title": "호텔 연말 뷔페 4인 최대 94만원, 올해는 홈파티",
    "caption": f"""{DISC}

오늘 밤 같이 있을 사람한테 보내세요 🎄 [생활뉴스] 호텔 뷔페 4명이면 최대 94만원, 올해는 우리 집에서

· 호텔 연말 뷔페 디너 성인 4명 최대 94만원 — 웨스틴 조선 서울 아리아 20만5천원→23만원(+12.2%), 조선팰리스 콘스탄스 +9.3%, 신라 더 파크뷰·롯데 라세느 +4.4%
· 네이버 데이터랩: '홈파티' 검색 지수 11월 넷째 주가 10월 평균의 2.7배, '크리스마스케이크'는 약 20배
· 작년 12월 '홈파티' 하루 평균 검색 지수는 11월의 약 3배
· 호텔 크리스마스 케이크 최고 60만원, 편의점 미니 케이크는 4천원대부터

✔ 촛불 대신 LED 캔들로 불꽃 없이 분위기만

🔗 이브 홈파티템: 품번 {K[WINE]} · {K[NAP]} · {K[CDL]} → 프로필 링크에서 번호 검색

출처: SBS Biz(2026.12.4) · 비바100(2026.12.16)

#광고 #생활뉴스 #홈파티 #크리스마스이브 #연말파티""",
    "products": [prod(1, WINE, N_WINE, "A"), prod(2, NAP, N_NAP, "A"), prod(3, CDL, N_CDL, "A")],
}, reel={"style": "A", "scenes": [
    {"type": "hook", "tag": "생활뉴스", "title": "호텔 뷔페<br>4명이면<br><em>94만원</em>", "sub": "(최대 기준) 오늘 밤 어디서 보내요?"},
    {"type": "fact", "label": "호텔 연말 뷔페 1인", "value": "23만원", "note": "웨스틴 조선, 작년보다 12.2%↑",
     "src": "SBS Biz 12/4 · 각 호텔 가격"},
    {"type": "fact", "label": "'홈파티' 검색량", "value": "2.7배", "note": "11월 넷째 주, 10월 평균보다",
     "src": "SBS Biz 12/4 · 네이버 데이터랩"},
    {"type": "fact", "label": "호텔 크리스마스 케이크 최고가", "value": "60만원", "note": "편의점 미니 케이크는 4천원대",
     "src": "비바100 12/16 · SBS Biz 12/4"},
    {"type": "cta", "title": "만원대로<br><em>우리 집 파티</em>", "pids": [WINE, NAP, CDL]},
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


write(DATE, "B", [poll("토요일 서울 아침 -12도 🥶<br>나의 한파 대처법은?", "체감 -18도 안팎 · bnt뉴스(기상청) 12/24",
                       [("주말 내내 이불 밖은 위험", "약속 다 미루기"), ("내복부터 패딩까지 풀장착", "양말 두 겹"),
                        ("보일러 최대로 돌리기", "가스비는 다음 달의 나에게"), ("현관 바람부터 막기", f"방풍비닐 · 품번 {K[CUR]}")], CUR)], {
    "title": "토요일 서울 영하 12도, 나의 한파 대처법 투표",
    "caption": f"""{DISC}

이불 밖 못 나오는 친구 태그 🥶 토요일 서울 아침 -12도, 나의 한파 대처법은?
댓글에 번호로 투표해주세요!

1️⃣ 주말 내내 이불 밖은 위험
2️⃣ 내복부터 패딩까지 풀장착
3️⃣ 보일러 최대로 돌리기
4️⃣ 현관 바람부터 막기

※ 26일(토) 서울 아침 -12도, 체감 -18도 안팎 / 수도권 일부 체감 -22도 (bnt뉴스·이데일리 12/24, 기상청)

🔗 4번 자석 방풍비닐 품번 {K[CUR]} → 프로필 링크에서 번호 검색

#광고 #투표 #공감 #한파 #외풍차단""",
    "products": [prod(1, CUR, N_CUR, "B")],
})

write(DATE, "B2", [poll("크리스마스 이브 🎄<br>오늘 밤 나는?", "'홈파티' 검색 10월보다 2.7배 · SBS Biz(네이버 데이터랩)",
                        [("밖에서 외식", "예약 성공한 승자"), ("치킨 시켜 집콕", "이게 진짜 크리스마스"),
                         ("평소처럼 야근·잠", "목요일은 목요일"), ("캔들 켜고 홈파티", f"LED 캔들 · 품번 {K[CDL]}")], CDL)], {
    "title": "크리스마스 이브, 오늘 밤 나는? 투표",
    "caption": f"""{DISC}

오늘 밤 같이 노는 친구 태그 🎄 크리스마스 이브, 오늘 밤 나는?
댓글에 번호로 투표해주세요!

1️⃣ 밖에서 외식
2️⃣ 치킨 시켜 집콕
3️⃣ 평소처럼 야근·잠
4️⃣ 캔들 켜고 홈파티

※ '홈파티' 검색 지수 11월 넷째 주가 10월 평균의 2.7배 / 호텔 연말 뷔페 성인 4명 최대 94만원 (SBS Biz 12/4)

🔗 4번 LED 티라이트 캔들 품번 {K[CDL]} → 프로필 링크에서 번호 검색

#광고 #투표 #공감 #크리스마스이브 #홈파티""",
    "products": [prod(1, CDL, N_CDL, "B")],
}, reel={"style": "B", "scenes": [
    {"type": "hook", "tag": "오늘의 투표", "title": "이브 밤<br><em>뭐 해요?</em>", "sub": "솔직하게 번호만 골라주세요"},
    {"type": "poll", "title": "오늘 밤 나는?", "options": ["밖에서 외식", "치킨 시켜 집콕", "평소처럼 야근·잠", "캔들 켜고 홈파티"], "pid": CDL},
    {"type": "fact", "label": "올해 '홈파티' 검색", "value": "2.7배", "note": "10월보다 늘었어요", "src": "SBS Biz 12/4 · 네이버 데이터랩"},
    {"type": "cta", "title": "4번 고른 분은<br><em>불 없는 촛불</em>", "pids": [CDL]},
]})

# ═════════ C · 상품소개 ═════════
NOTE = "12/24 쿠팡 검색 기준 · 가격은 바뀔 수 있어요"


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
    c_cover("토요일 서울 아침 -12도 🥶", "외풍 막는", "한파 대비", "BEST3", [CUR, GAP, BLK]),
    c_prod(1, K[CUR], CUR, "자석<br>방풍비닐", ["현관·방문 외풍 차단", "벨크로 고정 · 자석 자동닫힘", "투명 비닐이라 답답하지 않게"],
           ["💰 1만원대", "🚀 로켓배송"]),
    c_prod(2, K[GAP], GAP, "문틈<br>틈새막이", ["문 아래 틈 바람 막는 쿠션", "끼우기만 하는 W형", "현관·베란다 문에"],
           ["💰 7천원대", "🚀 로켓배송"]),
    c_prod(3, K[BLK], BLK, "입는<br>극세사 담요", ["플리스 극세사 망토형", "똑딱이로 어깨에 고정", "집·사무실 무릎담요 겸용"],
           ["💰 1만원대", "🚀 로켓배송"]),
    c_howto(f"{K[CUR]} · {K[GAP]} · {K[BLK]}"),
], {
    "title": "외풍 막는 한파 대비 BEST3",
    "caption": f"""{DISC}

자취하는 친구한테 보내주세요 🥶 토요일 서울 아침 -12도, 외풍 막는 한파 대비 BEST3

❤️구매 방법❤️
프로필 링크 클릭 → 품번 검색

1. {N_CUR} 💛 품번 {K[CUR]}
현관·방문에 다는 투명 방풍비닐. 벨크로 고정, 자석으로 자동 닫힘. 로켓배송.

2. {N_GAP} 💛 품번 {K[GAP]}
문 아래 틈으로 들어오는 바람을 막는 쿠션형 틈새막이. 로켓배송.

3. {N_BLK} 💛 품번 {K[BLK]}
똑딱이로 어깨에 고정하는 망토형 극세사 담요. 로켓배송.

✔ 26일(토) 서울 아침 -12도, 체감 -18도 안팎 — 올겨울 가장 추운 아침
✔ 기상청: 시설물 동파·빙판길 각별히 유의

※ 날씨: bnt뉴스·이데일리(12/24) — 기상청
※ {NOTE}

#광고 #쿠팡추천템 #생활용품 #한파대비 #외풍차단""",
    "products": [prod(1, CUR, N_CUR, "C"), prod(2, GAP, N_GAP, "C"), prod(3, BLK, N_BLK, "C")],
})

write(DATE, "C2", [
    c_cover("호텔 뷔페 4명이면 최대 94만원", "만원대로", "이브 홈파티", "BEST3", [WINE, NAP, CDL]),
    c_prod(1, K[WINE], WINE, "플라스틱<br>와인잔 8개", ["240ml 일회용 와인잔", "국내생산 · 깨질 걱정 없이", "손님 많은 날 설거지 줄이기"],
           ["💰 8천원대", "🚚 무료배송"]),
    c_prod(2, K[NAP], NAP, "크리스마스<br>냅킨 20매", ["식탁에 깔면 바로 파티 분위기", "접시 밑·컵 받침으로도", "20매 세트"],
           ["💰 3천원대"]),
    c_prod(3, K[CDL], CDL, "LED<br>티라이트 캔들", ["불 없는 전자초 24개", "불꽃 없이 은은한 LED 불빛", "식탁·창가 무드 조명"],
           ["💰 4천원대", "🚀 로켓배송"]),
    c_howto(f"{K[WINE]} · {K[NAP]} · {K[CDL]}"),
], {
    "title": "만원대로 이브 홈파티 BEST3",
    "caption": f"""{DISC}

오늘 밤 집에 모이는 친구들한테 보내세요 🎄 만원대로 이브 홈파티 BEST3

❤️구매 방법❤️
프로필 링크 클릭 → 품번 검색

1. {N_WINE} 💛 품번 {K[WINE]}
240ml 일회용 플라스틱 와인잔 8개, 국내생산. 무료배송.

2. {N_NAP} 💛 품번 {K[NAP]}
식탁에 깔기만 하면 되는 크리스마스 종이 냅킨 20매.

3. {N_CDL} 💛 품번 {K[CDL]}
불 없는 LED 티라이트 전자초 24개. 로켓배송.

✔ 호텔 연말 뷔페 성인 4명 최대 94만원 — 웨스틴 조선 아리아 1인 23만원(+12.2%)
✔ '홈파티' 검색 지수 11월 넷째 주가 10월 평균의 2.7배

※ SBS Biz(12/4) — 각 호텔·네이버 데이터랩
※ {NOTE}

#광고 #쿠팡추천템 #생활용품 #홈파티 #크리스마스이브""",
    "products": [prod(1, WINE, N_WINE, "C"), prod(2, NAP, N_NAP, "C"), prod(3, CDL, N_CDL, "C")],
}, reel={"style": "C", "scenes": [
    {"type": "hook", "tag": "BEST 3", "title": "이브 홈파티<br><em>만원대로 끝</em>", "sub": "셋 다 합쳐 2만원이 안 돼요(12/24 기준)",
     "pids": [WINE, NAP, CDL]},
    {"type": "prod", "pid": WINE, "name": "플라스틱 와인잔 8개", "point": "깨질 걱정 없는 240ml", "meta": "8천원대 · 무료배송"},
    {"type": "prod", "pid": NAP, "name": "크리스마스 냅킨", "point": "깔기만 하면 파티 식탁", "meta": "3천원대 · 20매"},
    {"type": "prod", "pid": CDL, "name": "LED 티라이트 캔들", "point": "불 없는 촛불 24개", "meta": "4천원대 · 로켓배송"},
    {"type": "cta", "title": "마음에 든<br><em>번호</em> 저장!", "pids": [WINE, NAP, CDL]},
]})
print("ok", K)
