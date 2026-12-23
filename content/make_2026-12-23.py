"""2026-12-23(수, 특이한 상품의 날) 게시물 6개 → docs/posts/2026-12-23/{A,B,C,A2,B2,C2}
점심: 내일 크리스마스 이브, 올해도 화이트 크리스마스 없다 · 성탄절 오후부터 기온 뚝 → 집에서 만드는 화이트 크리스마스 특이템 / 퇴근길: 크리스마스 선물 20대 3명 중 1명 '나한테' · 받고 싶은 선물 3위 직접 만든 선물 → 사진으로 만드는 선물 특이템
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from templates import (A_CSS, AD, B_CSS, C_CSS, DISC, ROOT, a_slide, c_foot, c_prod, img, page, write)  # noqa: E402,F401

DATE = "2026-12-23"
DL = "2026.12.23 (수)"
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




PROJ, SNOW, STK = "8423358775", "8402810577", "9237147281"
PRT, ALB, CLIP = "8707405987", "9556706718", "9750356822"
N_PROJ = "눈 내리는 밤 눈꽃 프로젝터 조명 USB 타입"
N_SNOW = "디어플레이스 스노우 파우더 100g + 스푼 세트"
N_STK = "이지유 겨울 정전기 창문 스티커 4장세트 (눈꽃)"
N_PRT = "라벨터치 미니츄 흑백 포토&라벨프린터"
N_ALB = "블랙 앨범 다꾸 DIY 사진첩 꾸미기 세트 20매"
N_CLIP = "모네비아르 LED 대형 포토걸이집게 3M 20구"

# ═════════ A · 점심 12:00 — 내일 이브, 화이트 크리스마스 없다 ═════════
SRC1 = "출처: 국제뉴스(12/23) · 경향신문(12/21) — 기상청"
SRC1B = "출처: 경향신문(12/21) — 기상청 1991~2025 서울 관측"
n = 5
a1 = [
    a_slide(1, n, """<div class="tag">생활 · 날씨</div>
<h1>내일 크리스마스 이브<br><span class="hl">올해도 눈 소식 없다</span></h1>
<p class="lead">성탄절 오후부터 기온 뚝<br>주말 서울 아침 영하 10도까지</p>""", SRC1, DL),
    a_slide(2, n, """<h2>이브 <span class="hl">서울 날씨</span></h2>
<div class="fig"><div><small>24일 아침</small><strong>0도</strong></div><div><small>24일 낮</small><strong>5도</strong></div></div>
<div class="box">전국 아침 <b class="hl">-4~3도</b>, 낮 5~12도<br>밤부터 차차 흐려지지만<br>눈 보기는 어렵다는 예보</div>""", SRC1, DL),
    a_slide(3, n, """<h2>성탄절 지나 <span class="hl">한파</span></h2>
<div class="fig"><div><small>26일(토) 서울 아침</small><strong>-8도</strong></div><div><small>27일(일) 서울 아침</small><strong>-10도</strong></div></div>
<div class="box">25일 오후부터 <b class="hl">찬 북서풍</b><br>26일 아침 하루 새 8~10도 뚝<br>강원 내륙·산지 영하 15도 안팎</div>""", SRC1, DL),
    a_slide(4, n, """<h2>서울에 눈 온 <span class="hl">크리스마스</span></h2>
<div class="fig"><div><small>성탄절 (35년 중)</small><strong>11번</strong></div><div><small>이브 (35년 중)</small><strong>9번</strong></div></div>
<div class="box">이브·성탄절 둘 다 눈 온 해는 <b class="hl">6번</b><br>관측만 됐을 뿐 쌓인 건 아닐 수도<br>올해는 <b class="hl">집에서</b> 화이트 크리스마스</div>""", SRC1B, DL),
    a_slide(5, n, f"""<h2>집에서 <span class="hl">화이트 크리스마스</span></h2>
<ol class="prod"><li><b>1</b><img src="{img(PROJ)}"><div>눈꽃 프로젝터 조명<span>벽에 눈꽃을 비추는 조명</span></div></li>
<li><b>2</b><img src="{img(SNOW)}"><div>디어플레이스 스노우 파우더<span>눈놀이·장식용 인공눈</span></div></li>
<li><b>3</b><img src="{img(STK)}"><div>정전기 눈꽃 창문 스티커<span>비접착 · 4장 세트</span></div></li></ol>
<p class="lead" style="font-size:36px">🔗 프로필 링크 → 12/23 점심 ①~③</p>""", "", DL),
]
write(DATE, "A", a1, {
    "title": "내일 크리스마스 이브, 올해도 눈 소식 없다",
    "slot": 1,
    "caption": f"""{DISC}

[생활뉴스] 내일 크리스마스 이브 🎄 올해도 화이트 크리스마스는 없을 듯

