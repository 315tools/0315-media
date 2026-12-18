"""2026-12-18(금, 식품의 날) 게시물 6개 → docs/posts/2026-12-18/{A,B,C,A2,B2,C2}
점심: 토요일 아침 영하 8도 + 붕어빵 한 개 1000원 → 집에서 데우는 냉동 겨울간식 / 퇴근길: 방어 도매가 29% 하락, 광어보다 싸져 → 방어회
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from templates import (A_CSS, AD, B_CSS, C_CSS, DISC, ROOT, a_slide, c_foot, c_prod, img, page, write)  # noqa: E402,F401

DATE = "2026-12-18"
DL = "2026.12.18 (금)"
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


BUNG, BIBI, HOTTEOK = "7548360292", "7843102798", "8885691370"
BANG, CHO, WASA = "9840091558", "2774692", "9031447921"
N_BUNG = "오뚜기 꼬리까지 가득 찬 팥붕어빵 (냉동)"
N_BIBI = "비비고 슈크림 붕어빵 300g + 단팥 300g"
N_HOTTEOK = "사옹원 옛날꿀호떡 (냉동)"
N_BANG = "우람농수산 제철 대방어 필렛 500g (8kg 이상)"
N_CHO = "해찬들 새콤달콤 초고추장"
N_WASA = "고래미 키자미 와사비 100g"

# ═════════ A · 점심 12:00 — 주말 영하 8도, 붕어빵 한 개 1000원 ═════════
SRC1 = "출처: 이투데이(12/17) — 기상청"
SRC1B = "출처: 데일리안(12/12) — aT"
SRC1C = "출처: 키즈맘(12/14)·경기일보(11/9)"
n = 5
a1 = [
    a_slide(1, n, """<div class="tag">생활 · 먹거리</div>
<h1>토요일 아침 영하 8도<br><span class="hl">붕어빵은 한 개 천원</span></h1>
<p class="lead">추운 주말, 길거리 간식값은 올랐고<br>집에서 데워 먹는 간식이 뜬다</p>""", SRC1, DL),
    a_slide(2, n, """<h2>주말 아침 <span class="hl">최저기온</span></h2>
<div class="fig"><div><small>19일(토) 전국</small><strong>-8~3도</strong></div><div><small>19일(토) 서울</small><strong>영하 4도</strong></div></div>
<div class="box">토요일 서울 낮 최고도 <b class="hl">1도</b><br>일요일은 전국 -5~4도<br>남부·동해안부터 비 또는 눈</div>""", SRC1, DL),
    a_slide(3, n, """<h2>붕어빵 <span class="hl">한 개 천원</span> 시대</h2>
<div class="fig"><div><small>서울 노점(12/11)</small><strong>2개 2천원</strong></div><div><small>국산 붉은 팥</small><strong>평년 +35%</strong></div></div>
<div class="box">몇 개씩 묶어 천원 하던 붕어빵<br>이제는 <b class="hl">한 개에 800~1000원</b><br>팥 40kg 중도매가 63만4800원(11/9)</div>""", SRC1B, DL),
    a_slide(4, n, """<h2>집에서 <span class="hl">데워 먹는</span> 겨울간식</h2>
<ul class="chk"><li>이마트24 냉동분식 매출<br>12/4~10 <span class="hl">1·2위가 붕어빵</span></li><li>GS25 겨울간식 매출(10/1~25)<br>전년보다 <span class="hl">85.6% 증가</span></li><li>데울 땐 <span class="hl">포장지 조리법</span>대로<br>전자레인지·에어프라이어 시간 확인</li></ul>""", SRC1C, DL),
    a_slide(5, n, f"""<h2>집에서 즐기는 <span class="hl">겨울간식</span></h2>
<ol class="prod"><li><b>1</b><img src="{img(BUNG)}"><div>오뚜기 팥붕어빵<span>꼬리까지 가득 찬 · 냉동</span></div></li>
<li><b>2</b><img src="{img(BIBI)}"><div>비비고 붕어빵 2종<span>슈크림 300g + 단팥 300g</span></div></li>
<li><b>3</b><img src="{img(HOTTEOK)}"><div>사옹원 옛날꿀호떡<span>데워 먹는 냉동 호떡</span></div></li></ol>
<p class="lead" style="font-size:36px">🔗 프로필 링크 → 12/18 점심 ①~③</p>""", "", DL),
]
write(DATE, "A", a1, {
    "title": "토요일 아침 영하 8도, 붕어빵은 한 개 천원",
    "slot": 1,
    "caption": f"""{DISC}

