"""2026-11-30(월, 생활용품의 날) 게시물 6개 → docs/posts/2026-11-30/{A,B,C,A2,B2,C2}
점심: 11월 마지막 날 일교차 15도(경상권 내륙 20도) → 겹쳐 입는 보온 생활템 / 퇴근길: 독감 의사환자 5주 연속 증가 → 손 위생 생활템
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from templates import (A_CSS, AD, B_CSS, C_CSS, DISC, ROOT, a_slide, c_foot, c_prod, img, page, write)  # noqa: E402,F401

DATE = "2026-11-30"
DL = "2026.11.30 (월)"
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






LEG, ARM, BOT = "9801436168", "9809129108", "8805417554"
SPR, TIS, MSK = "7156850961", "6485407349", "7032499563"
N_LEG = "로벨스 한파용 남녀공용 기모 레그워머"
N_ARM = "타이트엔드 킬러웨일 기모 팔토시 워머 2개"
N_BOT = "캐리보틀 이지보틀 보온병 텀블러 350ml"
N_SPR = "크리넥스 안심손소독 스프레이 15ml 6개"
N_TIS = "아이프리 더클린 손소독티슈 휴대형"
N_MSK = "CLA 데일리 보건용 마스크 대형 KF94 100매"

# ═════════ A · 점심 12:00 — 11월 마지막 날 일교차 15도 ═════════
SRC1 = "출처: 이코노미톡뉴스·스페셜타임스(11/30)·위키트리(11/29) — 기상청"
n = 5
a1 = [
    a_slide(1, n, """<div class="tag">생활 · 날씨</div>
<h1>아침엔 쌀쌀<br><span class="hl">낮엔 포근</span></h1>
<p class="lead">11월 마지막 날<br>일교차 15도 안팎</p>""", SRC1, DL),
    a_slide(2, n, """<h2>오늘 <span class="hl">서울 기온</span></h2>
<div class="fig"><div><small>아침 최저</small><strong>4도</strong></div><div><small>낮 최고</small><strong>16도</strong></div></div>
<div class="box">전국 아침 <b class="hl">-3~7도</b> · 낮 <b class="hl">14~20도</b><br>평년보다 높은 기온</div>""", SRC1, DL),
    a_slide(3, n, """<h2>일교차 <span class="hl">크게</span></h2>
<div class="fig"><div><small>대부분 지역</small><strong>15도</strong></div><div><small>경상권 내륙</small><strong>20도</strong></div></div>
<div class="box">내일(12/1)도 아침 <b class="hl">1~13도</b><br>낮 <b class="hl">11~20도</b></div>""", SRC1, DL),
    a_slide(4, n, """<h2>출근길 <span class="hl">이것 챙겨요</span></h2>
<ul class="chk"><li>얇은 옷 <span class="hl">겹겹이</span> 입기</li><li>아침 도로 <span class="hl">살얼음</span> 조심</li><li>강원 산지 <span class="hl">강풍</span> 순간 90km/h↑</li><li>강원 영동·경북 <span class="hl">건조특보</span></li></ul>""", SRC1, DL),
    a_slide(5, n, f"""<h2>겹쳐 입는 <span class="hl">보온템</span></h2>
<ol class="prod"><li><b>1</b><img src="{img(LEG)}"><div>기모 레그워머<span>로벨스 · 남녀공용</span></div></li>
<li><b>2</b><img src="{img(ARM)}"><div>기모 팔토시<span>타이트엔드 · 2개</span></div></li>
<li><b>3</b><img src="{img(BOT)}"><div>미니 보온병<span>캐리보틀 · 350ml</span></div></li></ol>
<p class="lead" style="font-size:36px">🔗 프로필 링크 → 11/30 점심 ①~③</p>""", "", DL),
]
write(DATE, "A", a1, {
    "title": "11월 마지막 날 일교차 15도, 아침 쌀쌀·낮 포근",
    "slot": 1,
    "caption": f"""{DISC}

[생활뉴스] 아침엔 쌀쌀, 낮엔 포근 🌤️ 11월 마지막 날 일교차 15도

