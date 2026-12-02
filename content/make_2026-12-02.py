"""2026-12-02(수, 특이한 상품의 날) 게시물 6개 → docs/posts/2026-12-02/{A,B,C,A2,B2,C2}
점심: 아침 기온 5~10도 뚝·밤부터 수도권 등 비 → 비 오는 날 특이템 / 퇴근길: 11월 물가 2.7%↑·빵 6.1% → 집에서 굽는 특이템
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from templates import (A_CSS, AD, B_CSS, C_CSS, DISC, ROOT, a_slide, c_foot, c_prod, img, page, write)  # noqa: E402,F401

DATE = "2026-12-02"
DL = "2026.12.02 (수)"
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



UMB, HAT, BAG = "5422282452", "5657977591", "9629408159"
WAF, MIC, PAN = "7615116735", "8935813537", "9466671988"
N_UMB = "라온 거꾸리 우산"
N_HAT = "다매다매 2단 우산 모자"
N_BAG = "륀레브 초경량 야광 반사 가방 방수 커버"
N_WAF = "대우어플라이언스 3 in 1 와플·샌드위치·붕어빵틀 메이커 DEW-D220"
N_MIC = "키텐실 전자레인지 3분 미니 샌드위치 메이커"
N_PAN = "귀월미 샌드위치 토스트 그릴팬 양면 압착 구이팬 15cm"

# ═════════ A · 점심 12:00 — 아침 기온 뚝, 밤부터 비 ═════════
SRC1 = "출처: 이투데이(12/2) — 기상청 예보"
n = 5
a1 = [
    a_slide(1, n, """<div class="tag">생활 · 날씨</div>
<h1>아침 쌀쌀,<br><span class="hl">밤부터 비</span></h1>
<p class="lead">일교차 15도 안팎<br>내일(3일) 낮까지 곳곳 비</p>""", SRC1, DL),
    a_slide(2, n, """<h2>오늘 <span class="hl">전국 기온</span></h2>
<div class="fig"><div><small>아침 최저</small><strong>-2~9도</strong></div><div><small>낮 최고</small><strong>12~20도</strong></div></div>
<div class="box">어제보다 아침 <b class="hl">5~10도 낮아</b><br>서울 <b class="hl">3~14도</b> · 부산 <b class="hl">9~19도</b></div>""", SRC1, DL),
    a_slide(3, n, """<h2>비 <span class="hl">언제·어디</span></h2>
<div class="fig"><div><small>제주</small><strong>5~20㎜</strong></div><div><small>수도권 등</small><strong>5~10㎜</strong></div></div>
<div class="box">오늘 <b class="hl">밤</b> 수도권·강원 북부 등으로 확대<br>3일 전국 대부분 → <b class="hl">낮에 대부분 그쳐</b></div>""", SRC1, DL),
    a_slide(4, n, """<h2>오늘 <span class="hl">이것도 체크</span></h2>
<ul class="chk"><li>일교차 <span class="hl">15도 안팎</span>, 충북·경북 일부 20도</li><li>새벽~오전 곳곳 <span class="hl">짙은 안개</span></li><li>강원 영동·경북 <span class="hl">건조특보</span></li><li>밤~3일 오전 서해·제주 해상 <span class="hl">돌풍·천둥</span></li></ul>""", SRC1, DL),
    a_slide(5, n, f"""<h2>비 오는 날 <span class="hl">특이템</span></h2>
<ol class="prod"><li><b>1</b><img src="{img(UMB)}"><div>거꾸로 접는 우산<span>라온 · 거꾸리 우산</span></div></li>
<li><b>2</b><img src="{img(HAT)}"><div>머리에 쓰는 우산<span>다매다매 · 2단 우산 모자</span></div></li>
<li><b>3</b><img src="{img(BAG)}"><div>가방 방수 커버<span>륀레브 · 야광 반사</span></div></li></ol>
<p class="lead" style="font-size:36px">🔗 프로필 링크 → 12/2 점심 ①~③</p>""", "", DL),
]
write(DATE, "A", a1, {
    "title": "아침 기온 5~10도 뚝, 밤부터 수도권 등 곳곳 비",
    "slot": 1,
    "caption": f"""{DISC}