[생활뉴스] 토요일 아침 영하 8도 🥶 붕어빵은 이제 한 개 천원

· 19일(토) 아침 최저 전국 -8~3도, 서울 영하 4도(낮 최고 1도)
· 20일(일) 아침 최저 전국 -5~4도, 남부·동해안부터 비 또는 눈
· 서울 노점 팥붕어빵 2개 2000원(12/11), 곳곳에서 한 개 800~1000원
· 국산 붉은 팥 40kg 중도매가 63만4800원으로 평년보다 약 35% 높아(aT, 11/9)
· 이마트24 냉동분식 매출 1·2위가 신상 붕어빵(12/4~10), GS25 겨울간식 매출은 전년보다 85.6% 증가(10/1~25)

✔ 냉동 간식은 포장지 조리법(전자레인지·에어프라이어 시간)대로
✔ 주말 아침 그늘진 길 빙판 주의, 일요일은 눈·비 소식

🔗 겨울간식 ①~③은 프로필 링크에 있어요
🛒 더 많은 먹거리는 @0315_pick

출처: 이투데이(2026.12.17) — 기상청 예보 / 데일리안(2026.12.12) — aT / 키즈맘(2026.12.14) / 경기일보(2026.11.9)

#광고 #생활뉴스 #주말날씨 #영하권 #붕어빵 #겨울간식 #냉동간식""",
    "products": [prod(1, BUNG, N_BUNG, "A"), prod(2, BIBI, N_BIBI, "A"), prod(3, HOTTEOK, N_HOTTEOK, "A")],
})