· 24일(목) 서울 아침 0도, 낮 5도 / 전국 아침 -4~3도, 낮 5~12도 — 밤부터 차차 흐려지지만 눈 보기는 어려움
· 25일(금) 대체로 맑다가 오후부터 찬 북서풍, 기온 큰 폭으로 떨어짐
· 26일(토) 아침 전날보다 8~10도 하락, 서울 -8도 / 27일(일) 서울 -10도, 강원 내륙·산지 영하 15도 안팎
· 1991~2025년 서울에서 성탄절 눈 관측 11번, 이브 9번, 둘 다 6번 (관측 기준, 쌓인 눈은 아닐 수 있음)

✔ 성탄절 저녁 외출하면 귀가길 추위 대비
✔ 주말 한파 전에 수도·보일러 한 번 점검

🔗 집에서 화이트 크리스마스 ①~③은 프로필 링크에 있어요
🛒 더 많은 특이템은 @0315_pick

출처: 국제뉴스(2026.12.23) — 기상청 / 경향신문(2026.12.21) — 기상청

#광고 #생활뉴스 #크리스마스이브 #크리스마스날씨 #화이트크리스마스 #눈꽃프로젝터 #겨울특이템""",
    "products": [prod(1, PROJ, N_PROJ, "A"), prod(2, SNOW, N_SNOW, "A"), prod(3, STK, N_STK, "A")],
})

