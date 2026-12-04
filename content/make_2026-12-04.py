"""2026-12-04(금, 식품의 날) 게시물 6개 → docs/posts/2026-12-03/{A,B,C,A2,B2,C2}
점심: 11월 소비자물가 2.7%, 신선식품 7.4%↓(채소·과일 하락) → 값 내린 제철 채소 / 퇴근길: 주말 전국 겨울비 최대 60㎜ → 비 오는 날 집콕 메뉴
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from templates import (A_CSS, AD, B_CSS, C_CSS, DISC, ROOT, a_slide, c_foot, c_prod, img, page, write)  # noqa: E402,F401

DATE = "2026-12-04"
DL = "2026.12.04 (금)"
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


TOM, PAP, CAB = "327206043", "4792356812", "2233944989"
KIM, SUJ, TTK = "8791689287", "344966218", "7062849301"
N_TOM = "충남오감 세도농협 GAP 인증 대추방울토마토"
N_PAP = "파프리카 혼합 2입 (빨강+노랑)"
N_CAB = "국내산 알배기 배추"
N_KIM = "조선전골 통통 새우 김치전 (냉동) 600g"
N_SUJ = "칠갑농산 감자수제비 2인분"
N_TTK = "석관동떡볶이 오리지날맛 밀떡 (냉동) 520g"

# ═════════ A · 점심 12:00 — 11월 물가, 채소·과일 내렸다 ═════════
SRC1 = "출처: 국가데이터처 11월 소비자물가동향(12/2) · 파이낸셜뉴스·뉴스핌(12/2)"
n = 5
a1 = [
    a_slide(1, n, """<div class="tag">생활 · 물가</div>
<h1>11월 장바구니<br><span class="hl">채소값 내렸다</span></h1>
<p class="lead">신선식품 1년 전보다 7.4%↓<br>소비자물가는 2.7%↑</p>""", SRC1, DL),
    a_slide(2, n, """<h2>11월 <span class="hl">소비자물가</span></h2>
<div class="fig"><div><small>전체 물가</small><strong>2.7%↑</strong></div><div><small>신선식품</small><strong>7.4%↓</strong></div></div>
<div class="box">상승률 <b class="hl">석 달 연속 둔화</b><br>가공식품은 <b class="hl">3.2%↑</b></div>""", SRC1, DL),
    a_slide(3, n, """<h2>채소·과일 <span class="hl">하락</span></h2>
<div class="fig"><div><small>신선채소</small><strong>13.5%↓</strong></div><div><small>신선과실</small><strong>9.1%↓</strong></div></div>
<div class="box">1년 전 같은 달과 비교<br>신선어개(생선·조개)는 <b class="hl">4.5%↑</b></div>""", SRC1, DL),
    a_slide(4, n, """<h2>많이 내린 <span class="hl">품목</span></h2>
<ul class="chk"><li>파프리카 <span class="hl">29.4%↓</span></li><li>토마토 <span class="hl">28%↓</span></li><li>배추 <span class="hl">27.4%↓</span></li><li>사과 <span class="hl">16.3%↓</span></li></ul>""", "출처: 파이낸셜뉴스(12/2) — 국가데이터처 11월 소비자물가동향", DL),
    a_slide(5, n, f"""<h2>값 내린 <span class="hl">채소 장보기</span></h2>
<ol class="prod"><li><b>1</b><img src="{img(TOM)}"><div>대추방울토마토<span>세도농협 · GAP 인증</span></div></li>
<li><b>2</b><img src="{img(PAP)}"><div>파프리카 2입<span>빨강+노랑 혼합</span></div></li>
<li><b>3</b><img src="{img(CAB)}"><div>알배기 배추<span>국내산 · 쌈·겉절이용</span></div></li></ol>
<p class="lead" style="font-size:36px">🔗 프로필 링크 → 12/4 점심 ①~③</p>""", "", DL),
]
write(DATE, "A", a1, {
    "title": "11월 소비자물가 2.7%, 신선식품 7.4% 하락",
    "slot": 1,
    "caption": f"""{DISC}