· 30일(월) 아침 최저 영하 3~영상 7도, 낮 최고 14~20도 — 서울은 4~16도
· 일교차 15도 안팎, 경상권 내륙은 20도 안팎까지 벌어져요
· 평년(최저 -4~6도, 최고 6~14도)보다 높은 기온
· 내일(12/1)도 아침 1~13도, 낮 11~20도
· 강원 산지·경북 북동 산지 순간풍속 90km/h 이상, 강원 영동·경북 동해안 건조특보

✔ 얇은 옷 여러 겹 — 낮엔 벗기 쉽게
✔ 이른 아침 도로 살얼음 조심

🔗 겹쳐 입는 보온템 ①~③은 프로필 링크에 있어요
🛒 더 많은 생활템은 @0315_pick

출처: 이코노미톡뉴스(2026.11.30)·스페셜타임스(2026.11.30)·위키트리(2026.11.29) — 기상청 예보

#광고 #생활뉴스 #날씨 #일교차 #레그워머 #팔토시 #보온병""",
    "products": [prod(1, LEG, N_LEG, "A"), prod(2, ARM, N_ARM, "A"), prod(3, BOT, N_BOT, "A")],
})

# ═════════ A2 · 퇴근길 18:00 — 독감 5주 연속 증가 ═════════
SRC2 = "출처: 데일리안(11/29)·이투데이(11/23) — 질병관리청"
n = 5
a2 = [
    a_slide(1, n, """<div class="tag">생활 · 건강</div>
<h1>독감 환자<br><span class="hl">5주 연속↑</span></h1>
<p class="lead">어린이·청소년 중심<br>유행 확산</p>""", SRC2, DL),
    a_slide(2, n, """<h2>외래 1천 명당 <span class="hl">의심환자</span></h2>
<div class="fig"><div><small>46주(11/8~14)</small><strong>37.0명</strong></div><div><small>47주(11/15~21)</small><strong>41.1명</strong></div></div>
<div class="box">올 절기 유행기준 <b class="hl">12.9명</b>의<br><b class="hl">3.2배</b></div>""", SRC2, DL),
    a_slide(3, n, """<h2>연령별 <span class="hl">1천 명당</span></h2>
<div class="fig"><div><small>7~12세</small><strong>100.5명</strong></div><div><small>13~18세</small><strong>70.2명</strong></div></div>
<div class="box">47주 입원환자 <b class="hl">970명</b><br>지난 절기 정점(708명) 넘어</div>""", SRC2, DL),
    a_slide(4, n, """<h2>이번 주 <span class="hl">챙길 것</span></h2>
<ul class="chk"><li>무료 접종: <span class="hl">생후 6개월~14세</span></li><li>임신부·<span class="hl">65세 이상</span>도 무료</li><li>접종기관: <span class="hl">nip.kdca.go.kr</span></li><li>외출 후 <span class="hl">손 씻기</span></li></ul>""", SRC2, DL),
    a_slide(5, n, f"""<h2>손 위생 <span class="hl">생활템</span></h2>
<ol class="prod"><li><b>1</b><img src="{img(SPR)}"><div>휴대용 손소독 스프레이<span>크리넥스 · 15ml×6</span></div></li>
<li><b>2</b><img src="{img(TIS)}"><div>손소독 티슈<span>아이프리 · 휴대형</span></div></li>
<li><b>3</b><img src="{img(MSK)}"><div>KF94 보건용 마스크<span>CLA · 대형 100매</span></div></li></ol>
<p class="lead" style="font-size:36px">🔗 프로필 링크 → 11/30 저녁 ①~③</p>""", "", DL),
]
write(DATE, "A2", a2, {
    "title": "독감 의심환자 5주 연속 증가, 유행기준 3.2배",
    "slot": 2,
    "caption": f"""{DISC}

[생활뉴스] 독감 환자 5주 연속 증가 🤧 어린이·청소년 중심 확산

· 47주(11/15~21) 외래 1천 명당 독감 의심환자 41.1명 — 전주 37.0명에서 또 늘었어요
· 올 절기 유행기준(12.9명)의 3.2배
· 7~12세 100.5명, 13~18세 70.2명으로 가장 많아요
· 47주 병원급 입원환자 970명 — 지난 절기 정점(708명)을 넘었어요

✔ 무료 예방접종 대상: 생후 6개월~14세, 임신부, 65세 이상
✔ 가까운 위탁의료기관·보건소는 예방접종도우미(nip.kdca.go.kr)에서 찾기
✔ 외출 후·식사 전 손 씻기

🔗 손 위생 생활템 ①~③은 프로필 링크에 있어요
🛒 더 많은 생활템은 @0315_pick

출처: 데일리안(2026.11.29)·이투데이(2026.11.23) — 질병관리청 발표

#광고 #생활뉴스 #건강 #독감 #예방접종 #손소독제 #마스크""",
    "products": [prod(1, SPR, N_SPR, "A"), prod(2, TIS, N_TIS, "A"), prod(3, MSK, N_MSK, "A")],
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


write(DATE, "B", [poll("아침 4도, 낮 16도<br>오늘 출근룩은? 🌤️", "11월 마지막 날 일교차 15도 · 기상청",
                       [("패딩 입고 낮에 후회", "들고 다니는 패딩"), ("얇게 입고 아침에 후회", "덜덜 떨며 출근"),
                        ("가방에 겉옷 하나 더", "어깨가 무거움"), ("옷 안에 레그워머 착용", "겉은 가볍게, 속은 따뜻")], LEG)], {
    "title": "일교차 큰 날 출근룩 투표",
    "slot": 1,
    "caption": f"""{DISC}

📊 아침 4도, 낮 16도… 오늘 출근룩은? 🌤️
댓글에 번호로 투표해주세요!

1️⃣ 패딩 입고 낮에 후회
2️⃣ 얇게 입고 아침에 후회
3️⃣ 가방에 겉옷 하나 더
4️⃣ 옷 안에 레그워머 착용

※ 30일 서울 아침 4도·낮 16도, 전국 일교차 15도 안팎 (기상청 예보, 스페셜타임스 11/30)

🔗 4번 로벨스 기모 레그워머 링크는 프로필에
👥 매일 옷 고르다 지각하는 친구 태그

#광고 #투표 #공감 #일교차 #출근룩 #레그워머""",
    "products": [prod(1, LEG, N_LEG, "B")],
})

write(DATE, "B2", [poll("독감 유행 중,<br>내 손 위생 레벨은? 🧼", "독감 의심환자 5주 연속 증가 · 질병관리청",
                        [("물만 묻히고 끝", "3초 컷"), ("비누로 꼼꼼히 30초", "모범생"),
                         ("엘리베이터 버튼은 팔꿈치로", "생활의 지혜"), ("가방에 손소독 스프레이", "어디서든 칙칙")], SPR)], {
    "title": "독감 유행 손 위생 레벨 투표",
    "slot": 2,
    "caption": f"""{DISC}

📊 독감 유행 중, 내 손 위생 레벨은? 🧼
댓글에 번호로 투표해주세요!

1️⃣ 물만 묻히고 끝
2️⃣ 비누로 꼼꼼히 30초
3️⃣ 엘리베이터 버튼은 팔꿈치로
4️⃣ 가방에 손소독 스프레이

※ 47주(11/15~21) 외래 1천 명당 독감 의심환자 41.1명, 5주 연속 증가 (질병관리청, 데일리안 11/29)

🔗 4번 크리넥스 안심손소독 스프레이 링크는 프로필에
👥 손 씻기 3초 컷인 친구 태그

#광고 #투표 #공감 #독감 #손씻기 #손소독제""",
    "products": [prod(1, SPR, N_SPR, "B")],
})

# ═════════ C · 상품소개 ═════════
NOTE = "11/30 쿠팡 검색 기준 · 가격은 바뀔 수 있어요"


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
    c_cover("일교차 15도 🌤️", "겹쳐 입는", "보온템", "BEST3", [LEG, ARM, BOT]),
    c_prod(1, "0232", LEG, "기모<br>레그워머", ["로벨스 한파용", "남녀공용", "다리에 끼우는 기모 토시"],
           ["💰 1만원대", "📦 로켓배송"]),
    c_prod(2, "0233", ARM, "기모<br>팔토시", ["타이트엔드 킬러웨일", "팔에 끼우는 워머", "2개 구성"],
           ["💰 1만원대", "📦 2개"]),
    c_prod(3, "0234", BOT, "미니<br>보온병", ["캐리보틀 이지보틀", "350ml 텀블러형", "가방에 쏙 미니 사이즈"],
           ["💰 1만원대", "📦 350ml"]),
    c_howto("0232~0234"),
], {
    "title": "겹쳐 입는 보온템 BEST3",
    "slot": 1,
    "caption": f"""{DISC}

일교차 15도 🌤️ 겹쳐 입는 보온템 BEST3

❤️구매 방법❤️
프로필 링크 클릭 → 품번 검색

1. 로벨스 한파용 남녀공용 기모 레그워머 💛 품번 0232
옷 안에 끼웠다 낮엔 쏙 빼는 다리 토시.

2. 타이트엔드 킬러웨일 기모 팔토시 워머 2개 💛 품번 0233
팔에 끼우는 기모 워머, 2개 구성.

3. 캐리보틀 이지보틀 보온병 텀블러 350ml 💛 품번 0234
가방에 넣기 좋은 350ml 미니 보온병.

✔ 30일 아침 영하 3~영상 7도, 낮 14~20도 — 일교차 15도 안팎

※ 날씨: 기상청 예보(이코노미톡뉴스·스페셜타임스 11/30)
※ {NOTE}

#광고 #쿠팡추천템 #생활용품 #레그워머 #팔토시 #보온병 #일교차""",
    "products": [prod(1, LEG, N_LEG, "C", "0232"), prod(2, ARM, N_ARM, "C", "0233"), prod(3, BOT, N_BOT, "C", "0234")],
})

