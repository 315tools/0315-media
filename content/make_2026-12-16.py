"""2026-12-16(수, 특이한 상품의 날) 게시물 6개 → docs/posts/2026-12-16/{A,B,C,A2,B2,C2}
점심: 오늘 전국 비, 내일 전국 강풍, 토요일 아침 최저 영하 9도 → 바람 막는 방한 특이템 / 퇴근길: 연말모임·홈파티 언급량 급증 → 홈파티 특이템
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from templates import (A_CSS, AD, B_CSS, C_CSS, DISC, ROOT, a_slide, c_foot, c_prod, img, page, write)  # noqa: E402,F401

DATE = "2026-12-16"
DL = "2026.12.16 (수)"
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


HAT, EAR, BALA = "8417130990", "6802154928", "8384438668"
POT, PENG, BAND = "9193011512", "9533379520", "9807988303"
N_HAT = "기모 방풍 방한 털모자"
N_EAR = "K2 Safety 듀얼 방한 귀마개"
N_BALA = "라세르 겨울 방한 기모 바라클라바"
N_POT = "루루이즈 초콜릿 치즈 퐁듀 머그 퐁듀팟"
N_PENG = "팝콘게임즈 펭귄파티 보드게임 (2026 신버전)"
N_BAND = "하트플로우 크리스마스 파티 머리띠 5종 세트"

# ═════════ A · 점심 12:00 — 오늘 비, 내일 강풍, 토요일 영하 9도 ═════════
SRC1 = "출처: 세계일보·공감신문(12/16) — 기상청"
n = 5
a1 = [
    a_slide(1, n, """<div class="tag">생활 · 날씨</div>
<h1>비 그치면 강풍<br><span class="hl">토 영하 9도까지</span></h1>
<p class="lead">오늘 전국 비 · 내일 강한 바람<br>토요일 아침 최저 영하 9도~영상 2도</p>""", SRC1, DL),
    a_slide(2, n, """<h2>비 <span class="hl">얼마나</span> 오나</h2>
<div class="fig"><div><small>수도권</small><strong>5~20㎜</strong></div><div><small>제주</small><strong>10~60㎜</strong></div></div>
<div class="box">충남·호남·부산·울산·경남 5~30㎜<br>비는 <b class="hl">내일 정오 무렵</b>까지<br>강원 산지는 눈 3~10㎝</div>""", SRC1, DL),
    a_slide(3, n, """<h2>내일(목) <span class="hl">강풍</span></h2>
<div class="fig"><div><small>전국 대부분</small><strong>초속 15m</strong></div><div><small>동해안</small><strong>20m 이상</strong></div></div>
<div class="box">순간풍속 기준 · 전국 15m 안팎<br>동해안은 강원·경북 동해안<br>강원·경북 일부 산지는 <b class="hl">25m 이상</b></div>""", SRC1, DL),
    a_slide(4, n, """<h2>아침 기온 <span class="hl">뚝</span></h2>
<ul class="chk"><li>17일(목) 아침 <span class="hl">1~8도</span></li><li>18일(금) 아침 <span class="hl">영하 4~영상 4도</span></li><li>19일(토) 아침 <span class="hl">영하 9~영상 2도</span></li><li>그늘진 길·경사로 <span class="hl">살얼음 주의</span></li></ul>""", SRC1, DL),
    a_slide(5, n, f"""<h2>찬바람 <span class="hl">막는</span> 방한템</h2>
<ol class="prod"><li><b>1</b><img src="{img(HAT)}"><div>방풍 방한 털모자<span>기모 · 귀까지 덮는 귀달이</span></div></li>
<li><b>2</b><img src="{img(EAR)}"><div>듀얼 방한 귀마개<span>K2 Safety · 뒤로 두르는 형</span></div></li>
<li><b>3</b><img src="{img(BALA)}"><div>기모 바라클라바<span>라세르 · 머리부터 목까지</span></div></li></ol>
<p class="lead" style="font-size:36px">🔗 프로필 링크 → 12/16 점심 ①~③</p>""", "", DL),
]
write(DATE, "A", a1, {
    "title": "오늘 전국 비, 내일 강풍, 토요일 아침 최저 영하 9도",
    "slot": 1,
    "caption": f"""{DISC}

[생활뉴스] 비 그치면 강풍, 토요일 아침 영하 9도까지 🌬️