# ═════════ A2 · 퇴근길 18:00 — 방어, 광어보다 싸졌다 ═════════
SRC2 = "출처: 한국경제(12/17) — 수협노량진수산"
SRC2B = "출처: 한국경제(12/13·12/17)"
n = 5
a2 = [
    a_slide(1, n, """<div class="tag">생활 · 물가</div>
<h1>겨울 별미 방어<br><span class="hl">광어보다 싸졌다</span></h1>
<p class="lead">노량진 방어 도매가 1년 새 29% 하락<br>동해안 방어가 많이 잡힌 덕분</p>""", SRC2, DL),
    a_slide(2, n, """<h2>방어 <span class="hl">1kg 도매가</span></h2>
<div class="fig"><div><small>지난해 12월 둘째 주</small><strong>2만2800원</strong></div><div><small>올해 12월 둘째 주</small><strong>1만6100원</strong></div></div>
<div class="box">전년보다 <b class="hl">29.4% 하락</b><br>12월 첫째 주는 1만5100원(-43.2%)<br>노량진수산시장 경락가 기준</div>""", SRC2, DL),
    a_slide(3, n, """<h2>광어는 <span class="hl">올랐다</span></h2>
<div class="fig"><div><small>양식 광어 1kg</small><strong>2만5900원</strong></div><div><small>전년보다</small><strong>+23.3%</strong></div></div>
<div class="box">방어보다 <b class="hl">9800원 비싸</b><br>동해안 방어 어획 4508톤(+66%)<br>광어는 제주 고수온 피해로 공급 빠듯</div>""", SRC2, DL),
    a_slide(4, n, """<h2>사기 전에 <span class="hl">체크</span></h2>
<ul class="chk"><li>도매가 내린 만큼<br>횟집 가격이 <span class="hl">다 내리진 않아요</span></li><li>노량진 자연산 대방어(12/15)<br>8kg 이상 <span class="hl">1kg 2만3000원</span></li><li>대게도 1kg 3만1500원<br>전년보다 <span class="hl">22.2% 하락</span></li></ul>""", SRC2B, DL),
    a_slide(5, n, f"""<h2>집에서 즐기는 <span class="hl">방어회</span></h2>
<ol class="prod"><li><b>1</b><img src="{img(BANG)}"><div>제철 대방어 필렛<span>8kg 이상 · 500g</span></div></li>
<li><b>2</b><img src="{img(CHO)}"><div>해찬들 초고추장<span>새콤달콤 · 회 찍어 먹기</span></div></li>
<li><b>3</b><img src="{img(WASA)}"><div>고래미 키자미 와사비<span>씹히는 생와사비 · 100g</span></div></li></ol>
<p class="lead" style="font-size:36px">🔗 프로필 링크 → 12/18 저녁 ①~③</p>""", "", DL),
]
write(DATE, "A2", a2, {
    "title": "겨울 별미 방어, 광어보다 싸졌다",
    "slot": 2,
    "caption": f"""{DISC}

[생활뉴스] 겨울 별미 방어, 광어보다 싸졌다 🐟

· 노량진수산시장 방어 경락가(12월 둘째 주) 1kg 1만6100원, 지난해 2만2800원보다 29.4% 하락
· 12월 첫째 주는 1만5100원으로 지난해보다 43.2% 낮았어요
· 양식 광어는 1kg 2만5900원(+23.3%)으로 방어보다 9800원 비싸
· 강원 동해안 방어 누적 어획량 4508톤, 전년보다 66% 증가
· 대게도 1kg 3만1500원으로 22.2% 하락(12월 첫째 주)

✔ 도매가가 내린 만큼 횟집 방어회 가격이 똑같이 내리지는 않아요
✔ 노량진 자연산 대방어 판매가는 8kg 이상 1kg 2만3000원(12/15)

🔗 방어회 세트 ①~③은 프로필 링크에 있어요
🛒 더 많은 먹거리는 @0315_pick

출처: 한국경제(2026.12.13, 2026.12.17) — 수협노량진수산

#광고 #생활뉴스 #방어 #대방어 #방어회 #제철음식 #겨울별미""",
    "products": [prod(1, BANG, N_BANG, "A"), prod(2, CHO, N_CHO, "A"), prod(3, WASA, N_WASA, "A")],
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


write(DATE, "B", [poll("붕어빵 한 개 천원 🐟<br>그래도 사 먹는다?", "서울 노점 팥붕어빵 2개 2000원 · 데일리안",
                       [("무조건 사 먹는다", "겨울엔 이 맛이지"), ("가격 보고 돌아선다", "예전엔 3마리 천원"),
                        ("파는 곳을 못 찾음", "붕세권이 아니라서"), ("집에서 데워 먹는다", "냉동 붕어빵 쟁여둠")], BUNG)], {
    "title": "붕어빵 한 개 천원, 그래도 사 먹나 투표",
    "slot": 1,
    "caption": f"""{DISC}

📊 붕어빵 한 개 천원 🐟 그래도 사 먹는다?
댓글에 번호로 투표해주세요!

1️⃣ 무조건 사 먹는다
2️⃣ 가격 보고 돌아선다
3️⃣ 파는 곳을 못 찾음
4️⃣ 집에서 데워 먹는다

※ 서울 노점 팥붕어빵 2개 2000원, 곳곳에서 한 개 800~1000원 (데일리안 12/12)

🔗 4번 오뚜기 팥붕어빵(냉동) 링크는 프로필에
👥 붕어빵 팥파 vs 슈크림파 친구 태그

#광고 #투표 #공감 #붕어빵 #겨울간식 #붕세권""",
    "products": [prod(1, BUNG, N_BUNG, "B")],
})

write(DATE, "B2", [poll("광어보다 싸진 방어 🐟<br>올겨울 방어는?", "노량진 방어 도매가 1년 새 29% 하락 · 한국경제",
                        [("횟집 가서 먹는다", "대방어는 분위기"), ("아직 비싸서 패스", "체감은 그대로"),
                         ("회는 원래 안 먹음", "익힌 게 좋아"), ("집으로 시켜 먹는다", "필렛 받아 썰기만")], BANG)], {
    "title": "방어가 광어보다 싸졌다, 올겨울 방어 투표",
    "slot": 2,
    "caption": f"""{DISC}

📊 광어보다 싸진 방어 🐟 올겨울 방어는?
댓글에 번호로 투표해주세요!

1️⃣ 횟집 가서 먹는다
2️⃣ 아직 비싸서 패스
3️⃣ 회는 원래 안 먹음
4️⃣ 집으로 시켜 먹는다

※ 노량진 방어 경락가 1kg 1만6100원, 전년보다 29.4% 하락 (한국경제 12/17, 수협노량진수산)

🔗 4번 제철 대방어 필렛 링크는 프로필에
👥 같이 방어 먹으러 갈 친구 태그

#광고 #투표 #공감 #방어 #대방어 #겨울별미""",
    "products": [prod(1, BANG, N_BANG, "B")],
})

# ═════════ C · 상품소개 ═════════
NOTE = "12/18 쿠팡 검색 기준 · 가격은 바뀔 수 있어요"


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
    c_cover("붕어빵 한 개 천원 시대 🐟", "집에서 데워 먹는", "겨울간식", "BEST3", [BUNG, BIBI, HOTTEOK]),
    c_prod(1, "0340", BUNG, "오뚜기<br>팥붕어빵", ["꼬리까지 팥이 가득 찬 붕어빵", "냉동 보관, 데워 먹기", "로켓프레시 상품"],
           ["💰 1만원대", "🚀 로켓프레시"]),
    c_prod(2, "0341", BIBI, "비비고<br>붕어빵 2종", ["슈크림 300g + 단팥 300g", "팥파·슈크림파 둘 다", "냉동 간식"],
           ["💰 1만원대", "📦 판매자 배송"]),
    c_prod(3, "0342", HOTTEOK, "사옹원<br>옛날꿀호떡", ["꿀이 든 옛날 호떡", "냉동 보관, 데워 먹기", "로켓프레시 상품"],
           ["💰 7천원대", "🚀 로켓프레시"]),
    c_howto("0340~0342"),
], {
    "title": "집에서 데워 먹는 겨울간식 BEST3",
    "slot": 1,
    "caption": f"""{DISC}

붕어빵 한 개 천원 시대 🐟 집에서 데워 먹는 겨울간식 BEST3

❤️구매 방법❤️
프로필 링크 클릭 → 품번 검색

1. 오뚜기 꼬리까지 가득 찬 팥붕어빵 (냉동) 💛 품번 0340
꼬리까지 팥이 든 냉동 붕어빵. 로켓프레시.

2. 비비고 슈크림 붕어빵 300g + 단팥 300g 💛 품번 0341
팥파·슈크림파 둘 다 만족하는 2종 구성.

3. 사옹원 옛날꿀호떡 (냉동) 💛 품번 0342
붕어빵 옆에 빠질 수 없는 꿀호떡. 로켓프레시.

✔ 데울 땐 포장지 조리법(전자레인지·에어프라이어 시간)대로

※ 붕어빵 가격: 데일리안(12/12)
※ {NOTE}

#광고 #쿠팡추천템 #붕어빵 #냉동붕어빵 #호떡 #겨울간식 #간식추천""",
    "products": [prod(1, BUNG, N_BUNG, "C", "0340"), prod(2, BIBI, N_BIBI, "C", "0341"), prod(3, HOTTEOK, N_HOTTEOK, "C", "0342")],
})

