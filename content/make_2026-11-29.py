"""2026-11-29(일, 특이한 상품의 날) 게시물 6개 → docs/posts/2026-11-29/{A,B,C,A2,B2,C2}
점심: 일요일 아침 전날보다 5~10도 뚝·강풍·빙판길 → 휴일 방한 특이템 / 퇴근길: 강원 영동·경북 건조특보 → 건조·정전기 특이템
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from templates import (A_CSS, AD, B_CSS, C_CSS, DISC, ROOT, a_slide, c_foot, c_prod, img, page, write)  # noqa: E402,F401

DATE = "2026-11-29"
DL = "2026.11.29 (일)"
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




HOOD, MASK, PAD = "9172103639", "9251255050", "8675886558"
KEY, GLV, SOCK = "8376043393", "47082", "9741652917"
N_HOOD = "블레오 빅 후드 입는 담요 (150cm 특대형)"
N_MASK = "플로우민 올인원 방한마스크 1+1"
N_PAD = "고씨네 3M 논슬립 신발 미끄럼방지 밑창 패드"
N_KEY = "위즈맥스 2세대 정전기 방지 키홀더 (블루+핑크)"
N_GLV = "에코터치 모이스쳐라이징 겔 글로브"
N_SOCK = "비타플렉스 뒤꿈치 각질케어 보습양말"

# ═════════ A · 점심 12:00 — 일요일 아침 기온 뚝 ═════════
SRC1 = "출처: 머니투데이(11/28·29)·톱스타뉴스(11/29) — 기상청"
n = 5
a1 = [
    a_slide(1, n, """<div class="tag">생활 · 날씨</div>
<h1>이불 밖은<br><span class="hl">강추위</span></h1>
<p class="lead">오늘(29일) 아침 기온<br>전날보다 5~10도 뚝</p>""", SRC1, DL),
    a_slide(2, n, """<h2>오늘 <span class="hl">서울 기온</span></h2>
<div class="fig"><div><small>아침 최저</small><strong>-1도</strong></div><div><small>낮 최고</small><strong>8도</strong></div></div>
<div class="box">전국 아침 <b class="hl">-5~4도</b> · 낮 <b class="hl">6~12도</b><br>대관령 아침 <b class="hl">-7도</b></div>""", SRC1, DL),
    a_slide(3, n, """<h2>바람 <span class="hl">강해요</span></h2>
<div class="fig"><div><small>전국 대부분 순간풍속</small><strong>55km/h</strong></div><div><small>산지</small><strong>70km/h</strong></div></div>
<div class="box">일부 해안·제주는<br>순간풍속 <b class="hl">70km/h 이상</b></div>""", SRC1, DL),
    a_slide(4, n, """<h2>외출 전 <span class="hl">이것 조심</span></h2>
<ul class="chk"><li>바람에 <span class="hl">체감온도</span> 더 낮아요</li><li>내린 비·눈이 얼어 <span class="hl">빙판길</span></li><li>교량·고가·터널 입구 <span class="hl">살얼음</span></li><li>미세먼지는 전국 <span class="hl">'좋음'</span></li></ul>""", SRC1, DL),
    a_slide(5, n, f"""<h2>휴일 <span class="hl">방한 특이템</span></h2>
<ol class="prod"><li><b>1</b><img src="{img(HOOD)}"><div>입는 후드 담요<span>블레오 · 150cm 특대형</span></div></li>
<li><b>2</b><img src="{img(MASK)}"><div>올인원 방한마스크<span>플로우민 · 1+1</span></div></li>
<li><b>3</b><img src="{img(PAD)}"><div>신발 미끄럼방지 패드<span>고씨네 · 3M 논슬립</span></div></li></ol>
<p class="lead" style="font-size:36px">🔗 프로필 링크 → 11/29 점심 ①~③</p>""", "", DL),
]
write(DATE, "A", a1, {
    "title": "일요일 아침 기온 5~10도 뚝, 강풍에 빙판길 주의",
    "slot": 1,
    "caption": f"""{DISC}

