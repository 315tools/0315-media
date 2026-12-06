"""2026-12-06(일, 특이한 상품의 날) 게시물 6개 → docs/posts/2026-12-06/{A,B,C,A2,B2,C2}
점심: 일요일 전국 비·남부 돌풍·천둥 → 비 오는 날 특이템 / 퇴근길: 크리스마스 케이크 3만~4만원대·사전예약 마감 → 집에서 만드는 케이크 특이템
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from templates import (A_CSS, AD, B_CSS, C_CSS, DISC, ROOT, a_slide, c_foot, c_prod, img, page, write)  # noqa: E402,F401

DATE = "2026-12-06"
DL = "2026.12.06 (일)"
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




UMB, SHOE, HAT = "8096736390", "9289341960", "7360313604"
KIT, TURN, PICK = "9220931247", "5642944418", "9784092173"
N_UMB = "일상HO감 4세대 초대형 3단우산 (카라비너)"
N_SHOE = "에이치지비 신발방수커버 레인슈즈 장화형 (투명)"
N_HAT = "뷰스트 핸즈프리 모자 양우산 빅사이즈 95cm"
N_KIT = "크리스마스 트리 케이크 만들기 키트 (노생크림)"
N_TURN = "이홈베이킹 케익돌림판 + 스패출러 2p + 스크레이퍼 3종 세트"
N_PICK = "메리멜팅 크리스마스 케이크 픽 50개입"

# ═════════ A · 점심 12:00 — 일요일 전국 비, 남부 돌풍·천둥 ═════════
SRC1 = "출처: 톱스타뉴스·머니투데이(12/6) — 기상청"
n = 5
a1 = [
    a_slide(1, n, """<div class="tag">생활 · 날씨</div>
<h1>일요일<br><span class="hl">전국 비</span></h1>
<p class="lead">남부·제주 돌풍·천둥번개<br>기온은 평년보다 높아</p>""", SRC1, DL),
    a_slide(2, n, """<h2>오늘 <span class="hl">전국 기온</span></h2>
<div class="fig"><div><small>아침 최저</small><strong>6~16도</strong></div><div><small>낮 최고</small><strong>11~20도</strong></div></div>
<div class="box">서울 <b class="hl">9~14도</b> · 부산 <b class="hl">15~17도</b><br>제주 낮 <b class="hl">24도</b>까지</div>""", SRC1, DL),
    a_slide(3, n, """<h2>오늘 <span class="hl">예상 비</span></h2>
<div class="fig"><div><small>제주도</small><strong>10~60㎜</strong></div><div><small>남부 일부</small><strong>5~40㎜</strong></div></div>
<div class="box">남부·제주 <b class="hl">시간당 10~20㎜</b><br>수도권·강원 내륙 <b class="hl">5㎜ 미만</b></div>""", SRC1, DL),
    a_slide(4, n, """<h2>오늘 <span class="hl">이것도 체크</span></h2>
<ul class="chk"><li>순간풍속 <span class="hl">초속 15m</span> 안팎, 산지 20m</li><li>충남권 오전 <span class="hl">짙은 안개</span></li><li>동해안 <span class="hl">너울</span> 방파제 넘을 수도</li><li>비는 <span class="hl">월·화요일</span>에도 이어져</li></ul>""", SRC1, DL),
    a_slide(5, n, f"""<h2>비 오는 날 <span class="hl">특이템</span></h2>
<ol class="prod"><li><b>1</b><img src="{img(UMB)}"><div>장우산만 한 3단우산<span>일상HO감 · 카라비너</span></div></li>
<li><b>2</b><img src="{img(SHOE)}"><div>신발에 씌우는 장화<span>에이치지비 · 방수커버</span></div></li>
<li><b>3</b><img src="{img(HAT)}"><div>머리에 쓰는 우산<span>뷰스트 · 95cm</span></div></li></ol>
<p class="lead" style="font-size:36px">🔗 프로필 링크 → 12/6 점심 ①~③</p>""", "", DL),
]
write(DATE, "A", a1, {
    "title": "일요일 전국 비, 남부·제주 돌풍·천둥번개",
    "slot": 1,
    "caption": f"""{DISC}

[생활뉴스] 일요일 전국 비 ☔ 남부·제주는 돌풍·천둥번개

