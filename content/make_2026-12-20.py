"""2026-12-20(일, 특이한 상품의 날) 게시물 6개 → docs/posts/2026-12-20/{A,B,C,A2,B2,C2}
점심: 오늘 아침 최저 영하 9도·강원 남부 산지 30㎝ 이상 눈 → 집콕 '전기로 따뜻한' 특이템 / 퇴근길: 모레(22일) 동지, 밤이 가장 긴 날 → 긴 밤 숙면 특이템
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from templates import (A_CSS, AD, B_CSS, C_CSS, DISC, ROOT, a_slide, c_foot, c_prod, img, page, write)  # noqa: E402,F401

DATE = "2026-12-20"
DL = "2026.12.20 (일)"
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


SLIP, MAT, NECK = "9785759699", "9228078723", "9766707424"
MOON, EYE, PAT = "8371757446", "9150848951", "8374705438"
N_SLIP = "WAP 무선 온열 슬리퍼 충전식 (3단 온도조절)"
N_MAT = "Luminex 3단 온열 데스크 매트 (KC인증)"
N_NECK = "카프 충전식 무선 온열 목 어깨 마사지 베개 KF-WM110"
N_MOON = "SUNJIN 16색 감성 달 무드등 20cm + 리모컨"
N_EYE = "휴비딕 무선 C타입 수면 온열찜질 아이 마스크"
N_PAT = "슈가팜 천사의베개 천연 팥찜질팩"

# ═════════ A · 점심 12:00 — 오늘 아침 영하 9도, 강원 산지 많은 눈 ═════════
SRC1 = "출처: 세계일보(12/20)·아시아경제(12/19) — 기상청"
SRC1B = "출처: 세계일보(12/20) — 기상청"
n = 5
a1 = [
    a_slide(1, n, """<div class="tag">생활 · 날씨</div>
<h1>오늘 아침 영하 9도<br><span class="hl">강원 산지 30㎝ 눈</span></h1>
<p class="lead">꽁꽁 언 일요일, 나가기 싫은 날<br>전기로 따뜻해지는 집콕 특이템</p>""", SRC1, DL),
    a_slide(2, n, """<h2>오늘 <span class="hl">아침 기온</span></h2>
<div class="fig"><div><small>20일(일) 아침 전국</small><strong>-9~2도</strong></div><div><small>서울 · 인천 아침</small><strong>-5 · -6도</strong></div></div>
<div class="box">낮 최고도 <b class="hl">2~8도</b><br>대전·춘천 아침 영하 5도<br>하루 종일 쌀쌀한 일요일</div>""", SRC1, DL),
    a_slide(3, n, """<h2>강원·경북 <span class="hl">눈·비</span></h2>
<div class="fig"><div><small>강원 산지 적설</small><strong>5~20㎝</strong></div><div><small>경북 북동 산지</small><strong>5~15㎝</strong></div></div>
<div class="box">강원 남부 산지 많은 곳 <b class="hl">30㎝ 이상</b><br>강원 동해안 3~8㎝<br>부산·울산·경남 동부 내륙 비 5~40㎜</div>""", SRC1B, DL),
    a_slide(4, n, """<h2>전기 온열템 <span class="hl">쓰기 전 체크</span></h2>
<ul class="chk"><li><span class="hl">KC인증</span> 표시 있는지 확인</li><li>한 부위에 오래 대고 있으면<br><span class="hl">저온화상</span> 주의</li><li>잠들기 전·외출할 땐<br><span class="hl">전원 끄고</span> 플러그 빼기</li><li>충전식은 <span class="hl">정품 충전기</span>로</li></ul>""", "", DL),
    a_slide(5, n, f"""<h2>집콕 일요일 <span class="hl">온열 특이템</span></h2>
<ol class="prod"><li><b>1</b><img src="{img(SLIP)}"><div>무선 온열 슬리퍼<span>충전식 · 3단 온도조절</span></div></li>
<li><b>2</b><img src="{img(MAT)}"><div>온열 데스크 매트<span>마우스패드 겸 · 3단 · KC</span></div></li>
<li><b>3</b><img src="{img(NECK)}"><div>무선 온열 목 마사지 베개<span>충전식 · 카프 KF-WM110</span></div></li></ol>
<p class="lead" style="font-size:36px">🔗 프로필 링크 → 12/20 점심 ①~③</p>""", "", DL),
]
write(DATE, "A", a1, {
    "title": "오늘 아침 영하 9도, 강원 산지 30㎝ 눈",
    "slot": 1,
    "caption": f"""{DISC}