[생활뉴스] 이불 밖은 강추위 🥶 아침 기온 전날보다 5~10도 뚝

· 29일(일) 아침 최저 영하 5~영상 4도, 낮 최고 6~12도 — 서울은 -1~8도
· 전국 대부분 아침 기온이 전날보다 5~10도가량 낮아요 (대관령 아침 -7도)
· 바람: 전국 대부분 순간풍속 55km/h 안팎, 산지 70km/h 안팎, 일부 해안·제주 70km/h 이상 — 체감온도는 더 낮아요
· 내린 비·눈이 얼어 빙판길·도로 살얼음 — 교량·고가도로·터널 진출입로 조심
· 미세먼지는 전국 '좋음'

✔ 외출할 땐 얼굴·목까지 따뜻하게
✔ 그늘진 길·다리 위는 천천히

🔗 휴일 방한 특이템 ①~③은 프로필 링크에 있어요
🛒 더 많은 특이템은 @0315_pick

출처: 머니투데이(2026.11.28·29)·톱스타뉴스(2026.11.29) — 기상청 예보

#광고 #생활뉴스 #날씨 #한파 #빙판길 #입는담요 #방한마스크""",
    "products": [prod(1, HOOD, N_HOOD, "A"), prod(2, MASK, N_MASK, "A"), prod(3, PAD, N_PAD, "A")],
})