# ═════════ A2 · 퇴근길 18:00 — 크리스마스 선물, 20대 3명 중 1명 '나한테' ═════════
SRC2 = "출처: 위키트리(12/21) — 코리아데이터월드 조사"
SRC2B = "출처: 아시아경제(12/22) — 엔라이즈(위피) 2030 조사"
n = 5
a2 = [
    a_slide(1, n, """<div class="tag">생활 · 소비</div>
<h1>크리스마스 선물<br><span class="hl">20대 3명 중 1명 '나한테'</span></h1>
<p class="lead">가족 다음은 나 자신<br>올해 선물 트렌드는 셀프 기프팅</p>""", SRC2, DL),
    a_slide(2, n, """<h2>선물 <span class="hl">누구에게?</span></h2>
<div class="fig"><div><small>가족·친척</small><strong>42.9%</strong></div><div><small>나 자신</small><strong>20.9%</strong></div></div>
<div class="box">20대는 본인 <b class="hl">31.9%</b>, 가족 32.1%<br>차이는 단 0.2%p<br>선물 살 계획 있다 61.8%</div>""", SRC2, DL),
    a_slide(3, n, """<h2>선물 <span class="hl">예산</span></h2>
<div class="fig"><div><small>평균 예산</small><strong>16.2만원</strong></div><div><small>5만원 이하</small><strong>29.7%</strong></div></div>
<div class="box">5만원 초과~10만원 이하 27.2%<br><b class="hl">10만원 이하가 56.9%</b><br>전국 만 19~69세 700명 조사</div>""", SRC2, DL),
    a_slide(4, n, """<h2>받고 싶은 <span class="hl">선물</span> (2030)</h2>
<ul class="chk"><li>옷·신발·가방 <span class="hl">23.1%</span></li><li>향수·뷰티 <span class="hl">19.5%</span></li><li>손편지·사진 앨범 같은<br><span class="hl">직접 만든 선물 17.6%</span></li><li>받기 싫은 선물 1위는 <span class="hl">현금</span></li></ul>""", SRC2B, DL),
    a_slide(5, n, f"""<h2>사진으로 <span class="hl">만드는 선물</span></h2>
<ol class="prod"><li><b>1</b><img src="{img(PRT)}"><div>미니츄 포토&라벨프린터<span>폰 사진을 흑백으로 출력</span></div></li>
<li><b>2</b><img src="{img(ALB)}"><div>블랙 앨범 DIY 사진첩<span>다꾸 세트 · 20매</span></div></li>
<li><b>3</b><img src="{img(CLIP)}"><div>LED 포토걸이집게<span>3M · 20구 사진 전구</span></div></li></ol>
<p class="lead" style="font-size:36px">🔗 프로필 링크 → 12/23 저녁 ①~③</p>""", "", DL),
]
write(DATE, "A2", a2, {
    "title": "크리스마스 선물, 20대 3명 중 1명은 '나한테'",
    "slot": 2,
    "caption": f"""{DISC}

[생활뉴스] 크리스마스 선물, 20대 3명 중 1명은 '나한테' 🎁

· 코리아데이터월드 조사(전국 만 19~69세 700명): 크리스마스 선물 살 계획 61.8%
· 선물 받을 사람(복수응답) 가족·친척 42.9%, 본인 20.9% — 20대는 본인 31.9%로 가족(32.1%)과 0.2%p 차
· 평균 선물 예산 16만2473원, 5만원 이하 29.7%, 5만원 초과~10만원 이하 27.2%
· 2030 521명 조사(엔라이즈): 받고 싶은 선물 패션 23.1%, 향수·뷰티 19.5%, 손편지·사진 앨범 등 직접 만든 선물 17.6% / 받기 싫은 선물 1위 현금 20.8%

✔ 예산이 적다면 사진 한 장으로 만드는 선물도 방법
✔ 고생한 나에게 주는 셀프 선물도 OK

🔗 사진으로 만드는 선물 ①~③은 프로필 링크에 있어요
🛒 더 많은 특이템은 @0315_pick

출처: 위키트리(2026.12.21) — 코리아데이터월드 / 아시아경제(2026.12.22) — 엔라이즈(위피)

#광고 #생활뉴스 #크리스마스선물 #셀프선물 #포토프린터 #사진선물 #특이한선물""",
    "products": [prod(1, PRT, N_PRT, "A"), prod(2, ALB, N_ALB, "A"), prod(3, CLIP, N_CLIP, "A")],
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


write(DATE, "B", [poll("이브에 눈 소식 없대 ❄️<br>나의 화이트 크리스마스는?", "서울 24일 아침 0도·낮 5도 · 국제뉴스(기상청)",
                       [("그래도 눈 온다고 믿음", "35년 중 이브 눈 9번"), ("캐롤 틀고 집콕", "밖은 춥고 안은 따뜻"),
                        ("크리스마스? 그냥 출근", "목요일은 목요일"), ("방 안에 눈 내리게 하기", "눈꽃 프로젝터 조명")], PROJ)], {
    "title": "이브 눈 소식 없대, 나의 화이트 크리스마스 투표",
    "slot": 1,
    "caption": f"""{DISC}

📊 이브에 눈 소식 없대 ❄️ 나의 화이트 크리스마스는?
댓글에 번호로 투표해주세요!

1️⃣ 그래도 눈 온다고 믿음
2️⃣ 캐롤 틀고 집콕
3️⃣ 크리스마스? 그냥 출근
4️⃣ 방 안에 눈 내리게 하기

※ 24일 서울 아침 0도·낮 5도, 눈 보기 어렵다는 예보 (국제뉴스 12/23·경향신문 12/21, 기상청) / 1991~2025년 서울 이브 눈 관측 9번

🔗 4번 눈꽃 프로젝터 조명 링크는 프로필에
👥 눈 오면 연락하자던 친구 태그

#광고 #투표 #공감 #크리스마스이브 #화이트크리스마스 #눈꽃프로젝터""",
    "products": [prod(1, PROJ, N_PROJ, "B")],
})

write(DATE, "B2", [poll("크리스마스 선물 🎁<br>올해 나는?", "20대 31.9%는 '나한테' 선물 · 위키트리(코리아데이터월드)",
                        [("가족 선물 챙기기", "1위는 가족·친척"), ("고생한 나한테 셀프 선물", "올해 수고했어"),
                         ("선물 없이 케이크만", "케이크면 충분"), ("사진 뽑아 직접 만든 선물", "미니 포토프린터")], PRT)], {
    "title": "크리스마스 선물, 올해 나는 투표",
    "slot": 2,
    "caption": f"""{DISC}

📊 크리스마스 선물 🎁 올해 나는?
댓글에 번호로 투표해주세요!

1️⃣ 가족 선물 챙기기
2️⃣ 고생한 나한테 셀프 선물
3️⃣ 선물 없이 케이크만
4️⃣ 사진 뽑아 직접 만든 선물

※ 선물 받을 사람 가족·친척 42.9%, 본인 20.9% — 20대는 본인 31.9% (위키트리 12/21, 코리아데이터월드 700명 조사)

🔗 4번 미니츄 포토&라벨프린터 링크는 프로필에
👥 셀프 선물 장인 친구 태그

#광고 #투표 #공감 #크리스마스선물 #셀프선물 #포토프린터""",
    "products": [prod(1, PRT, N_PRT, "B")],
})

# ═════════ C · 상품소개 ═════════
NOTE = "12/23 쿠팡 검색 기준 · 가격은 바뀔 수 있어요"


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
    c_cover("이브에 눈 소식 없대 ❄️", "집에서 만드는", "화이트 성탄", "BEST3", [PROJ, SNOW, STK]),
    c_prod(1, "0370", PROJ, "눈꽃<br>프로젝터 조명", ["벽에 눈꽃을 비추는 조명", "USB 전원 연결", "거실·침실 크리스마스 무드"],
           ["💰 1만원대", "🔌 USB 타입"]),
    c_prod(2, "0371", SNOW, "디어플레이스<br>스노우 파우더", ["눈놀이·장식용 인공눈 가루", "100g + 계량 스푼", "14세 이상 · 먹지 않기"],
           ["💰 6천원대", "🚀 로켓배송"]),
    c_prod(3, "0372", STK, "정전기<br>눈꽃 창문 스티커", ["풀 없이 붙는 정전기 시트", "겨울 눈꽃 디자인", "4장 세트 · 창문 데코"],
           ["💰 1만원대", "🚀 로켓배송"]),
    c_howto("0370~0372"),
], {
    "title": "집에서 만드는 화이트 크리스마스 BEST3",
    "slot": 1,
    "caption": f"""{DISC}

이브에 눈 소식 없대 ❄️ 집에서 만드는 화이트 크리스마스 BEST3

❤️구매 방법❤️
프로필 링크 클릭 → 품번 검색

1. 눈 내리는 밤 눈꽃 프로젝터 조명 USB 타입 💛 품번 0370
벽에 눈꽃을 비추는 프로젝터 조명. USB 전원.

2. 디어플레이스 스노우 파우더 100g + 스푼 세트 💛 품번 0371
눈놀이·장식용 인공눈 가루. 14세 이상, 입에 넣지 않기. 로켓배송.

3. 이지유 겨울 정전기 창문 스티커 4장세트 (눈꽃) 💛 품번 0372
풀 없이 붙이는 비접착 정전기 시트. 로켓배송.

✔ 24일 서울 아침 0도·낮 5도, 눈 보기는 어려울 전망
✔ 성탄절 오후부터 기온 뚝, 주말 서울 아침 영하 10도

※ 날씨: 국제뉴스(12/23)·경향신문(12/21) — 기상청
※ {NOTE}

#광고 #쿠팡추천템 #특이한상품 #화이트크리스마스 #눈꽃프로젝터 #인공눈 #창문스티커""",
    "products": [prod(1, PROJ, N_PROJ, "C", "0370"), prod(2, SNOW, N_SNOW, "C", "0371"), prod(3, STK, N_STK, "C", "0372")],
})

