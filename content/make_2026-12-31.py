"""2026-12-31(목, 생활용품의 날) 게시물 6개 → docs/posts/2026-12-31/{A,B,C,A2,B2,C2}
점심: 31일 전국 눈·비, 밤사이 빙판길 · 새해 첫날 아침 영하 15~2도(톱스타뉴스 12/29, 기상청) → 젖은 신발·현관 관리템
퇴근길(릴스): 2027년 3일 이상 연휴 10번, 대체공휴일 7일(국제뉴스 12/29) → 연휴 여행 짐 싸기 생활용품
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from templates import (A_CSS, AD, B_CSS, C_CSS, DISC, ROOT, a_slide, c_foot, c_prod, code_for, img, page, write)  # noqa: E402,F401

DATE = "2026-12-31"
DL = "2026.12.31 (목)"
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


SPRAY, MAT, DRY = "38229817", "9470447301", "9456282968"
PACK, WASH, BOTTLE = "9387839799", "9699057926", "9801642834"
N_SPRAY = "아베오나 신발 방수 스프레이"
N_MAT = "레이니 우산 커버 방수 파우치"
N_DRY = "대나무 숯 신발 제습·탈취제"
N_PACK = "니드잇 여행용 압축 파우치 4종 세트"
N_WASH = "소담 걸이형 5in1 행잉 워시백"
N_BOTTLE = "홈플래너 새지 않는 여행용 공병 100ml 3P"
K = {p: code_for(p) for p in (SPRAY, MAT, DRY, PACK, WASH, BOTTLE)}

# ═════════ A · 점심 12:00 — 세밑 눈·비, 밤사이 빙판길 ═════════
SRC_W = "출처: 톱스타뉴스(12/29) — 기상청"
SRC_W2 = "출처: 뉴스트리(12/28) · 톱스타뉴스(12/29) — 기상청"
n = 5
a1 = [
    a_slide(1, n, """<div class="tag">생활 · 날씨</div>
<h1>오늘 <span class="hl">눈·비</span><br>밤엔 그대로<br>얼어요</h1>
<p class="lead">31일 전국 눈·비<br>새해 첫날 아침 영하 15도</p>""", SRC_W2, DL),
    a_slide(2, n, """<h2>오늘 <span class="hl">눈·비</span></h2>
<div class="box">30일 밤 <b class="hl">제주</b>에서 시작<br>31일 낮 <b class="hl">전국</b>으로 확대<br>충남·전라 서해안은<br>1~2일까지 눈</div>""", SRC_W2, DL),
    a_slide(3, n, """<h2>새해 첫날 <span class="hl">기온</span></h2>
<div class="fig"><div><small>1월 1일 아침</small><strong>-15~-2도</strong></div><div><small>낮 최고</small><strong>-9~0도</strong></div></div>
<div class="box">경기 북부·강원<br><b class="hl">한파주의보</b></div>""", SRC_W, DL),
    a_slide(4, n, """<h2>빙판길 <span class="hl">조심할 곳</span></h2>
<ul class="chk"><li>녹았던 눈이 밤사이<br><span class="hl">다시 얼 수 있어요</span></li><li>교량 · 고가도로<br><span class="hl">터널 입·출구</span></li><li>그늘진 <span class="hl">이면도로</span></li></ul>""", SRC_W, DL),
    a_slide(5, n, f"""<h2>젖은 신발 <span class="hl">구조템</span></h2>
<ol class="prod"><li><b>1</b><img src="{img(SPRAY)}"><div>신발 방수 스프레이<span>품번 {K[SPRAY]} · 나가기 전 칙</span></div></li>
<li><b>2</b><img src="{img(MAT)}"><div>젖은 우산 파우치<span>품번 {K[MAT]} · 가방에 쏙</span></div></li>
<li><b>3</b><img src="{img(DRY)}"><div>대나무 숯 제습제<span>품번 {K[DRY]} · 벗은 신발 속에</span></div></li></ol>
<p class="lead" style="font-size:36px">🔗 프로필 링크 → 품번 검색</p>""", "", DL),
]
write(DATE, "A", a1, {
    "title": "오늘 전국 눈·비, 밤사이 빙판길 · 새해 첫날 아침 영하 15도",
    "caption": f"""{DISC}

오늘 약속 있는 친구한테 보내주세요 ❄️ [생활뉴스] 31일 전국 눈·비, 새해 첫날 아침 영하 15도

· 30일 밤 제주에서 시작한 비·눈이 31일 낮 전국으로 확대 (기상청)
· 충남·전라 서해안은 1~2일까지 눈
· 1월 1일 아침 최저 -15~-2도, 낮 최고 -9~0도
· 경기 북부·강원 일부 한파주의보
· 녹았던 눈이 밤사이 얼 수 있어 교량·고가도로·터널 입·출구·그늘진 이면도로 빙판길 주의