# ═════════ A2 · 퇴근길 18:00 — 건조특보 ═════════
SRC2 = "출처: 톱스타뉴스·머니투데이(11/29) — 기상청"
n = 5
a2 = [
    a_slide(1, n, """<div class="tag">생활 · 날씨</div>
<h1>바짝 마른<br><span class="hl">건조특보</span></h1>
<p class="lead">강풍까지 겹쳐<br>작은 불씨도 조심</p>""", SRC2, DL),
    a_slide(2, n, """<h2>건조특보 <span class="hl">지역</span></h2>
<ul class="chk"><li><span class="hl">강원 영동</span></li><li>경북 북부 <span class="hl">동해안</span></li><li>경북 <span class="hl">북동 산지</span></li></ul>
<div class="box">강풍에 작은 불씨가<br><b class="hl">큰 불</b>로 번질 수 있어요</div>""", SRC2, DL),
    a_slide(3, n, """<h2>내일(30일) <span class="hl">기온</span></h2>
<div class="fig"><div><small>아침 최저</small><strong>-4~7도</strong></div><div><small>낮 최고</small><strong>13~19도</strong></div></div>
<div class="box">낮부터 기온 올라<br>일교차 <b class="hl">15도</b> 안팎</div>""", SRC2, DL),
    a_slide(4, n, """<h2>건조한 날 <span class="hl">챙길 것</span></h2>
<ul class="chk"><li>야외에선 <span class="hl">불씨</span> 확인</li><li>물 <span class="hl">자주</span> 마시기</li><li>손·발 <span class="hl">보습</span> 챙기기</li><li>아침·낮 <span class="hl">옷차림</span> 조절</li></ul>""", SRC2, DL),
    a_slide(5, n, f"""<h2>건조한 날 <span class="hl">특이템</span></h2>
<ol class="prod"><li><b>1</b><img src="{img(KEY)}"><div>정전기 방지 키홀더<span>위즈맥스 · 2세대</span></div></li>
<li><b>2</b><img src="{img(GLV)}"><div>보습 겔 장갑<span>에코터치 · 모이스쳐라이징</span></div></li>
<li><b>3</b><img src="{img(SOCK)}"><div>뒤꿈치 보습양말<span>비타플렉스 · 각질케어</span></div></li></ol>
<p class="lead" style="font-size:36px">🔗 프로필 링크 → 11/29 저녁 ①~③</p>""", "", DL),
]
write(DATE, "A2", a2, {
    "title": "강원 영동·경북 건조특보, 내일은 일교차 15도",
    "slot": 2,
    "caption": f"""{DISC}

[생활뉴스] 바짝 마른 날씨 🍂 건조특보에 강풍까지

· 건조특보: 강원 영동, 경북 북부 동해안·북동 산지
· 강한 바람에 작은 불씨도 큰 불로 번질 수 있어요 — 야외 불씨 조심
· 내일(30일) 아침 최저 영하 4~영상 7도, 낮 최고 13~19도
· 낮부터 기온이 올라 일교차 15도 안팎

✔ 물 자주 마시고 손·발 보습 챙기기
✔ 아침엔 따뜻하게, 낮엔 한 겹 벗기 쉽게

🔗 건조한 날 특이템 ①~③은 프로필 링크에 있어요
🛒 더 많은 특이템은 @0315_pick

출처: 톱스타뉴스(2026.11.29)·머니투데이(2026.11.29) — 기상청 예보

#광고 #생활뉴스 #날씨 #건조특보 #일교차 #정전기 #보습""",
    "products": [prod(1, KEY, N_KEY, "A"), prod(2, GLV, N_GLV, "A"), prod(3, SOCK, N_SOCK, "A")],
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


write(DATE, "B", [poll("추운 일요일,<br>이불 밖 탈출법은? 🥶", "아침 기온 전날보다 5~10도 뚝 · 기상청",
                       [("알람 5번 끄고 나감", "결국 지각 직전"), ("전기장판 끄면 강제 기상", "냉정한 결단"),
                        ("안 나감", "오늘은 휴일이니까"), ("이불째 입고 나감", "입는 후드 담요")], HOOD)], {
    "title": "이불 밖 탈출 방법 투표",
    "slot": 1,
    "caption": f"""{DISC}

📊 추운 일요일, 이불 밖 탈출법은? 🥶
댓글에 번호로 투표해주세요!

1️⃣ 알람 5번 끄고 나감
2️⃣ 전기장판 끄면 강제 기상
3️⃣ 안 나감
4️⃣ 이불째 입고 나감

※ 29일 전국 대부분 아침 기온 전날보다 5~10도가량 낮고, 서울 아침 -1도 (기상청 예보, 머니투데이 11/29)

🔗 4번 블레오 빅 후드 입는 담요 링크는 프로필에
👥 이불 밖이 제일 무서운 친구 태그

#광고 #투표 #공감 #이불밖은위험해 #한파 #입는담요""",
    "products": [prod(1, HOOD, N_HOOD, "B")],
})

write(DATE, "B2", [poll("건조한 겨울,<br>제일 싫은 순간은? ⚡", "강원 영동·경북 건조특보 · 기상청",
                        [("입술 터질 때", "립밤 어디 갔지"), ("손등 갈라질 때", "핸드크림 3통째"),
                         ("뒤꿈치 각질", "스타킹 걸림"), ("문고리 정전기", "따끔! 매일 깜짝")], KEY)], {
    "title": "건조한 겨울 싫은 순간 투표",
    "slot": 2,
    "caption": f"""{DISC}

📊 건조한 겨울, 제일 싫은 순간은? ⚡
댓글에 번호로 투표해주세요!

1️⃣ 입술 터질 때
2️⃣ 손등 갈라질 때
3️⃣ 뒤꿈치 각질
4️⃣ 문고리 정전기

※ 29일 강원 영동, 경북 북부 동해안·북동 산지에 건조특보 (기상청 예보, 톱스타뉴스 11/29)

🔗 4번 위즈맥스 정전기 방지 키홀더 링크는 프로필에
👥 정전기 맨날 당하는 친구 태그

#광고 #투표 #공감 #건조특보 #정전기 #겨울""",
    "products": [prod(1, KEY, N_KEY, "B")],
})

# ═════════ C · 상품소개 ═════════
NOTE = "11/29 쿠팡 검색 기준 · 가격은 바뀔 수 있어요"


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
    c_cover("이불 밖은 강추위 🥶", "휴일", "방한 특이템", "BEST3", [HOOD, MASK, PAD]),
    c_prod(1, "0226", HOOD, "입는<br>후드 담요", ["블레오 빅 후드 담요", "150cm 특대형", "이불째 입고 다니기"],
           ["💰 1만원대", "📦 특대형"]),
    c_prod(2, "0227", MASK, "올인원<br>방한마스크", ["플로우민", "얼굴·목까지 덮는 형태", "1+1 구성"],
           ["💰 1만원 미만", "📦 2개"]),
    c_prod(3, "0228", PAD, "신발 미끄럼<br>방지 패드", ["고씨네 3M 논슬립", "밑창에 붙이는 패드", "구두·신발 바닥용"],
           ["💰 5천원대", "📦 접착식"]),
    c_howto("0226~0228"),
], {
    "title": "휴일 방한 특이템 BEST3",
    "slot": 1,
    "caption": f"""{DISC}

이불 밖은 강추위 🥶 휴일 방한 특이템 BEST3

❤️구매 방법❤️
프로필 링크 클릭 → 품번 검색

1. 블레오 빅 후드 입는 담요 (150cm 특대형) 💛 품번 0226
이불째 입고 집 안 돌아다니기.

2. 플로우민 올인원 방한마스크 1+1 💛 품번 0227
칼바람 부는 날 얼굴·목까지 덮는 방한마스크.

3. 고씨네 3M 논슬립 신발 미끄럼방지 밑창 패드 💛 품번 0228
신발 밑창에 붙이는 논슬립 패드.

✔ 29일 전국 아침 기온 전날보다 5~10도가량 낮고, 빙판길·도로 살얼음 주의

※ 날씨: 기상청 예보(머니투데이 11/28·29, 톱스타뉴스 11/29)
※ {NOTE}

#광고 #쿠팡추천템 #특이한상품 #입는담요 #방한마스크 #미끄럼방지 #겨울템""",
    "products": [prod(1, HOOD, N_HOOD, "C", "0226"), prod(2, MASK, N_MASK, "C", "0227"), prod(3, PAD, N_PAD, "C", "0228")],
})