· 비: 17일(목) 정오 무렵까지. 수도권 5~20㎜, 충남·호남·부산·울산·경남 5~30㎜, 제주 10~60㎜
· 눈: 강원 산지 3~10㎝, 북부 산지 15㎝ 이상 쌓이는 곳도
· 17일(목) 바람: 전국 대부분 순간풍속 초속 15m 안팎, 강원·경북 동해안 초속 20m 이상
· 아침 최저: 17일 1~8도 → 18일 영하 4도~영상 4도(서울 영하 1도) → 19일 영하 9도~영상 2도

✔ 이면도로·경사로·그늘진 길은 살얼음 주의
✔ 눈 오는 지역은 출발 전 교통 상황 확인, 월동장비 챙기기
✔ 내일 오전까지 우산 챙기고, 바람 막는 옷차림으로

🔗 찬바람 막는 방한템 ①~③은 프로필 링크에 있어요
🛒 더 많은 특이템은 @0315_pick

출처: 세계일보·공감신문(2026.12.16) — 기상청 예보

#광고 #생활뉴스 #날씨 #강풍 #한파 #방한용품 #귀달이모자""",
    "products": [prod(1, HAT, N_HAT, "A"), prod(2, EAR, N_EAR, "A"), prod(3, BALA, N_BALA, "A")],
})