· 6일(일) 아침 최저 6~16도, 낮 최고 11~20도 — 평년보다 높아
· 서울 9~14도, 부산 15~17도, 제주 낮 24도
· 예상 강수량: 제주도 10~60㎜, 광주·전남·부산·울산·경남 5~40㎜
· 수도권·강원 내륙은 5㎜ 미만
· 남부·제주 시간당 10~20㎜, 돌풍·천둥번개
· 순간풍속 초속 15m 안팎(산지 20m 안팎)
· 비는 월·화요일(7~8일)에도 이어져

✔ 바람 강한 곳은 우산 꼭 쥐고, 미끄러운 길 조심
✔ 충남권 오전 짙은 안개 — 운전 주의

🔗 비 오는 날 특이템 ①~③은 프로필 링크에 있어요
🛒 더 많은 특이템은 @0315_pick

출처: 톱스타뉴스·머니투데이(2026.12.06) — 기상청 예보

#광고 #생활뉴스 #날씨 #비소식 #우산 #신발방수커버 #특이템""",
    "products": [prod(1, UMB, N_UMB, "A"), prod(2, SHOE, N_SHOE, "A"), prod(3, HAT, N_HAT, "A")],
})

# ═════════ A2 · 퇴근길 18:00 — 크리스마스 케이크 3만~4만원대 ═════════
SRC2 = "출처: 지디넷코리아(11/21)·세계일보(11/23)"
n = 5
a2 = [
    a_slide(1, n, """<div class="tag">생활 · 소비</div>
<h1>크리스마스 케이크<br><span class="hl">3만~4만원대</span></h1>
<p class="lead">앱 사전예약하면<br>브랜드 따라 최대 23%↓</p>""", SRC2, DL),
    a_slide(2, n, """<h2>정상가 → <span class="hl">예약가</span></h2>
<div class="fig"><div><small>배스킨라빈스</small><strong>2만3900원</strong></div><div><small>뚜레쥬르</small><strong>3만400원</strong></div></div>
<div class="box">배스킨 정상가 <b class="hl">3만1000원</b><br>뚜레쥬르 <b class="hl">3만8000원</b> · 쿠폰 시 2만7400원</div>""", SRC2, DL),
    a_slide(3, n, """<h2>4만원대 <span class="hl">케이크</span></h2>
<div class="fig"><div><small>파리바게뜨</small><strong>3만3600원</strong></div><div><small>투썸플레이스</small><strong>3만7800원</strong></div></div>
<div class="box">둘 다 정상가 <b class="hl">4만2000원</b><br>파리바게뜨 자체 앱 <b class="hl">최대 30%</b> 할인</div>""", SRC2, DL),
    a_slide(4, n, """<h2>사전예약 <span class="hl">마감일</span></h2>
<ul class="chk"><li>스타벅스 <span class="hl">12월 11일</span>까지</li><li>배스킨라빈스 <span class="hl">12월 15일</span>까지</li><li>파리바게뜨 <span class="hl">12월 19일</span>까지</li><li>투썸 <span class="hl">20일</span> · 뚜레쥬르 <span class="hl">22일</span>까지</li></ul>""", SRC2, DL),
    a_slide(5, n, f"""<h2>집에서 만드는 <span class="hl">특이템</span></h2>
<ol class="prod"><li><b>1</b><img src="{img(KIT)}"><div>트리 케이크 키트<span>생크림 없이 30분</span></div></li>
<li><b>2</b><img src="{img(TURN)}"><div>케이크 돌림판 세트<span>이홈베이킹 · 스패출러</span></div></li>
<li><b>3</b><img src="{img(PICK)}"><div>크리스마스 케이크 픽<span>메리멜팅 · 50개입</span></div></li></ol>
<p class="lead" style="font-size:36px">🔗 프로필 링크 → 12/6 저녁 ①~③</p>""", "", DL),
]
write(DATE, "A2", a2, {
    "title": "크리스마스 케이크 3만~4만원대, 사전예약 마감 시작",
    "slot": 2,
    "caption": f"""{DISC}

[생활뉴스] 크리스마스 케이크 3만~4만원대 🎂 사전예약 마감 체크

· 주요 브랜드 케이크 정상가 3만~4만원대
· 앱 사전예약하면 브랜드에 따라 최대 23% 저렴
· 배스킨라빈스 3만1000원 → 2만3900원
· 뚜레쥬르 3만8000원 → 3만400원(멤버십 쿠폰 시 2만7400원)
· 파리바게뜨 4만2000원 → 3만3600원(자체 앱 최대 30%)
· 투썸플레이스 4만2000원 → 3만7800원
· 예약 마감: 스타벅스 11일, 배스킨라빈스 15일, 파리바게뜨 19일, 투썸 20일, 뚜레쥬르 22일

✔ 같은 케이크도 앱·쿠폰 따라 가격이 달라요
✔ 직접 만들기도 방법 — 생크림 없는 키트면 30분

🔗 집에서 만드는 케이크 특이템 ①~③은 프로필 링크에 있어요
🛒 더 많은 특이템은 @0315_pick

출처: 지디넷코리아(2026.11.21)·세계일보(2026.11.23)

#광고 #생활뉴스 #크리스마스케이크 #사전예약 #홈베이킹 #케이크만들기 #특이템""",
    "products": [prod(1, KIT, N_KIT, "A"), prod(2, TURN, N_TURN, "A"), prod(3, PICK, N_PICK, "A")],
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





write(DATE, "B", [poll("일요일 전국 비 ☔<br>내 운동화 지키는 법은?", "남부·제주 돌풍·천둥번개, 시간당 10~20㎜ · 기상청",
                       [("그냥 젖는다", "말리면 되지 뭐"), ("비닐봉지 씌우기", "생활의 지혜"),
                        ("오늘은 슬리퍼", "양말은 포기"), ("신발 방수커버 씌우기", "신발 위에 장화처럼")], SHOE)], {
    "title": "비 오는 날 운동화 지키기 투표",
    "slot": 1,
    "caption": f"""{DISC}

📊 일요일 전국 비 ☔ 내 운동화 지키는 법은?
댓글에 번호로 투표해주세요!

1️⃣ 그냥 젖는다
2️⃣ 비닐봉지 씌우기
3️⃣ 오늘은 슬리퍼
4️⃣ 신발 방수커버 씌우기

※ 6일 전국 비, 남부·제주 시간당 10~20㎜·돌풍·천둥번개 (기상청 예보, 톱스타뉴스 12/6)

🔗 4번 에이치지비 신발방수커버 링크는 프로필에
👥 새 운동화 산 친구 태그

#광고 #투표 #공감 #비 #운동화 #신발방수커버""",
    "products": [prod(1, SHOE, N_SHOE, "B")],
})

write(DATE, "B2", [poll("케이크 3만~4만원대 🎂<br>올해 크리스마스는?", "주요 브랜드 정상가 3만~4만원대 · 지디넷코리아",
                        [("브랜드 케이크 사전예약", "앱 할인 꼭 챙김"), ("편의점·마트 케이크", "가성비로 간다"),
                         ("케이크 대신 치킨", "크리스마스엔 치킨"), ("집에서 트리 케이크 만들기", "키트로 30분")], KIT)], {
    "title": "올해 크리스마스 케이크 투표",
    "slot": 2,
    "caption": f"""{DISC}

📊 케이크 3만~4만원대 🎂 올해 크리스마스는?
댓글에 번호로 투표해주세요!

1️⃣ 브랜드 케이크 사전예약
2️⃣ 편의점·마트 케이크
3️⃣ 케이크 대신 치킨
4️⃣ 집에서 트리 케이크 만들기

※ 주요 브랜드 크리스마스 케이크 정상가 3만~4만원대, 사전예약 시 최대 23% 저렴 (지디넷코리아 11/21)

🔗 4번 크리스마스 트리 케이크 만들기 키트 링크는 프로필에
👥 같이 케이크 만들 친구 태그

#광고 #투표 #공감 #크리스마스 #크리스마스케이크 #홈베이킹""",
    "products": [prod(1, KIT, N_KIT, "B")],
})

# ═════════ C · 상품소개 ═════════
NOTE = "12/6 쿠팡 검색 기준 · 가격은 바뀔 수 있어요"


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
    c_cover("일요일 전국 비 ☔", "비 오는 날", "특이템", "BEST3", [UMB, SHOE, HAT]),
    c_prod(1, "0268", UMB, "초대형<br>3단우산", ["일상HO감 4세대 3단우산", "장우산보다 큰 크기", "카라비너로 가방에 걸기"],
           ["💰 1만원대", "📦 로켓배송"]),
    c_prod(2, "0269", SHOE, "신발<br>방수커버", ["에이치지비 레인슈즈", "장화형 · 투명", "신발 위에 씌우기"],
           ["💰 1만원 이하", "📦 로켓배송"]),
    c_prod(3, "0270", HAT, "핸즈프리<br>모자 우산", ["뷰스트 모자 양우산", "빅사이즈 95cm", "두 손이 자유롭게"],
           ["💰 1만원 이하", "📦 로켓배송"]),
    c_howto("0268~0270"),
], {
    "title": "비 오는 날 특이템 BEST3",
    "slot": 1,
    "caption": f"""{DISC}

일요일 전국 비 ☔ 비 오는 날 특이템 BEST3

❤️구매 방법❤️
프로필 링크 클릭 → 품번 검색

1. 일상HO감 4세대 초대형 3단우산 💛 품번 0268
장우산보다 큰 3단우산, 카라비너로 가방에 걸어요.

2. 에이치지비 신발방수커버 레인슈즈 장화형 💛 품번 0269
신발 위에 씌우는 투명 장화형 커버.

3. 뷰스트 핸즈프리 모자 양우산 95cm 💛 품번 0270
머리에 쓰는 우산, 두 손이 자유로워요.

✔ 6일 전국 비, 남부·제주 돌풍·천둥번개, 7~8일에도 비

※ 날씨: 기상청 예보(톱스타뉴스 12/6)
※ {NOTE}

#광고 #쿠팡추천템 #특이한상품 #3단우산 #신발방수커버 #우산모자 #비오는날""",
    "products": [prod(1, UMB, N_UMB, "C", "0268"), prod(2, SHOE, N_SHOE, "C", "0269"), prod(3, HAT, N_HAT, "C", "0270")],
})