[생활뉴스] 아침은 쌀쌀, 밤부터 비 ☔ 우산 챙기세요

· 2일(수) 아침 최저 -2~9도, 낮 최고 12~20도
· 어제보다 아침 기온 5~10도 낮아, 일교차 15도 안팎
· 서울 3~14도, 대전 2~18도, 부산 9~19도
· 오늘 밤부터 수도권·강원 북부·충남 북서부 등에 비
· 3일(목) 전국 대부분으로 확대됐다가 낮에 대부분 그쳐
· 예상 강수량: 제주 5~20㎜, 수도권 등 5~10㎜

✔ 퇴근길·내일 출근길 우산 챙기기
✔ 강원 영동·경북은 건조특보 — 불씨 조심

🔗 비 오는 날 특이템 ①~③은 프로필 링크에 있어요
🛒 더 많은 특이템은 @0315_pick

출처: 이투데이(2026.12.02) — 기상청 예보

#광고 #생활뉴스 #날씨 #비소식 #우산 #거꾸로우산 #특이템""",
    "products": [prod(1, UMB, N_UMB, "A"), prod(2, HAT, N_HAT, "A"), prod(3, BAG, N_BAG, "A")],
})

# ═════════ A2 · 퇴근길 18:00 — 11월 물가 2.7%, 빵 6.1% ═════════
SRC2 = "출처: 뉴스핌·아시아경제(12/2) — 국가데이터처"
n = 5
a2 = [
    a_slide(1, n, """<div class="tag">생활 · 물가</div>
<h1>11월 물가<br><span class="hl">2.7% 올라</span></h1>
<p class="lead">채소·과일은 내리고<br>빵·외식은 올랐다</p>""", SRC2, DL),
    a_slide(2, n, """<h2>11월 <span class="hl">소비자물가</span></h2>
<div class="fig"><div><small>전체</small><strong>2.7%↑</strong></div><div><small>근원물가</small><strong>2.9%↑</strong></div></div>
<div class="box">석 달 연속 <b class="hl">2%대 후반</b><br>석유류 <b class="hl">11.1%↑</b> (10월 14.9%)</div>""", SRC2, DL),
    a_slide(3, n, """<h2>오른 것 · <span class="hl">내린 것</span></h2>
<div class="fig"><div><small>빵</small><strong>6.1%↑</strong></div><div><small>외식</small><strong>3.0%↑</strong></div></div>
<div class="box">가공식품 <b class="hl">3.2%↑</b><br>채소류 <b class="hl">13.4%↓</b> · 사과 <b class="hl">16.3%↓</b></div>""", SRC2, DL),
    a_slide(4, n, """<h2>장보기 <span class="hl">팁</span></h2>
<ul class="chk"><li>배추·상추·토마토 <span class="hl">값 내림세</span></li><li>빵·간식은 <span class="hl">집에서 굽기</span></li><li>남은 식빵은 <span class="hl">냉동 보관</span></li><li>외식 대신 <span class="hl">홈카페 브런치</span></li></ul>""", SRC2, DL),
    a_slide(5, n, f"""<h2>집에서 굽는 <span class="hl">특이템</span></h2>
<ol class="prod"><li><b>1</b><img src="{img(WAF)}"><div>와플·붕어빵 3in1<span>대우어플라이언스</span></div></li>
<li><b>2</b><img src="{img(MIC)}"><div>전자레인지 샌드위치<span>키텐실 · 3분 메이커</span></div></li>
<li><b>3</b><img src="{img(PAN)}"><div>토스트 압착 그릴팬<span>귀월미 · 15cm</span></div></li></ol>
<p class="lead" style="font-size:36px">🔗 프로필 링크 → 12/2 저녁 ①~③</p>""", "", DL),
]
write(DATE, "A2", a2, {
    "title": "11월 소비자물가 2.7% 상승, 빵 6.1%·외식 3.0% 올라",
    "slot": 2,
    "caption": f"""{DISC}

[생활뉴스] 11월 물가 2.7%↑ 🍞 채소는 내리고 빵·외식은 올랐다

· 11월 소비자물가 2.7% 상승 — 석 달 연속 2%대 후반
· 가공식품 3.2%, 빵 6.1%, 외식 3.0% 올라
· 석유류 11.1% 상승(10월 14.9%보다 둔화)
· 채소류 13.4%, 사과 16.3%, 배추 27.4% 내려
· 근원물가(식료품·에너지 제외) 2.9%

✔ 값 내린 채소·과일 위주로 장보기
✔ 빵·간식은 집에서 굽기, 남은 식빵은 냉동 보관

🔗 집에서 굽는 특이템 ①~③은 프로필 링크에 있어요
🛒 더 많은 특이템은 @0315_pick

출처: 뉴스핌·아시아경제(2026.12.02) — 국가데이터처 11월 소비자물가동향

#광고 #생활뉴스 #물가 #빵값 #홈카페 #와플메이커 #특이템""",
    "products": [prod(1, WAF, N_WAF, "A"), prod(2, MIC, N_MIC, "A"), prod(3, PAN, N_PAN, "A")],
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



write(DATE, "B", [poll("밤부터 비 소식!<br>내 우산 스타일은? ☔", "2일 밤 수도권 등 비, 3일 낮 대부분 그쳐 · 기상청",
                       [("가방 속 3단 우산", "늘 들고 다님"), ("편의점 비닐우산", "집에 벌써 5개"),
                        ("그냥 맞고 뛴다", "5~10㎜쯤이야"), ("거꾸로 접히는 우산", "물기가 안쪽으로")], UMB)], {
    "title": "비 오는 날 우산 스타일 투표",
    "slot": 1,
    "caption": f"""{DISC}

📊 밤부터 비 소식! 내 우산 스타일은? ☔
댓글에 번호로 투표해주세요!

1️⃣ 가방 속 3단 우산
2️⃣ 편의점 비닐우산
3️⃣ 그냥 맞고 뛴다
4️⃣ 거꾸로 접히는 우산

※ 2일 밤부터 수도권 등 비, 3일 낮에 대부분 그쳐 (기상청 예보, 이투데이 12/2)

🔗 4번 라온 거꾸리 우산 링크는 프로필에
👥 집에 비닐우산 쌓여 있는 친구 태그

#광고 #투표 #공감 #비 #우산 #거꾸로우산""",
    "products": [prod(1, UMB, N_UMB, "B")],
})

write(DATE, "B2", [poll("빵값 6.1% 올랐다는데<br>나의 선택은? 🍞", "11월 소비자물가 빵 6.1%↑ · 국가데이터처",
                        [("그래도 빵집 간다", "빵은 못 참지"), ("마트 식빵으로 버틴다", "가성비 최고"),
                         ("밥으로 갈아탄다", "역시 한국인은 밥"), ("집에서 와플·붕어빵 굽기", "3in1 메이커 하나로")], WAF)], {
    "title": "빵값 상승 대처 투표",
    "slot": 2,
    "caption": f"""{DISC}

📊 빵값 6.1% 올랐다는데 나의 선택은? 🍞
댓글에 번호로 투표해주세요!

1️⃣ 그래도 빵집 간다
2️⃣ 마트 식빵으로 버틴다
3️⃣ 밥으로 갈아탄다
4️⃣ 집에서 와플·붕어빵 굽기

※ 11월 소비자물가 2.7%↑, 빵 6.1%↑ (국가데이터처, 뉴스핌 12/2)

🔗 4번 대우 3in1 와플·붕어빵 메이커 링크는 프로필에
👥 빵 없인 못 사는 친구 태그

#광고 #투표 #공감 #빵 #붕어빵 #와플""",
    "products": [prod(1, WAF, N_WAF, "B")],
})

# ═════════ C · 상품소개 ═════════
NOTE = "12/2 쿠팡 검색 기준 · 가격은 바뀔 수 있어요"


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
    c_cover("밤부터 비 ☔", "비 오는 날", "특이템", "BEST3", [UMB, HAT, BAG]),
    c_prod(1, "0244", UMB, "거꾸로<br>우산", ["라온 거꾸리 우산", "거꾸로 접혀", "물기가 안쪽으로"],
           ["💰 1만원 이하", "📦 로켓배송"]),
    c_prod(2, "0245", HAT, "우산<br>모자", ["다매다매 2단 우산 모자", "머리에 쓰는 우산", "두 손이 자유롭게"],
           ["💰 1만원 이하", "📦 로켓배송"]),
    c_prod(3, "0246", BAG, "가방<br>방수 커버", ["륀레브 초경량 방수 커버", "야광 반사 띠", "백팩·배낭에 씌우기"],
           ["💰 1만원 이하", "📦 로켓배송"]),
    c_howto("0244~0246"),
], {
    "title": "비 오는 날 특이템 BEST3",
    "slot": 1,
    "caption": f"""{DISC}

밤부터 비 ☔ 비 오는 날 특이템 BEST3

❤️구매 방법❤️
프로필 링크 클릭 → 품번 검색

1. 라온 거꾸리 우산 💛 품번 0244
거꾸로 접혀서 젖은 면이 안쪽으로.

2. 다매다매 2단 우산 모자 💛 품번 0245
머리에 쓰는 우산, 두 손이 자유로워요.

3. 륀레브 초경량 야광 반사 가방 방수 커버 💛 품번 0246
백팩에 씌우는 방수 커버, 야광 반사 띠.

✔ 2일 밤부터 수도권 등 비, 3일 낮에 대부분 그쳐

※ 날씨: 기상청 예보(이투데이 12/2)
※ {NOTE}

#광고 #쿠팡추천템 #특이한상품 #거꾸로우산 #우산모자 #가방방수커버 #비오는날""",
    "products": [prod(1, UMB, N_UMB, "C", "0244"), prod(2, HAT, N_HAT, "C", "0245"), prod(3, BAG, N_BAG, "C", "0246")],
})