✔ 나가기 전엔 방수, 젖은 우산은 파우치에, 벗은 신발엔 제습제

🔗 젖은 신발 구조템: 품번 {K[SPRAY]} · {K[MAT]} · {K[DRY]} → 프로필 링크에서 번호 검색

출처: 톱스타뉴스(2026.12.29) · 뉴스트리(2026.12.28) — 기상청

#광고 #생활뉴스 #오늘날씨 #빙판길 #새해""",
    "products": [prod(1, SPRAY, N_SPRAY, "A"), prod(2, MAT, N_MAT, "A"), prod(3, DRY, N_DRY, "A")],
})

# ═════════ A2 · 퇴근길 18:00 — 2027년 연휴 10번 (릴스) ═════════
SRC_H = "출처: 국제뉴스(12/29)"
n = 5
a2 = [
    a_slide(1, n, """<div class="tag">생활 · 달력</div>
<h1>내년 <span class="hl">3일 이상</span><br>쉬는 연휴<br>10번</h1>
<p class="lead">대체공휴일만 7일<br>첫 연휴는 내일부터</p>""", SRC_H, DL),
    a_slide(2, n, """<h2>2027 <span class="hl">휴일 수</span></h2>
<div class="fig"><div><small>3일 이상 연휴</small><strong>10번</strong></div><div><small>대체공휴일</small><strong>7일</strong></div></div>
<div class="box">주5일 기준 쉬는 날<br><b class="hl">119일</b></div>""", SRC_H, DL),
    a_slide(3, n, """<h2>상반기 <span class="hl">연휴</span></h2>
<ul class="chk"><li>신정 1/1~3 · <span class="hl">3일</span></li><li>설 2/6~9 · <span class="hl">4일</span><br>2/10~12 연차면 9일</li><li>노동절 5/1~3 · <span class="hl">3일</span></li></ul>""", SRC_H, DL),
    a_slide(4, n, """<h2>제일 긴 <span class="hl">연휴</span></h2>
<div class="fig"><div><small>10/2~11</small><strong>10일</strong></div><div><small>연차</small><strong>4일</strong></div></div>
<div class="box">개천절·한글날 대체공휴일 사이<br><b class="hl">10/5~8</b> 연차를 쓰면</div>""", SRC_H, DL),
    a_slide(5, n, f"""<h2>짐 싸기 <span class="hl">정리템</span></h2>
<ol class="prod"><li><b>1</b><img src="{img(PACK)}"><div>여행용 압축 파우치<span>품번 {K[PACK]} · 4종 세트</span></div></li>
<li><b>2</b><img src="{img(WASH)}"><div>걸이형 워시백<span>품번 {K[WASH]} · 걸어 쓰는</span></div></li>
<li><b>3</b><img src="{img(BOTTLE)}"><div>여행용 공병<span>품번 {K[BOTTLE]} · 100ml 3개</span></div></li></ol>
<p class="lead" style="font-size:36px">🔗 프로필 링크 → 품번 검색</p>""", "", DL),
]
write(DATE, "A2", a2, {
    "title": "2027년 3일 이상 연휴 10번, 대체공휴일 7일",
    "caption": f"""{DISC}

내년 여행 같이 갈 친구한테 보내주세요 ✈️ [생활정보] 2027년 3일 이상 연휴 10번, 대체공휴일 7일

· 2027년 3일 이상 연휴 10번, 대체공휴일 7일, 주5일 기준 쉬는 날 119일
· 신정 1/1~3(3일) · 설 2/6~9(4일, 2/10~12 연차면 9일)
· 노동절 5/1~3 · 제헌절 7/17~19 · 광복절 8/14~16 · 추석 9/14~16
· 개천절 10/2~4 · 한글날 10/9~11 → 10/5~8 연차 4일이면 10/2~11 열흘
· 성탄 12/25~27

✔ 연휴 많은 해엔 짐 싸기도 가볍게

🔗 짐 싸기 정리템: 품번 {K[PACK]} · {K[WASH]} · {K[BOTTLE]} → 프로필 링크에서 번호 검색

출처: 국제뉴스(2026.12.29)

#광고 #생활정보 #2027연휴 #여행준비 #짐싸기""",
    "products": [prod(1, PACK, N_PACK, "A"), prod(2, WASH, N_WASH, "A"), prod(3, BOTTLE, N_BOTTLE, "A")],
}, reel={"style": "A", "scenes": [
    {"type": "hook", "tag": "내년 달력", "title": "내년엔<br><em>사흘 이상</em><br>10번 쉰다", "sub": "대체공휴일만 7일"},
    {"type": "fact", "label": "3일 이상 연휴", "value": "10번", "note": "첫 연휴는 내일 1/1~3",
     "src": "국제뉴스 12/29"},
    {"type": "fact", "label": "설 연휴 2/6~9", "value": "4일", "note": "2/10~12 연차면 9일",
     "src": "국제뉴스 12/29"},
    {"type": "fact", "label": "10/2~11 최장 연휴", "value": "10일", "note": "10/5~8 연차 4일 쓰면",
     "src": "국제뉴스 12/29"},
    {"type": "cta", "title": "짐은<br><em>가볍게</em> 싸기", "pids": [PACK, WASH, BOTTLE]},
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


write(DATE, "B", [poll("눈 오는 날 외출 🌨️<br>신발 젖으면 나는?", "31일 전국 눈·비 · 밤사이 빙판길 (기상청)",
                       [("그냥 참는다", "양말까지 축축"), ("휴지 꽉꽉", "편의점 휴지 털기"),
                        ("집에 가서 드라이기", "운동화 굽는 냄새"), ("나가기 전 방수 스프레이", f"품번 {K[SPRAY]}")], SPRAY)], {
    "title": "눈 오는 날 신발 젖으면 나는? 투표",
    "caption": f"""{DISC}

오늘 눈길 같이 걸을 친구 태그 🌨️ 눈 오는 날 신발 젖으면 나는?
댓글에 번호로 투표해주세요!

1️⃣ 그냥 참는다
2️⃣ 휴지 꽉꽉
3️⃣ 집에 가서 드라이기
4️⃣ 나가기 전 방수 스프레이

※ 31일 전국 눈·비, 녹았던 눈이 밤사이 얼 수 있어 빙판길 주의 (톱스타뉴스 12/29, 기상청)

🔗 4번 신발 방수 스프레이 품번 {K[SPRAY]} → 프로필 링크에서 번호 검색

#광고 #투표 #공감 #눈오는날 #겨울""",
    "products": [prod(1, SPRAY, N_SPRAY, "B")],
})

write(DATE, "B2", [poll("내년 연휴 10번 ✈️<br>짐 쌀 때 나는?", "2027년 3일 이상 연휴 10번 (국제뉴스 12/29)",
                        [("전날 밤 벼락치기", "충전기 꼭 빠뜨림"), ("일주일 전 리스트", "체크 표시가 행복"),
                         ("캐리어 반은 비움", "쇼핑할 자리"), ("압축 파우치 테트리스", f"품번 {K[PACK]}")], PACK)], {
    "title": "내년 연휴 10번, 짐 쌀 때 나는? 투표",
    "caption": f"""{DISC}

내년 여행 메이트 태그 ✈️ 짐 쌀 때 나는 어떤 스타일?
댓글에 번호로 투표해주세요!

1️⃣ 전날 밤 벼락치기
2️⃣ 일주일 전 리스트
3️⃣ 캐리어 반은 비움
4️⃣ 압축 파우치 테트리스

※ 2027년 3일 이상 연휴 10번, 대체공휴일 7일 (국제뉴스 12/29)

🔗 4번 여행용 압축 파우치 품번 {K[PACK]} → 프로필 링크에서 번호 검색

#광고 #투표 #공감 #2027연휴 #여행""",
    "products": [prod(1, PACK, N_PACK, "B")],
}, reel={"style": "B", "scenes": [
    {"type": "hook", "tag": "오늘의 투표", "title": "짐 쌀 때<br>나는<br><em>몇 번?</em>", "sub": "내년 사흘 이상 연휴 10번"},
    {"type": "poll", "title": "여행 짐 싸는 스타일은?", "options": ["전날 밤 벼락치기", "일주일 전 리스트", "캐리어 반은 비움", "압축 파우치 테트리스"], "pid": PACK},
    {"type": "cta", "title": "4번 고른 분<br><em>꾹 눌러 담기</em>", "pids": [PACK]},
]})

# ═════════ C · 상품소개 ═════════
NOTE = "12/31 쿠팡 검색 기준 · 가격은 바뀔 수 있어요"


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
    c_cover("오늘 전국 눈·비 🌨️", "젖은 신발", "구조템", "BEST3", [SPRAY, MAT, DRY]),
    c_prod(1, K[SPRAY], SPRAY, "신발<br>방수 스프레이", ["아베오나 120ml", "나가기 전에 칙", "눈·비 스며드는 걸 막는"],
           ["💰 1만원 미만", "🚀 로켓배송"]),
    c_prod(2, K[MAT], MAT, "젖은 우산<br>방수 파우치", ["레이니 우산 커버", "접은 우산 그대로 쏙", "가방 속이 안 젖는"],
           ["💰 1만원 미만", "🚀 로켓배송"]),
    c_prod(3, K[DRY], DRY, "대나무 숯<br>신발 제습제", ["숯 주머니 타입", "젖은 신발 속에 쏙", "냄새까지 같이"],
           ["💰 1만원 미만", "🚀 로켓배송"]),
    c_howto(f"{K[SPRAY]} · {K[MAT]} · {K[DRY]}"),
], {
    "title": "젖은 신발 구조템 BEST3",
    "caption": f"""{DISC}

오늘 나가는 친구한테 보내주세요 🌨️ 31일 전국 눈·비 — 젖은 신발 구조템 BEST3

❤️구매 방법❤️
프로필 링크 클릭 → 품번 검색

1. {N_SPRAY} 💛 품번 {K[SPRAY]}
나가기 전에 뿌려 두는 120ml 신발 방수 스프레이. 로켓배송.

2. {N_MAT} 💛 품번 {K[MAT]}
접은 젖은 우산을 그대로 넣어 가방이 안 젖는 방수 파우치. 로켓배송.

3. {N_DRY} 💛 품번 {K[DRY]}
벗은 신발 속에 넣어 두는 대나무 숯 제습·탈취제. 로켓배송.

✔ 31일 낮 전국으로 눈·비, 밤사이 빙판길 주의
✔ 1월 1일 아침 -15~-2도

※ 톱스타뉴스(12/29) · 뉴스트리(12/28) — 기상청
※ {NOTE}

#광고 #쿠팡추천템 #눈오는날 #생활용품 #신발관리""",
    "products": [prod(1, SPRAY, N_SPRAY, "C"), prod(2, MAT, N_MAT, "C"), prod(3, DRY, N_DRY, "C")],
})

write(DATE, "C2", [
    c_cover("내년 연휴 10번 ✈️", "짐 싸기", "정리템", "BEST3", [PACK, WASH, BOTTLE]),
    c_prod(1, K[PACK], PACK, "여행용<br>압축 파우치", ["니드잇 4종 세트", "지퍼로 꾹 눌러 담는", "캐리어 공간 넉넉하게"],
           ["💰 1만원 미만", "🚀 로켓배송"]),
    c_prod(2, K[WASH], WASH, "걸이형<br>워시백", ["소담 5in1 행잉 워시백", "숙소 욕실에 걸어 쓰는", "칸칸이 세면도구 정리"],
           ["💰 1만원대", "🚀 로켓배송"]),
    c_prod(3, K[BOTTLE], BOTTLE, "여행용<br>공병 세트", ["홈플래너 100ml 3개", "새지 않는 소분 용기", "샴푸·바디워시 덜어 가기"],
           ["💰 1만원대", "🚀 로켓배송"]),
    c_howto(f"{K[PACK]} · {K[WASH]} · {K[BOTTLE]}"),
], {
    "title": "연휴 짐 싸기 정리템 BEST3",
    "caption": f"""{DISC}

내년 여행 같이 갈 친구한테 보내주세요 ✈️ 2027년 사흘 이상 연휴 10번 — 짐 싸기 정리템 BEST3

❤️구매 방법❤️
프로필 링크 클릭 → 품번 검색

1. {N_PACK} 💛 품번 {K[PACK]}
옷을 눌러 담아 캐리어 자리를 넓히는 압축 파우치. 로켓배송.

2. {N_WASH} 💛 품번 {K[WASH]}
숙소 욕실에 걸어 두고 쓰는 세면도구 파우치. 로켓배송.

3. {N_BOTTLE} 💛 품번 {K[BOTTLE]}
샴푸·바디워시를 덜어 가는 100ml 공병 3개. 로켓배송.

✔ 2027년 3일 이상 연휴 10번, 대체공휴일 7일
✔ 10/5~8 연차 4일이면 10/2~11 열흘 연휴

※ 국제뉴스(12/29)
※ {NOTE}

#광고 #쿠팡추천템 #여행준비 #짐싸기 #2027연휴""",
    "products": [prod(1, PACK, N_PACK, "C"), prod(2, WASH, N_WASH, "C"), prod(3, BOTTLE, N_BOTTLE, "C")],
}, reel={"style": "C", "scenes": [
    {"type": "hook", "tag": "BEST 3", "title": "연휴 10번<br><em>짐은 가볍게</em>", "sub": "2027 사흘 이상 연휴 10번",
     "pids": [PACK, WASH, BOTTLE]},
    {"type": "prod", "pid": PACK, "name": "여행용 압축 파우치", "point": "꾹 눌러 담는 4종", "meta": "1만원 미만 · 로켓배송"},
    {"type": "prod", "pid": WASH, "name": "걸이형 워시백", "point": "욕실에 걸어 쓰는", "meta": "1만원대 · 로켓배송"},
    {"type": "prod", "pid": BOTTLE, "name": "여행용 공병 3개", "point": "새지 않는 100ml", "meta": "1만원대 · 로켓배송"},
    {"type": "cta", "title": "마음에 드는<br><em>번호</em> 저장!", "pids": [PACK, WASH, BOTTLE]},
]})
print("ok", K)