write(DATE, "C2", [
    c_cover("독감 5주 연속↑ 🤧", "가방 속", "손 위생템", "BEST3", [SPR, TIS, MSK]),
    c_prod(1, "0235", SPR, "휴대용<br>손소독 스프레이", ["크리넥스 안심손소독", "15ml 미니 사이즈", "6개 구성 · 그린플로럴"],
           ["💰 1만원대", "📦 6개"]),
    c_prod(2, "0236", TIS, "손소독<br>티슈", ["아이프리 더클린", "에탄올 손소독 티슈", "휴대형"],
           ["💰 1만원대", "📦 휴대형"]),
    c_prod(3, "0237", MSK, "KF94<br>보건용 마스크", ["CLA 데일리", "대형 · 스킨베이지", "25매 × 4개 (100매)"],
           ["💰 1만원대", "📦 100매"]),
    c_howto("0235~0237"),
], {
    "title": "가방 속 손 위생템 BEST3",
    "slot": 2,
    "caption": f"""{DISC}

독감 5주 연속↑ 🤧 가방 속 손 위생템 BEST3

❤️구매 방법❤️
프로필 링크 클릭 → 품번 검색

1. 크리넥스 안심손소독 스프레이 15ml 6개 💛 품번 0235
가방·주머니에 넣는 15ml 미니 손소독 스프레이.

2. 아이프리 더클린 손소독티슈 휴대형 💛 품번 0236
물 없을 때 꺼내 쓰는 에탄올 손소독 티슈.

3. CLA 데일리 보건용 마스크 대형 KF94 100매 💛 품번 0237
25매 × 4개, 스킨베이지 컬러 KF94.

✔ 47주(11/15~21) 외래 1천 명당 독감 의심환자 41.1명 — 무료 예방접종 대상은 생후 6개월~14세·임신부·65세 이상

※ 독감 현황: 질병관리청 발표(데일리안 11/29)
※ {NOTE}

#광고 #쿠팡추천템 #생활용품 #손소독제 #손소독티슈 #KF94 #독감""",
    "products": [prod(1, SPR, N_SPR, "C", "0235"), prod(2, TIS, N_TIS, "C", "0236"), prod(3, MSK, N_MSK, "C", "0237")],
})
print("ok")