[생활뉴스] 11월 장바구니, 채소값 내렸다 🥬 신선식품 1년 전보다 7.4%↓

· 11월 소비자물가 1년 전보다 2.7% 상승, 석 달 연속 둔화
· 신선식품지수 7.4% 하락 — 신선채소 13.5%↓, 신선과실 9.1%↓
· 파프리카 29.4%, 토마토 28%, 배추 27.4%, 사과 16.3% 내려
· 반면 가공식품 3.2%, 신선어개 4.5% 올라

✔ 이번 주 장보기는 값 내린 채소·과일 위주로
✔ 가공식품보다 제철 채소로 집밥 한 끼

🔗 값 내린 채소 ①~③은 프로필 링크에 있어요
🛒 더 많은 장보기템은 @0315_pick

출처: 국가데이터처 2026년 11월 소비자물가동향(2026.12.02), 파이낸셜뉴스·뉴스핌(2026.12.02)

#광고 #생활뉴스 #물가 #장바구니 #채소 #방울토마토 #파프리카""",
    "products": [prod(1, TOM, N_TOM, "A"), prod(2, PAP, N_PAP, "A"), prod(3, CAB, N_CAB, "A")],
})

# ═════════ A2 · 퇴근길 18:00 — 주말 전국 겨울비 ═════════
SRC2 = "출처: 경향신문·뉴스핌·위키트리(12/3) — 기상청"
n = 5
a2 = [
    a_slide(1, n, """<div class="tag">생활 · 날씨</div>
<h1>주말 전국<br><span class="hl">겨울비 최대 60㎜</span></h1>
<p class="lead">토요일 오전 서쪽부터<br>낮에는 전국으로</p>""", SRC2, DL),
    a_slide(2, n, """<h2>5일(토) <span class="hl">비</span></h2>
<div class="fig"><div><small>수도권·강원·충청 등</small><strong>10~60㎜</strong></div><div><small>부산·경남 등</small><strong>5~30㎜</strong></div></div>
<div class="box">토요일 밤~일요일 새벽 중부 등<br><b class="hl">시간당 10~20㎜</b> · 돌풍·천둥번개</div>""", SRC2, DL),
    a_slide(3, n, """<h2>비 와도 <span class="hl">포근</span></h2>
<div class="fig"><div><small>6일(일) 아침</small><strong>6~17도</strong></div><div><small>6일(일) 낮</small><strong>12~21도</strong></div></div>
<div class="box">따뜻한 남서풍에<br>평년보다 <b class="hl">5~10도 높아</b></div>""", SRC2, DL),
    a_slide(4, n, """<h2>주말 <span class="hl">체크</span></h2>
<ul class="chk"><li>토요일 외출엔 <span class="hl">우산</span> 필수</li><li>순간풍속 <span class="hl">시속 55㎞</span> 안팎 강풍</li><li>7일(월) 남부·제주 <span class="hl">강한 비</span></li><li>강원 산지는 <span class="hl">눈</span> 가능성</li></ul>""", SRC2, DL),
    a_slide(5, n, f"""<h2>비 오는 날 <span class="hl">집콕 메뉴</span></h2>
<ol class="prod"><li><b>1</b><img src="{img(KIM)}"><div>새우 김치전<span>조선전골 · 냉동 600g</span></div></li>
<li><b>2</b><img src="{img(SUJ)}"><div>감자수제비<span>칠갑농산 · 2인분</span></div></li>
<li><b>3</b><img src="{img(TTK)}"><div>밀떡 떡볶이<span>석관동떡볶이 · 오리지날</span></div></li></ol>
<p class="lead" style="font-size:36px">🔗 프로필 링크 → 12/4 저녁 ①~③</p>""", "", DL),
]
write(DATE, "A2", a2, {
    "title": "주말 전국 겨울비 최대 60㎜, 기온은 평년보다 높아",
    "slot": 2,
    "caption": f"""{DISC}

[생활뉴스] 주말 전국 겨울비 ☔ 토요일 최대 60㎜

· 5일(토) 오전 서쪽부터 비, 낮에는 전국으로 확대
· 서울·인천·경기, 강원, 충청, 전북, 경북 북부, 제주 10~60㎜
· 5일 밤~6일 새벽 중부 등 시간당 10~20㎜, 돌풍·천둥번개
· 5일 순간풍속 시속 55㎞ 안팎(산지 70㎞)
· 따뜻한 남서풍에 기온은 평년보다 5~10도 높아, 6일(일) 낮 12~21도
· 7일(월) 남부·제주 강한 비, 강원 산지는 눈 가능성

✔ 토요일 외출엔 우산 챙기기, 강풍에 시설물 주의
✔ 비 오는 주말엔 집에서 따뜻한 한 끼

🔗 비 오는 날 집콕 메뉴 ①~③은 프로필 링크에 있어요
🛒 더 많은 먹거리는 @0315_pick

출처: 경향신문·뉴스핌·위키트리(2026.12.03) — 기상청 예보

#광고 #생활뉴스 #날씨 #주말날씨 #겨울비 #김치전 #집콕""",
    "products": [prod(1, KIM, N_KIM, "A"), prod(2, SUJ, N_SUJ, "A"), prod(3, TTK, N_TTK, "A")],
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


write(DATE, "B", [poll("채소값 내렸다!<br>먼저 담을 건? 🛒", "11월 신선식품 1년 전보다 7.4%↓ · 국가데이터처",
                       [("그래도 고기부터", "채소는 거들 뿐"), ("과일 한 박스", "사과·귤 쟁이기"),
                        ("라면·과자", "결국 늘 사던 것"), ("대추방울토마토", "씻어서 바로 간식")], TOM)], {
    "title": "장바구니 첫 품목 투표",
    "slot": 1,
    "caption": f"""{DISC}

📊 채소값 내렸다! 장바구니에 먼저 담을 건? 🛒
댓글에 번호로 투표해주세요!

1️⃣ 그래도 고기부터
2️⃣ 과일 한 박스
3️⃣ 라면·과자
4️⃣ 대추방울토마토

※ 11월 신선식품지수 1년 전보다 7.4% 하락, 토마토 28% 하락 (국가데이터처, 파이낸셜뉴스 12/2)

🔗 4번 세도농협 대추방울토마토 링크는 프로필에
👥 장 보러 가면 과자만 담는 친구 태그

#광고 #투표 #공감 #장바구니 #물가 #방울토마토""",
    "products": [prod(1, TOM, N_TOM, "B")],
})

write(DATE, "B2", [poll("주말에 비 온대요!<br>비 오는 날 땡기는 건? ☔", "5일(토) 전국 비, 많은 곳 60㎜ · 기상청",
                        [("짬뽕 배달", "국물은 진리"), ("컵라면", "창밖 보면서 후루룩"),
                         ("그냥 이불 속", "먹는 것보다 잠"), ("바삭한 김치전", "빗소리엔 부침개")], KIM)], {
    "title": "비 오는 날 메뉴 투표",
    "slot": 2,
    "caption": f"""{DISC}

📊 주말에 비 온대요! 비 오는 날 땡기는 건? ☔
댓글에 번호로 투표해주세요!

1️⃣ 짬뽕 배달
2️⃣ 컵라면
3️⃣ 그냥 이불 속
4️⃣ 바삭한 김치전

※ 5일(토) 서울·경기·강원·충청 등 10~60㎜ (기상청 예보, 경향신문·뉴스핌 12/3)

🔗 4번 조선전골 새우 김치전 링크는 프로필에
👥 비만 오면 전 부치자는 친구 태그

#광고 #투표 #공감 #주말날씨 #비오는날 #김치전""",
    "products": [prod(1, KIM, N_KIM, "B")],
})

# ═════════ C · 상품소개 ═════════
NOTE = "12/4 쿠팡 검색 기준 · 가격은 바뀔 수 있어요"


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
    c_cover("채소값 내렸다 🥬", "값 내린", "채소", "BEST3", [TOM, PAP, CAB]),
    c_prod(1, "0256", TOM, "대추<br>방울토마토", ["세도농협 대추방울토마토", "GAP 인증", "씻어서 바로 간식"],
           ["💰 1만원 이하", "📦 로켓배송"]),
    c_prod(2, "0257", PAP, "파프리카<br>2입", ["빨강+노랑 혼합", "샐러드·볶음용", "1~2인 가구 소량"],
           ["💰 1만원 이하", "📦 로켓배송"]),
    c_prod(3, "0258", CAB, "알배기<br>배추", ["국내산 알배기", "쌈·겉절이·배춧국", "소량 구매"],
           ["💰 1만원 이하", "📦 로켓배송"]),
    c_howto("0256~0258"),
], {
    "title": "값 내린 채소 BEST3",
    "slot": 1,
    "caption": f"""{DISC}

채소값 내렸다 🥬 값 내린 채소 BEST3

❤️구매 방법❤️
프로필 링크 클릭 → 품번 검색

1. 충남오감 세도농협 GAP 인증 대추방울토마토 💛 품번 0256
씻어서 바로 먹는 간식·도시락용.

2. 파프리카 혼합 2입 (빨강+노랑) 💛 품번 0257
샐러드·볶음에 딱 필요한 만큼.

3. 국내산 알배기 배추 💛 품번 0258
쌈·겉절이·배춧국까지.

✔ 11월 신선채소 1년 전보다 13.5%↓ — 파프리카 29.4%, 토마토 28%, 배추 27.4% 하락

※ 물가: 국가데이터처 11월 소비자물가동향(파이낸셜뉴스 12/2)
※ {NOTE}

#광고 #쿠팡추천템 #식품 #장보기 #방울토마토 #파프리카 #알배추""",
    "products": [prod(1, TOM, N_TOM, "C", "0256"), prod(2, PAP, N_PAP, "C", "0257"), prod(3, CAB, N_CAB, "C", "0258")],
})