write(DATE, "C2", [
    c_cover("빵값 6.1%↑ 🍞", "집에서 굽는", "특이템", "BEST3", [WAF, MIC, PAN]),
    c_prod(1, "0247", WAF, "와플·붕어빵<br>3in1", ["대우어플라이언스", "와플·샌드위치·붕어빵틀", "판 바꿔 끼우기"],
           ["💰 2만원대", "📦 로켓배송"]),
    c_prod(2, "0248", MIC, "전자레인지<br>샌드위치", ["키텐실 미니 샌드위치 메이커", "전자레인지에 3분", "불 없이 간편하게"],
           ["💰 2만원대", "📦 로켓배송"]),
    c_prod(3, "0249", PAN, "토스트<br>압착 팬", ["귀월미 샌드위치 그릴팬", "양면 압착", "15cm"],
           ["💰 2만원대", "📦 로켓배송"]),
    c_howto("0247~0249"),
], {
    "title": "집에서 굽는 빵·간식 특이템 BEST3",
    "slot": 2,
    "caption": f"""{DISC}

빵값 6.1%↑ 🍞 집에서 굽는 특이템 BEST3

❤️구매 방법❤️
프로필 링크 클릭 → 품번 검색

1. 대우어플라이언스 3 in 1 와플·샌드위치·붕어빵틀 메이커 💛 품번 0247
판만 바꿔 끼우면 와플·샌드위치·붕어빵.

2. 키텐실 전자레인지 3분 미니 샌드위치 메이커 💛 품번 0248
불 없이 전자레인지에 3분.

3. 귀월미 샌드위치 토스트 그릴팬 15cm 💛 품번 0249
양면으로 꾹 눌러 굽는 토스트 팬.

✔ 11월 소비자물가 2.7%↑, 빵 6.1%·외식 3.0% 올라

※ 물가: 국가데이터처(뉴스핌·아시아경제 12/2)
※ {NOTE}

#광고 #쿠팡추천템 #특이한상품 #와플메이커 #붕어빵 #샌드위치메이커 #홈카페""",
    "products": [prod(1, WAF, N_WAF, "C", "0247"), prod(2, MIC, N_MIC, "C", "0248"), prod(3, PAN, N_PAN, "C", "0249")],
})
print("ok")