write(DATE, "C2", [
    c_cover("케이크 3만~4만원대 🎂", "집에서 만드는", "케이크템", "BEST3", [KIT, TURN, PICK]),
    c_prod(1, "0271", KIT, "트리 케이크<br>키트", ["크리스마스 트리 케이크", "생크림 없이", "30분 완성"],
           ["💰 1만원 이하", "🎄 트리 모양"]),
    c_prod(2, "0272", TURN, "케이크<br>돌림판 세트", ["이홈베이킹 케익돌림판", "스패출러 2p", "스크레이퍼 3종"],
           ["💰 1만원대", "📦 로켓배송"]),
    c_prod(3, "0273", PICK, "크리스마스<br>케이크 픽", ["메리멜팅 케이크 픽", "50개입", "꽂기만 하면 완성"],
           ["💰 1만원 이하", "📦 로켓배송"]),
    c_howto("0271~0273"),
], {
    "title": "집에서 만드는 크리스마스 케이크템 BEST3",
    "slot": 2,
    "caption": f"""{DISC}

케이크 3만~4만원대 🎂 집에서 만드는 케이크템 BEST3

❤️구매 방법❤️
프로필 링크 클릭 → 품번 검색

1. 크리스마스 트리 케이크 만들기 키트 💛 품번 0271
생크림 없이 30분, 트리 모양 케이크.

2. 이홈베이킹 케익돌림판 + 스패출러 2p + 스크레이퍼 3종 💛 품번 0272
돌려가며 크림 바르는 돌림판 세트.

3. 메리멜팅 크리스마스 케이크 픽 50개입 💛 품번 0273
꽂기만 하면 크리스마스 분위기.

✔ 주요 브랜드 크리스마스 케이크 정상가 3만~4만원대

※ 케이크 가격: 지디넷코리아(11/21)·세계일보(11/23)
※ {NOTE}

#광고 #쿠팡추천템 #특이한상품 #크리스마스케이크 #케이크만들기 #홈베이킹 #크리스마스""",
    "products": [prod(1, KIT, N_KIT, "C", "0271"), prod(2, TURN, N_TURN, "C", "0272"), prod(3, PICK, N_PICK, "C", "0273")],
})
print("ok")