[생활뉴스] 오늘 아침 영하 9도 🥶 강원 산지 최대 30㎝ 눈

· 20일(일) 아침 최저 전국 -9~2도(서울 -5도, 인천 -6도, 대전·춘천 -5도), 낮 최고 2~8도
· 적설: 강원 산지 5~20㎝(강원 남부 산지 많은 곳 30㎝ 이상), 경북 북동 산지 5~15㎝, 강원 동해안 3~8㎝
· 비: 부산·울산·경남 동부 내륙과 경북 동해안·북동 산지 5~40㎜

✔ 전기 온열 제품은 KC인증 확인
✔ 한 부위에 오래 대면 저온화상 주의, 잠들기 전·외출할 땐 전원 끄기

🔗 집콕 온열 특이템 ①~③은 프로필 링크에 있어요
🛒 더 많은 특이템은 @0315_pick

출처: 세계일보(2026.12.20) — 기상청 / 아시아경제(2026.12.19) — 기상청

#광고 #생활뉴스 #오늘날씨 #영하권 #집콕 #온열슬리퍼 #겨울특이템""",
    "products": [prod(1, SLIP, N_SLIP, "A"), prod(2, MAT, N_MAT, "A"), prod(3, NECK, N_NECK, "A")],
})

# ═════════ A2 · 퇴근길 18:00 — 모레 동지, 밤이 가장 긴 날 ═════════
SRC2 = "출처: 위키트리(12/8) — 한국천문연구원"
SRC2B = "출처: 위키트리(12/8) — 국립민속박물관"
SRC2C = "출처: 위키트리(11/29)"
n = 5
a2 = [
    a_slide(1, n, """<div class="tag">생활 · 절기</div>
<h1>모레는 동지<br><span class="hl">1년 중 밤이 가장 긴 날</span></h1>
<p class="lead">22일(화) 오전 5시 50분 동지<br>긴 밤, 따뜻하게 푹 자는 특이템</p>""", SRC2, DL),
    a_slide(2, n, """<h2>올해 동지 <span class="hl">언제?</span></h2>
<div class="fig"><div><small>동지 날짜</small><strong>12/22(화)</strong></div><div><small>동지 시각</small><strong>오전 5:50</strong></div></div>
<div class="box">낮이 가장 짧고 <b class="hl">밤이 가장 긴</b> 날<br>한국천문연구원 달력자료 기준</div>""", SRC2, DL),
    a_slide(3, n, """<h2>올해는 <span class="hl">중동지</span></h2>
<ul class="chk"><li>올해 동지는 <span class="hl">음력 11월 14일</span></li><li>음력 11월 10일 안에 들면 <span class="hl">애동지</span><br>→ 올해는 애동지 아님</li><li>중동지라 <span class="hl">팥죽</span> 먹는 해</li></ul>""", SRC2B, DL),
    a_slide(4, n, """<h2>남은 팥죽 <span class="hl">보관법</span></h2>
<ul class="chk"><li><span class="hl">얕은 용기</span>에 나눠 빨리 식히기</li><li>조리 후 <span class="hl">2시간 안에</span> 냉장</li><li>냉장 <span class="hl">5도 이하</span><br>오래 둘 땐 냉동 <span class="hl">영하 18도 이하</span></li></ul>""", SRC2C, DL),
    a_slide(5, n, f"""<h2>가장 긴 밤 <span class="hl">숙면 특이템</span></h2>
<ol class="prod"><li><b>1</b><img src="{img(MOON)}"><div>16색 달 무드등 20cm<span>리모컨 · 침대 옆 수면등</span></div></li>
<li><b>2</b><img src="{img(EYE)}"><div>휴비딕 무선 온열 안대<span>C타입 충전 · 눈 찜질</span></div></li>
<li><b>3</b><img src="{img(PAT)}"><div>천연 팥찜질팩<span>동지엔 먹는 팥 말고 데우는 팥</span></div></li></ol>
<p class="lead" style="font-size:36px">🔗 프로필 링크 → 12/20 저녁 ①~③</p>""", "", DL),
]
write(DATE, "A2", a2, {
    "title": "모레는 동지, 1년 중 밤이 가장 긴 날",
    "slot": 2,
    "caption": f"""{DISC}

[생활뉴스] 모레(22일)는 동지 🌙 1년 중 밤이 가장 긴 날

· 2026년 동지는 12월 22일(화) 오전 5시 50분 (한국천문연구원 달력자료)
· 음력 11월 14일 → 중동지. 음력 11월 10일 안에 들어야 애동지 (국립민속박물관 설명)
· 남은 팥죽은 얕은 용기에 나눠 식혀 조리 후 2시간 안에 냉장(5도 이하), 오래 둘 땐 냉동(영하 18도 이하)

✔ 긴 밤엔 은은한 조명으로 분위기 전환
✔ 온열 제품은 오래 대고 있지 말고, 잠들 땐 꺼 두기

🔗 숙면 특이템 ①~③은 프로필 링크에 있어요
🛒 더 많은 특이템은 @0315_pick

출처: 위키트리(2026.12.8) — 한국천문연구원·국립민속박물관 / 위키트리(2026.11.29)

#광고 #생활뉴스 #동지 #동지팥죽 #달무드등 #온열안대 #팥찜질팩""",
    "products": [prod(1, MOON, N_MOON, "A"), prod(2, EYE, N_EYE, "A"), prod(3, PAT, N_PAT, "A")],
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


write(DATE, "B", [poll("영하 9도 일요일 🥶<br>집에서 제일 추운 곳은?", "20일 아침 전국 -9~2도 · 세계일보(기상청)",
                       [("화장실 바닥", "맨발로 들어가면 비명"), ("현관 앞", "택배 가지러 가기 싫음"),
                        ("책상 앞 손끝", "마우스 잡은 손이 얼음"), ("거실 바닥 발끝", "온열 슬리퍼 없인 못 걸어")], SLIP)], {
    "title": "영하 9도 일요일, 집에서 제일 추운 곳 투표",
    "slot": 1,
    "caption": f"""{DISC}

📊 영하 9도 일요일 🥶 집에서 제일 추운 곳은?
댓글에 번호로 투표해주세요!

1️⃣ 화장실 바닥
2️⃣ 현관 앞
3️⃣ 책상 앞 손끝
4️⃣ 거실 바닥 발끝

※ 20일(일) 아침 최저 전국 -9~2도, 강원 남부 산지 많은 곳 30㎝ 이상 눈 (세계일보 12/20, 기상청)

🔗 4번 WAP 무선 온열 슬리퍼 링크는 프로필에
👥 발 시렵다고 맨날 말하는 친구 태그

#광고 #투표 #공감 #오늘날씨 #영하권 #온열슬리퍼""",
    "products": [prod(1, SLIP, N_SLIP, "B")],
})

write(DATE, "B2", [poll("1년 중 가장 긴 밤 🌙<br>동지에 나는?", "22일(화) 동지 · 위키트리(한국천문연구원)",
                        [("팥죽 한 그릇", "올해는 중동지라 팥죽"), ("새알심만 골라 먹기", "팥은 양보할게"),
                         ("긴 밤 = 드라마 정주행", "밤새 몰아보기 각"), ("달 무드등 켜고 일찍 잠", "긴 밤은 꿀잠으로")], MOON)], {
    "title": "1년 중 가장 긴 밤, 동지에 나는 투표",
    "slot": 2,
    "caption": f"""{DISC}

📊 1년 중 가장 긴 밤 🌙 동지에 나는?
댓글에 번호로 투표해주세요!

1️⃣ 팥죽 한 그릇
2️⃣ 새알심만 골라 먹기
3️⃣ 긴 밤 = 드라마 정주행
4️⃣ 달 무드등 켜고 일찍 잠

※ 2026년 동지는 12월 22일(화) 오전 5시 50분, 음력 11월 14일이라 중동지 (위키트리 12/8, 한국천문연구원)

🔗 4번 SUNJIN 16색 달 무드등 링크는 프로필에
👥 팥죽에서 새알심만 골라 먹는 친구 태그

#광고 #투표 #공감 #동지 #동지팥죽 #달무드등""",
    "products": [prod(1, MOON, N_MOON, "B")],
})

# ═════════ C · 상품소개 ═════════
NOTE = "12/20 쿠팡 검색 기준 · 가격은 바뀔 수 있어요"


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
    c_cover("오늘 아침 영하 9도 🥶", "집콕 일요일", "온열 특이템", "BEST3", [SLIP, MAT, NECK]),
    c_prod(1, "0352", SLIP, "무선 온열<br>슬리퍼", ["충전식 무선 발열 실내화", "온도 3단 조절", "거실·주방 걸어다녀도 따뜻"],
           ["💰 5만원대", "🚀 로켓배송"]),
    c_prod(2, "0353", MAT, "온열<br>데스크 매트", ["책상 위에 까는 온열 매트", "마우스패드 겸용 · 3단 조절", "KC인증 · 재택·공부용"],
           ["💰 2만원대", "🚀 로켓배송"]),
    c_prod(3, "0354", NECK, "카프 무선 온열<br>목 마사지 베개", ["충전식 무선 온열 마사지기", "목·어깨에 대는 베개형", "소파에 기대 쉬는 날"],
           ["💰 3만원대", "🚀 로켓배송"]),
    c_howto("0352~0354"),
], {
    "title": "집콕 일요일 온열 특이템 BEST3",
    "slot": 1,
    "caption": f"""{DISC}

오늘 아침 영하 9도 🥶 집콕 일요일 온열 특이템 BEST3

❤️구매 방법❤️
프로필 링크 클릭 → 품번 검색

1. WAP 무선 온열 슬리퍼 충전식 💛 품번 0352
충전식 무선 발열 실내화, 온도 3단 조절. 로켓배송.

2. Luminex 3단 온열 데스크 매트 💛 품번 0353
책상 위에 까는 마우스패드 겸 온열 매트. KC인증.

3. 카프 충전식 무선 온열 목 어깨 마사지 베개 💛 품번 0354
목·어깨에 대는 베개형 온열 마사지기.

✔ 한 부위에 오래 대면 저온화상 주의, 잠들기 전엔 전원 끄기

※ 날씨: 세계일보(12/20) — 기상청
※ {NOTE}

#광고 #쿠팡추천템 #특이한상품 #온열슬리퍼 #온열매트 #목마사지기 #겨울특이템""",
    "products": [prod(1, SLIP, N_SLIP, "C", "0352"), prod(2, MAT, N_MAT, "C", "0353"), prod(3, NECK, N_NECK, "C", "0354")],
})