write(DATE, "C2", [
    c_cover("방어 도매가 1년 새 29% ↓ 🐟", "집에서 즐기는", "방어회 세트", "BEST3", [BANG, CHO, WASA]),
    c_prod(1, "0343", BANG, "제철 대방어<br>필렛 500g", ["8kg 이상 대방어 필렛", "통영 선주직판", "받아서 썰기만 하면 끝"],
           ["💰 3만원대", "📦 판매자 배송"]),
    c_prod(2, "0344", CHO, "해찬들 새콤달콤<br>초고추장", ["회·무침에 찍어 먹는 초장", "새콤달콤한 맛", "냉장고 상비 소스"],
           ["💰 3천원대", "🚀 로켓배송"]),
    c_prod(3, "0345", WASA, "고래미<br>키자미 와사비", ["잘게 다진 생와사비", "100g 튜브형", "로켓프레시 상품"],
           ["💰 6천원대", "🚀 로켓프레시"]),
    c_howto("0343~0345"),
], {
    "title": "집에서 즐기는 방어회 세트 BEST3",
    "slot": 2,
    "caption": f"""{DISC}

방어 도매가 1년 새 29% ↓ 🐟 집에서 즐기는 방어회 세트 BEST3

❤️구매 방법❤️
프로필 링크 클릭 → 품번 검색

1. 우람농수산 제철 대방어 필렛 500g (8kg 이상) 💛 품번 0343
통영 선주직판 대방어 필렛. 받아서 썰기만 하면 끝.

2. 해찬들 새콤달콤 초고추장 💛 품번 0344
회 찍어 먹는 새콤달콤 초장.

3. 고래미 키자미 와사비 100g 💛 품번 0345
잘게 다진 생와사비, 로켓프레시.

✔ 생물 수산물은 받는 즉시 냉장 보관, 빨리 드세요

※ 방어 시세: 한국경제(12/17) — 수협노량진수산
※ {NOTE}

#광고 #쿠팡추천템 #방어회 #대방어 #초고추장 #와사비 #겨울별미""",
    "products": [prod(1, BANG, N_BANG, "C", "0343"), prod(2, CHO, N_CHO, "C", "0344"), prod(3, WASA, N_WASA, "C", "0345")],
})
print("ok")