# ═════════ A2 · 퇴근길 18:00 — 연말모임·홈파티 언급량 증가 ═════════
SRC2 = "출처: 청년일보(12/13)·주간한국(12/14)·뉴스핌(12/4)"
n = 5
a2 = [
    a_slide(1, n, """<div class="tag">생활 · 트렌드</div>
<h1>올 연말 홈파티<br><span class="hl">언급 46% 늘었다</span></h1>
<p class="lead">파티룸 플랫폼 언급은 줄고<br>집에서 즐기는 모임이 대세</p>""", SRC2, DL),
    a_slide(2, n, """<h2>11월 <span class="hl">언급량</span> 비교</h2>
<div class="fig"><div><small>연말모임</small><strong>+52%</strong></div><div><small>홈파티</small><strong>+46%</strong></div></div>
<div class="box">연말모임 2만7686 → 4만2151건<br>홈파티 2만2612 → 3만2959건<br>지난해 같은 기간 대비 · 썸트렌드</div>""", SRC2, DL),
    a_slide(3, n, """<h2>어디서 <span class="hl">준비</span>하나</h2>
<div class="fig"><div><small>1위 코스트코</small><strong>1390건</strong></div><div><small>2위 다이소</small><strong>1140건</strong></div></div>
<div class="box">홈파티와 함께 언급된 브랜드<br>1년 새 코스트코 <b class="hl">3.5배</b>, 다이소 <b class="hl">2.7배</b></div>""", SRC2, DL),
    a_slide(4, n, """<h2>편의점도 <span class="hl">홈파티</span></h2>
<ul class="chk"><li>CU 플래터(모둠 안주) 매출 <span class="hl">+652.6%</span><br>1~11월, 전년 동기 대비</li><li>GS25 작년 12월 케이크 매출<br>1~11월 월평균보다 <span class="hl">+177.5%</span></li><li>GS25 작년 12월 와인 매출<br>1~11월 월평균보다 <span class="hl">+80.3%</span></li></ul>""", SRC2, DL),
    a_slide(5, n, f"""<h2>분위기 살리는 <span class="hl">홈파티템</span></h2>
<ol class="prod"><li><b>1</b><img src="{img(POT)}"><div>초콜릿·치즈 퐁듀팟<span>루루이즈 · 머그잔 모양</span></div></li>
<li><b>2</b><img src="{img(PENG)}"><div>펭귄파티 보드게임<span>팝콘게임즈 · 2026 신버전</span></div></li>
<li><b>3</b><img src="{img(BAND)}"><div>파티 머리띠 5종 세트<span>하트플로우 · 산타·루돌프·리본</span></div></li></ol>
<p class="lead" style="font-size:36px">🔗 프로필 링크 → 12/16 저녁 ①~③</p>""", "", DL),
]
write(DATE, "A2", a2, {
    "title": "올 연말 홈파티 언급량 46% 증가",
    "slot": 2,
    "caption": f"""{DISC}

[생활뉴스] 올 연말은 파티룸 대신 홈파티 🎄 온라인 언급 46% 증가

· 11월 '연말모임' 언급량 4만2151건, 지난해 같은 기간보다 52% 증가 (썸트렌드)
· '홈파티' 언급량 3만2959건, 46% 증가
· 홈파티와 함께 언급된 브랜드 1위 코스트코 1390건, 2위 다이소 1140건
· CU 플래터(모둠 안주) 매출 올해 1~11월 전년 동기 대비 652.6% 증가
· GS25 지난해 12월 케이크 매출은 1~11월 월평균보다 177.5%, 와인은 80.3% 높아

✔ 언급량은 온라인 게시물 분석이라 실제 모임 수와는 다를 수 있어요
✔ 음식은 각자 한 가지씩 맡으면 준비가 가벼워요
✔ 촛불을 쓸 땐 자리 비우지 않기, 아이 손 닿지 않게

🔗 홈파티템 ①~③은 프로필 링크에 있어요
🛒 더 많은 특이템은 @0315_pick

출처: 청년일보(2026.12.13), 주간한국(2026.12.14), 뉴스핌(2026.12.4)

#광고 #생활뉴스 #홈파티 #연말모임 #크리스마스 #송년회 #보드게임""",
    "products": [prod(1, POT, N_POT, "A"), prod(2, PENG, N_PENG, "A"), prod(3, BAND, N_BAND, "A")],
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


write(DATE, "B", [poll("칼바람 부는 출근길 🌬️<br>나의 생존법은?", "내일(목) 전국 대부분 순간풍속 초속 15m 안팎 · 기상청",
                       [("패딩 모자 푹", "앞은 안 보여도 OK"), ("목도리로 얼굴 둘둘", "눈만 내놓기"),
                        ("그냥 맞는다", "머리는 이미 포기"), ("귀달이 모자", "귀까지 완전 방어")], HAT)], {
    "title": "칼바람 출근길 생존법 투표",
    "slot": 1,
    "caption": f"""{DISC}

📊 칼바람 부는 출근길 🌬️ 나의 생존법은?
댓글에 번호로 투표해주세요!

1️⃣ 패딩 모자 푹
2️⃣ 목도리로 얼굴 둘둘
3️⃣ 그냥 맞는다
4️⃣ 귀달이 모자

※ 17일(목) 전국 대부분 순간풍속 초속 15m 안팎, 19일(토) 아침 최저 영하 9도~영상 2도 (기상청 예보, 공감신문 12/16)

🔗 4번 기모 방풍 방한 털모자 링크는 프로필에
👥 내일 머리 산발될 친구 태그

#광고 #투표 #공감 #출근길 #강풍 #귀달이모자""",
    "products": [prod(1, HAT, N_HAT, "B")],
})

write(DATE, "B2", [poll("연말 홈파티 🎄<br>이것만은 꼭 있어야 해!", "11월 '홈파티' 언급량 작년보다 46% 증가 · 썸트렌드",
                        [("배달 음식 한 상", "요리는 사장님께"), ("크리스마스 케이크", "촛불 끄고 사진부터"),
                         ("보드게임 한 판", "지는 사람이 설거지"), ("초콜릿 퐁듀", "딸기 푹 찍기")], POT)], {
    "title": "홈파티 필수템 투표",
    "slot": 2,
    "caption": f"""{DISC}

📊 연말 홈파티 🎄 이것만은 꼭 있어야 해!
댓글에 번호로 투표해주세요!

1️⃣ 배달 음식 한 상
2️⃣ 크리스마스 케이크
3️⃣ 보드게임 한 판
4️⃣ 초콜릿 퐁듀

※ 11월 '홈파티' 온라인 언급량 3만2959건, 지난해 같은 기간보다 46% 증가 (썸트렌드, 청년일보 12/13)

🔗 4번 루루이즈 퐁듀팟 링크는 프로필에
👥 올해 홈파티 같이 할 친구 태그

#광고 #투표 #공감 #홈파티 #연말모임 #초콜릿퐁듀""",
    "products": [prod(1, POT, N_POT, "B")],
})

# ═════════ C · 상품소개 ═════════
NOTE = "12/16 쿠팡 검색 기준 · 가격은 바뀔 수 있어요"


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
    c_cover("토요일 아침 영하 9도까지 🌬️", "칼바람 막는", "방한 특이템", "BEST3", [HAT, EAR, BALA]),
    c_prod(1, "0328", HAT, "방풍 방한<br>털모자", ["기모 안감 귀달이 모자", "귀와 볼 옆까지 덮는 모양", "바람 부는 날 외출용"],
           ["💰 9천원대", "🚀 로켓배송"]),
    c_prod(2, "0329", EAR, "듀얼<br>방한 귀마개", ["K2 Safety", "머리 뒤로 두르는 형태", "모자와 같이 쓰기 편한 모양"],
           ["💰 7천원대", "🚀 로켓배송"]),
    c_prod(3, "0330", BALA, "기모<br>바라클라바", ["라세르", "머리·얼굴·목을 한 번에", "자전거·산책·등산 때"],
           ["💰 9천원대", "🚀 로켓배송"]),
    c_howto("0328~0330"),
], {
    "title": "칼바람 막는 방한 특이템 BEST3",
    "slot": 1,
    "caption": f"""{DISC}

토요일 아침 영하 9도까지 🌬️ 칼바람 막는 방한 특이템 BEST3

❤️구매 방법❤️
프로필 링크 클릭 → 품번 검색

1. 기모 방풍 방한 털모자 💛 품번 0328
귀까지 덮는 귀달이 모자.

2. K2 Safety 듀얼 방한 귀마개 💛 품번 0329
머리 뒤로 둘러 모자와 같이 쓰기 편한 모양.

3. 라세르 겨울 방한 기모 바라클라바 💛 품번 0330
머리·얼굴·목을 한 번에 감싸는 타입.

✔ 17일(목) 전국 대부분 순간풍속 초속 15m 안팎, 19일(토) 아침 최저 영하 9도~영상 2도

※ 날씨: 기상청 예보(공감신문 12/16)
※ {NOTE}

#광고 #쿠팡추천템 #방한용품 #귀달이모자 #귀마개 #바라클라바 #특이템""",
    "products": [prod(1, HAT, N_HAT, "C", "0328"), prod(2, EAR, N_EAR, "C", "0329"), prod(3, BALA, N_BALA, "C", "0330")],
})