write(DATE, "C2", [
    c_cover("모레는 동지 🌙", "1년 중 가장 긴 밤", "숙면 특이템", "BEST3", [MOON, EYE, PAT]),
    c_prod(1, "0355", MOON, "16색 감성<br>달 무드등", ["진짜 달 같은 20cm 무드등", "리모컨으로 16색 변경", "침대 옆 수면등으로"],
           ["💰 2만원대", "🚀 로켓배송"]),
    c_prod(2, "0356", EYE, "휴비딕 무선<br>온열 안대", ["C타입 충전식 무선", "눈에 대는 온열 찜질 안대", "자기 전 눈 쉬는 시간"],
           ["💰 2만원대", "🚀 로켓배송"]),
    c_prod(3, "0357", PAT, "천사의베개<br>천연 팥찜질팩", ["팥을 채운 찜질팩", "데워서 쓰는 온찜질", "동지엔 먹는 팥 말고 데우는 팥"],
           ["💰 3만원대", "🚚 무료배송"]),
    c_howto("0355~0357"),
], {
    "title": "1년 중 가장 긴 밤 숙면 특이템 BEST3",
    "slot": 2,
    "caption": f"""{DISC}

모레는 동지 🌙 1년 중 가장 긴 밤, 숙면 특이템 BEST3

❤️구매 방법❤️
프로필 링크 클릭 → 품번 검색

1. SUNJIN 16색 감성 달 무드등 20cm + 리모컨 💛 품번 0355
리모컨으로 16색 바꾸는 달 모양 무드등. 로켓배송.

2. 휴비딕 무선 C타입 수면 온열찜질 아이 마스크 💛 품번 0356
C타입 충전식 무선 온열 안대.

3. 슈가팜 천사의베개 천연 팥찜질팩 💛 품번 0357
팥을 채워 데워 쓰는 찜질팩. 무료배송.

✔ 온열 제품은 오래 대고 있지 말고, 잠들 땐 꺼 두기

※ 동지: 위키트리(12/8) — 한국천문연구원
※ {NOTE}

#광고 #쿠팡추천템 #특이한상품 #동지 #달무드등 #온열안대 #팥찜질팩""",
    "products": [prod(1, MOON, N_MOON, "C", "0355"), prod(2, EYE, N_EYE, "C", "0356"), prod(3, PAT, N_PAT, "C", "0357")],
})
print("ok")