write(DATE, "C2", [
    c_cover("주말 전국 겨울비 ☔", "비 오는 날", "집콕 메뉴", "BEST3", [KIM, SUJ, TTK]),
    c_prod(1, "0259", KIM, "새우<br>김치전", ["조선전골 통통 새우 김치전", "데우기만 하면 끝", "냉동 600g"],
           ["💰 1만원대", "📦 로켓프레시"]),
    c_prod(2, "0260", SUJ, "감자<br>수제비", ["칠갑농산 감자수제비", "뜨끈한 국물 한 그릇", "2인분"],
           ["💰 1만원 이하", "📦 로켓배송"]),
    c_prod(3, "0261", TTK, "밀떡<br>떡볶이", ["석관동떡볶이 오리지날", "쫄깃한 밀떡", "냉동 520g"],
           ["💰 1만원 이하", "📦 로켓프레시"]),
    c_howto("0259~0261"),
], {
    "title": "비 오는 날 집콕 메뉴 BEST3",
    "slot": 2,
    "caption": f"""{DISC}

주말 전국 겨울비 ☔ 비 오는 날 집콕 메뉴 BEST3

❤️구매 방법❤️
프로필 링크 클릭 → 품번 검색

1. 조선전골 통통 새우 김치전 (냉동) 600g 💛 품번 0259
빗소리엔 부침개, 데우기만 하면 끝.

2. 칠갑농산 감자수제비 2인분 💛 품번 0260
뜨끈한 국물 한 그릇.

3. 석관동떡볶이 오리지날맛 밀떡 (냉동) 520g 💛 품번 0261
주말 분식은 떡볶이.

✔ 5일(토) 전국 비, 서울·경기·강원·충청 등 10~60㎜

※ 날씨: 기상청 예보(경향신문·뉴스핌 12/3)
※ {NOTE}

#광고 #쿠팡추천템 #식품 #비오는날 #김치전 #수제비 #떡볶이""",
    "products": [prod(1, KIM, N_KIM, "C", "0259"), prod(2, SUJ, N_SUJ, "C", "0260"), prod(3, TTK, N_TTK, "C", "0261")],
})
print("ok")