write(DATE, "C2", [
    c_cover("크리스마스까지 9일 🎄", "분위기 사는", "홈파티 특이템", "BEST3", [POT, PENG, BAND]),
    c_prod(1, "0331", POT, "초콜릿·치즈<br>퐁듀팟", ["루루이즈", "머그잔 모양 미니 퐁듀", "아래 초를 켜 따뜻하게"],
           ["💰 1만원대", "🚀 로켓배송"]),
    c_prod(2, "0332", PENG, "펭귄파티<br>보드게임", ["팝콘게임즈 2026 신버전", "카드로 즐기는 파티게임", "모임에서 한 판"],
           ["💰 1만원대", "🚀 로켓배송"]),
    c_prod(3, "0333", BAND, "파티 머리띠<br>5종 세트", ["하트플로우", "산타·루돌프·왕리본 5개", "단체 사진 찍을 때"],
           ["💰 1만원대", "🚀 로켓배송"]),
    c_howto("0331~0333"),
], {
    "title": "분위기 사는 홈파티 특이템 BEST3",
    "slot": 2,
    "caption": f"""{DISC}

크리스마스까지 9일 🎄 분위기 사는 홈파티 특이템 BEST3

❤️구매 방법❤️
프로필 링크 클릭 → 품번 검색

1. 루루이즈 초콜릿 치즈 퐁듀 머그 퐁듀팟 💛 품번 0331
머그잔 모양 미니 퐁듀. 촛불 쓸 땐 자리 비우지 않기!

2. 팝콘게임즈 펭귄파티 보드게임 (2026 신버전) 💛 품번 0332
카드로 즐기는 파티게임.

3. 하트플로우 크리스마스 파티 머리띠 5종 세트 💛 품번 0333
산타·루돌프·왕리본, 단체 사진용으로.

✔ 11월 '홈파티' 온라인 언급량은 지난해 같은 기간보다 46% 늘었어요

※ 출처: 청년일보(12/13) — 썸트렌드
※ {NOTE}

#광고 #쿠팡추천템 #홈파티 #크리스마스 #퐁듀 #보드게임 #파티머리띠""",
    "products": [prod(1, POT, N_POT, "C", "0331"), prod(2, PENG, N_PENG, "C", "0332"), prod(3, BAND, N_BAND, "C", "0333")],
})
print("ok")