write(DATE, "C2", [
    c_cover("20대 3명 중 1명은 '나한테' 🎁", "사진 한 장으로", "만드는 선물", "BEST3", [PRT, ALB, CLIP]),
    c_prod(1, "0373", PRT, "미니츄<br>포토&라벨프린터", ["폰 사진을 흑백으로 출력", "라벨·다꾸 스티커 겸용", "기본 라벨지 장착"],
           ["💰 3만원대", "🚀 로켓배송"]),
    c_prod(2, "0374", ALB, "블랙 앨범<br>DIY 사진첩", ["검정 속지 다꾸 사진첩", "인생네컷·커플 포토북", "20매 꾸미기 세트"],
           ["💰 1만원대", "🚚 무료배송"]),
    c_prod(3, "0375", CLIP, "LED<br>포토걸이집게", ["사진 걸어두는 집게 전구", "3M · 20구 · 은은한 전구색", "AA건전지 포함"],
           ["💰 1만원대", "🚀 로켓배송"]),
    c_howto("0373~0375"),
], {
    "title": "사진 한 장으로 만드는 선물 BEST3",
    "slot": 2,
    "caption": f"""{DISC}

20대 3명 중 1명은 '나한테' 🎁 사진 한 장으로 만드는 선물 BEST3

❤️구매 방법❤️
프로필 링크 클릭 → 품번 검색

1. 라벨터치 미니츄 흑백 포토&라벨프린터 💛 품번 0373
폰 사진을 흑백으로 뽑는 미니 프린터, 라벨·다꾸 겸용. 로켓배송.

2. 블랙 앨범 다꾸 DIY 사진첩 꾸미기 세트 20매 💛 품번 0374
검정 속지에 사진 붙이고 꾸미는 포토북. 무료배송.

3. 모네비아르 LED 대형 포토걸이집게 3M 20구 💛 품번 0375
사진 걸어두는 집게 전구, AA건전지 포함. 로켓배송.

✔ 2030이 받고 싶은 선물 3위: 손편지·사진 앨범 등 직접 만든 선물 17.6%
✔ 크리스마스 선물 평균 예산 16만2473원, 5만원 이하 29.7%

※ 조사: 위키트리(12/21) — 코리아데이터월드 / 아시아경제(12/22) — 엔라이즈(위피)
※ {NOTE}

#광고 #쿠팡추천템 #특이한상품 #크리스마스선물 #셀프선물 #포토프린터 #사진선물""",
    "products": [prod(1, PRT, N_PRT, "C", "0373"), prod(2, ALB, N_ALB, "C", "0374"), prod(3, CLIP, N_CLIP, "C", "0375")],
})
print("ok")