write(DATE, "C2", [
    c_cover("건조특보 ⚡", "건조한 날", "특이템", "BEST3", [KEY, GLV, SOCK]),
    c_prod(1, "0229", KEY, "정전기 방지<br>키홀더", ["위즈맥스 2세대", "열쇠고리형", "블루+핑크 세트"],
           ["💰 8천원대", "📦 2개"]),
    c_prod(2, "0230", GLV, "보습<br>겔 장갑", ["에코터치", "모이스쳐라이징 겔 글로브", "손에 끼우는 겔 장갑"],
           ["💰 1만원대", "📦 손 관리"]),
    c_prod(3, "0231", SOCK, "뒤꿈치<br>보습양말", ["비타플렉스", "뒤꿈치 실리콘 패드", "각질케어 양말"],
           ["💰 7천원대", "📦 뒤꿈치"]),
    c_howto("0229~0231"),
], {
    "title": "건조한 날 특이템 BEST3",
    "slot": 2,
    "caption": f"""{DISC}

건조특보 ⚡ 건조한 날 특이템 BEST3

❤️구매 방법❤️
프로필 링크 클릭 → 품번 검색

1. 위즈맥스 2세대 정전기 방지 키홀더 (블루+핑크) 💛 품번 0229
열쇠고리로 달고 다니는 정전기 방지 키홀더.

2. 에코터치 모이스쳐라이징 겔 글로브 💛 품번 0230
손 관리용 보습 겔 장갑.

3. 비타플렉스 뒤꿈치 각질케어 보습양말 💛 품번 0231
뒤꿈치에 실리콘 패드가 닿는 보습양말.

✔ 29일 강원 영동, 경북 북부 동해안·북동 산지 건조특보 — 30일은 일교차 15도 안팎

※ 날씨: 기상청 예보(톱스타뉴스·머니투데이 11/29)
※ {NOTE}

#광고 #쿠팡추천템 #특이한상품 #정전기 #보습장갑 #보습양말 #건조""",
    "products": [prod(1, KEY, N_KEY, "C", "0229"), prod(2, GLV, N_GLV, "C", "0230"), prod(3, SOCK, N_SOCK, "C", "0231")],
})
print("ok")
