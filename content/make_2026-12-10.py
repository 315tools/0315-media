"""2026-12-10(목, 생활용품의 날) 게시물 6개 → docs/posts/2026-12-10/{A,B,C,A2,B2,C2}
점심: 오늘 밤부터 겨울비 그치고 토요일 아침 영하권 → 현관·창문 물기 생활용품 / 퇴근길: 외식 대신 집에서, 연말 홈파티 → 홈파티 생활용품
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from templates import (A_CSS, AD, B_CSS, C_CSS, DISC, ROOT, a_slide, c_foot, c_prod, img, page, write)  # noqa: E402,F401

DATE = "2026-12-10"
DL = "2026.12.10 (목)"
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


MAT, STAND, TAPE = "8531158364", "58123894", "8366391958"
CLOTH, LIGHT, PLATE = "8440821076", "9743916268", "8409101907"
N_MAT = "국산 레인매트 빗물 흡수 현관매트 (롤매트)"
N_STAND = "블럭마트 스탠드 현관 우산꽂이"
N_TAPE = "스코라 물흡수 결로 곰팡이방지 테이프 5cm×5m"
N_CLOTH = "슈페르바 크리스마스 체크 테이블보 140×200cm"
N_LIGHT = "트리샵 웜화이트 LED 지네전구 200구"
N_PLATE = "크리스마스 파티용품 일회용 접시·컵 세트 38개입"

# ═════════ A · 점심 12:00 — 오늘 밤부터 비 그치고, 토요일 아침 영하권 ═════════
SRC1 = "출처: 스페셜타임스·불교닷컴(12/10) — 기상청"
n = 5
a1 = [
    a_slide(1, n, """<div class="tag">생활 · 날씨</div>
<h1>겨울비 오늘 밤<br><span class="hl">차차 그쳐요</span></h1>
<p class="lead">강원은 11일 아침까지<br>토요일 아침엔 영하권</p>""", SRC1, DL),
    a_slide(2, n, """<h2>오늘 <span class="hl">기온</span></h2>
<div class="fig"><div><small>전국 아침</small><strong>2~9도</strong></div><div><small>전국 낮</small><strong>5~12도</strong></div></div>
<div class="box">서울 <b class="hl">3~6도</b> · 부산 <b class="hl">8~12도</b><br>평년보다 높고, 미세먼지 <b class="hl">좋음</b></div>""", SRC1, DL),
    a_slide(3, n, """<h2>비 <span class="hl">그치는 시각</span></h2>
<ul class="chk"><li>서울·인천·경기 서부 <span class="hl">오늘 밤</span></li><li>경기 동부·충북·경북 북부 <span class="hl">11일 새벽</span></li><li>강원 <span class="hl">11일 아침</span></li><li>서울·인천·경기 서부 비 <span class="hl">5~10㎜</span></li></ul>""", SRC1, DL),
    a_slide(4, n, """<h2>눈 소식 · <span class="hl">주말 추위</span></h2>
<div class="fig"><div><small>강원 산지 눈</small><strong>5~20㎝</strong></div><div><small>토요일 서울 아침</small><strong>-2도</strong></div></div>
<div class="box">강원 중·북부 산지 곳곳 <b class="hl">30㎝ 이상</b><br>젖은 계단·길 <b class="hl">얼 수 있어요</b></div>""", SRC1, DL),
    a_slide(5, n, f"""<h2>비 그친 뒤 <span class="hl">물기 정리템</span></h2>
<ol class="prod"><li><b>1</b><img src="{img(MAT)}"><div>빗물 흡수 현관매트<span>국산 레인매트 · 롤매트</span></div></li>
<li><b>2</b><img src="{img(STAND)}"><div>현관 우산꽂이<span>블럭마트 · 스탠드형</span></div></li>
<li><b>3</b><img src="{img(TAPE)}"><div>창문 결로 물흡수 테이프<span>스코라 · 5cm×5m</span></div></li></ol>
<p class="lead" style="font-size:36px">🔗 프로필 링크 → 12/10 점심 ①~③</p>""", "", DL),
]
write(DATE, "A", a1, {
    "title": "겨울비 오늘 밤 차차 그쳐, 토요일 아침 영하권",
    "slot": 1,
    "caption": f"""{DISC}

[생활뉴스] 겨울비 오늘 밤 차차 그쳐요 ☔ 토요일 아침은 영하권

· 10일(목) 전국 흐리고 비, 아침 2~9도·낮 5~12도(평년보다 높음)
· 서울 3~6도, 부산 8~12도, 미세먼지 '좋음'
· 비 그치는 때: 서울·인천·경기 서부 오늘 밤 → 경기 동부·충북·경북 북부 11일 새벽 → 강원 11일 아침
· 서울·인천·경기 서부 예상 비 5~10㎜
· 11일까지 강원 산지 눈 5~20㎝(중·북부 산지 곳곳 30㎝ 이상), 강원 내륙 2~7㎝
· 12일(토) 아침 영하권, 서울 종로 아침 -2도 예보

✔ 비 그친 뒤 젖은 계단·길이 얼 수 있어요
✔ 현관·창틀 물기는 그날 바로 닦아두기

🔗 물기 정리템 ①~③은 프로필 링크에 있어요
🛒 더 많은 생활템은 @0315_pick

출처: 스페셜타임스·불교닷컴(2026.12.10) — 기상청 예보

#광고 #생활뉴스 #날씨 #겨울비 #현관매트 #결로 #생활용품""",
    "products": [prod(1, MAT, N_MAT, "A"), prod(2, STAND, N_STAND, "A"), prod(3, TAPE, N_TAPE, "A")],
})

# ═════════ A2 · 퇴근길 18:00 — 외식 대신 집에서, 연말 홈파티 ═════════
SRC2 = "출처: 뉴데일리·메트로신문(12/9)"
n = 5
a2 = [
    a_slide(1, n, """<div class="tag">생활 · 소비</div>
<h1>외식 대신 집에서<br><span class="hl">연말 홈파티</span></h1>
<p class="lead">'집콕' 송년회 대세<br>유통가 홈파티 수요 잡기</p>""", SRC2, DL),
    a_slide(2, n, """<h2>GS25 <span class="hl">12월 판매</span></h2>
<div class="fig"><div><small>케이크</small><strong>177.5%↑</strong></div><div><small>와인</small><strong>80.3%↑</strong></div></div>
<div class="box">1~11월 <b class="hl">월평균</b>보다<br>12월에 이만큼 더 팔렸어요</div>""", SRC2, DL),
    a_slide(3, n, """<h2>홈파티 <span class="hl">이것도 늘어</span></h2>
<ul class="chk"><li>이마트24 작년 12월 와인 <span class="hl">31.0%↑</span></li><li>컬리 호떡 거래액 <span class="hl">168%↑</span></li><li>미니 붕어빵 거래액 <span class="hl">77%↑</span></li><li>편의점 셰프 도시락 <span class="hl">5900원~</span></li></ul>""", SRC2, DL),
    a_slide(4, n, """<h2>홈파티 <span class="hl">체크리스트</span></h2>
<ul class="chk"><li>마트·편의점 <span class="hl">연말 할인</span> 기간 확인</li><li>케이크는 <span class="hl">사전예약</span> 마감 전에</li><li>인원수만큼 <span class="hl">접시·컵</span> 미리</li><li>조명 하나로 <span class="hl">분위기</span> 완성</li></ul>""", SRC2, DL),
    a_slide(5, n, f"""<h2>집에서 <span class="hl">홈파티템</span></h2>
<ol class="prod"><li><b>1</b><img src="{img(CLOTH)}"><div>크리스마스 테이블보<span>슈페르바 · 체크 140×200</span></div></li>
<li><b>2</b><img src="{img(LIGHT)}"><div>LED 지네전구<span>트리샵 · 웜화이트 200구</span></div></li>
<li><b>3</b><img src="{img(PLATE)}"><div>파티 접시·컵 세트<span>일회용 · 38개입</span></div></li></ol>
<p class="lead" style="font-size:36px">🔗 프로필 링크 → 12/10 저녁 ①~③</p>""", "", DL),
]
write(DATE, "A2", a2, {
    "title": "외식 대신 집에서, 연말 홈파티 대세",
    "slot": 2,
    "caption": f"""{DISC}

[생활뉴스] 외식 대신 집에서 🎄 올 연말은 '집콕' 홈파티

· GS25 12월 케이크 판매, 1~11월 월평균보다 177.5% 많아
· 같은 기준 와인도 80.3% 더 팔려
· 이마트24 작년 12월 와인 매출 전달보다 31.0%↑
· 컬리 호떡 거래액 168%↑, 미니 붕어빵 77%↑(지난해 같은 기간 대비)
· 편의점 셰프 협업 도시락 5900원·9900원
· 마트·편의점 연말 홈파티 할인 행사 이어져

✔ 할인 기간·케이크 사전예약 마감일 먼저 확인
✔ 인원수만큼 접시·컵은 미리 준비

🔗 홈파티템 ①~③은 프로필 링크에 있어요
🛒 더 많은 생활템은 @0315_pick

출처: 뉴데일리·메트로신문(2026.12.09)

#광고 #생활뉴스 #홈파티 #연말 #송년회 #크리스마스 #생활용품""",
    "products": [prod(1, CLOTH, N_CLOTH, "A"), prod(2, LIGHT, N_LIGHT, "A"), prod(3, PLATE, N_PLATE, "A")],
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


write(DATE, "B", [poll("비 오는 날 현관 ☔<br>물바다 어떻게 해?", "10일 전국 비, 오늘 밤부터 차차 그쳐 · 기상청",
                       [("그냥 둔다", "알아서 마르겠지"), ("걸레로 바로 닦기", "부지런한 편"),
                        ("신문지 깔아두기", "옛날 방식 최고"), ("빗물 흡수매트 깔기", "물기 쏙 먹는 매트")], MAT)], {
    "title": "비 오는 날 현관 물기 투표",
    "slot": 1,
    "caption": f"""{DISC}

📊 비 오는 날 현관 ☔ 물바다 어떻게 해?
댓글에 번호로 투표해주세요!

1️⃣ 그냥 둔다
2️⃣ 걸레로 바로 닦기
3️⃣ 신문지 깔아두기
4️⃣ 빗물 흡수매트 깔기

※ 10일 전국 흐리고 비, 서울·인천·경기 서부는 오늘 밤 그쳐 (기상청 예보, 스페셜타임스 12/10)

🔗 4번 빗물 흡수 레인매트 링크는 프로필에
👥 현관 신발 정리 안 하는 친구 태그

#광고 #투표 #공감 #겨울비 #현관 #생활용품""",
    "products": [prod(1, MAT, N_MAT, "B")],
})

write(DATE, "B2", [poll("올 연말 송년회 🎄<br>어디서 해?", "GS25 12월 케이크 판매 177.5%↑ · 뉴데일리",
                        [("분위기 좋은 식당", "연말은 밖이지"), ("동네 단골 술집", "편한 게 최고"),
                         ("송년회는 건너뜀", "조용히 보낼래"), ("집에서 홈파티", "테이블보만 깔아도 파티")], CLOTH)], {
    "title": "연말 송년회 장소 투표",
    "slot": 2,
    "caption": f"""{DISC}

📊 올 연말 송년회 🎄 어디서 해?
댓글에 번호로 투표해주세요!

1️⃣ 분위기 좋은 식당
2️⃣ 동네 단골 술집
3️⃣ 송년회는 건너뜀
4️⃣ 집에서 홈파티

※ GS25 12월 케이크 판매가 1~11월 월평균보다 177.5% 많아 (뉴데일리 12/9)

🔗 4번 크리스마스 테이블보 링크는 프로필에
👥 우리 집 홈파티 올 친구 태그

#광고 #투표 #공감 #송년회 #홈파티 #연말""",
    "products": [prod(1, CLOTH, N_CLOTH, "B")],
})

# ═════════ C · 상품소개 ═════════
NOTE = "12/10 쿠팡 검색 기준 · 가격은 바뀔 수 있어요"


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
    c_cover("겨울비 오늘 밤 그쳐요 ☔", "비 그친 뒤", "물기 정리", "BEST3", [MAT, STAND, TAPE]),
    c_prod(1, "0292", MAT, "빗물 흡수<br>현관매트", ["국산 레인매트 롤매트", "얇은 롤 타입 매트", "비·눈 오는 날 현관에"],
           ["💰 1만원대", "📦 로켓배송"]),
    c_prod(2, "0293", STAND, "현관<br>우산꽂이", ["블럭마트 스탠드형", "젖은 우산 세워 보관", "현관 바닥 물기 줄이기"],
           ["💰 1만원대", "📦 로켓배송"]),
    c_prod(3, "0294", TAPE, "창문 결로<br>물흡수 테이프", ["스코라 결로 방지 테이프", "창틀에 붙여 물기 흡수", "5cm × 5m"],
           ["💰 1만원 이하", "📦 로켓배송"]),
    c_howto("0292~0294"),
], {
    "title": "비 그친 뒤 물기 정리 BEST3",
    "slot": 1,
    "caption": f"""{DISC}

겨울비 오늘 밤 그쳐요 ☔ 비 그친 뒤 물기 정리 BEST3

❤️구매 방법❤️
프로필 링크 클릭 → 품번 검색

1. 국산 레인매트 빗물 흡수 현관매트 💛 품번 0292
얇은 롤매트, 비·눈 오는 날 현관 물기를 흡수해요.

2. 블럭마트 스탠드 현관 우산꽂이 💛 품번 0293
젖은 우산을 세워두는 스탠드형 우산꽂이.

3. 스코라 물흡수 결로 곰팡이방지 테이프 💛 품번 0294
창틀에 붙여 결로 물기를 흡수, 5cm×5m.

✔ 서울·인천·경기 서부 오늘 밤, 강원 11일 아침 비 그쳐 — 12일 아침 영하권

※ 날씨: 기상청 예보(스페셜타임스·불교닷컴 12/10)
※ {NOTE}

#광고 #쿠팡추천템 #생활용품 #현관매트 #우산꽂이 #결로테이프 #겨울비""",
    "products": [prod(1, MAT, N_MAT, "C", "0292"), prod(2, STAND, N_STAND, "C", "0293"), prod(3, TAPE, N_TAPE, "C", "0294")],
})

write(DATE, "C2", [
    c_cover("외식 대신 집에서 🎄", "연말 집콕", "홈파티템", "BEST3", [CLOTH, LIGHT, PLATE]),
    c_prod(1, "0295", CLOTH, "크리스마스<br>테이블보", ["슈페르바 체크 식탁보", "깔기만 해도 연말 분위기", "140 × 200cm"],
           ["💰 1만원대", "📦 로켓배송"]),
    c_prod(2, "0296", LIGHT, "LED<br>지네전구", ["트리샵 웜화이트 200구", "트리·벽·창가 장식", "와이어 줄조명"],
           ["💰 1만원 이하", "📦 로켓배송"]),
    c_prod(3, "0297", PLATE, "파티 접시·컵<br>세트", ["크리스마스 일회용 세트", "접시·컵 38개입", "설거지 걱정 덜기"],
           ["💰 1만원대", "📦 로켓배송"]),
    c_howto("0295~0297"),
], {
    "title": "연말 집콕 홈파티템 BEST3",
    "slot": 2,
    "caption": f"""{DISC}

외식 대신 집에서 🎄 연말 집콕 홈파티템 BEST3

❤️구매 방법❤️
프로필 링크 클릭 → 품번 검색

1. 슈페르바 크리스마스 체크 테이블보 💛 품번 0295
깔기만 해도 연말 분위기, 140×200cm.

2. 트리샵 웜화이트 LED 지네전구 200구 💛 품번 0296
트리·벽·창가에 두르는 와이어 줄조명.

3. 크리스마스 파티용품 일회용 접시·컵 세트 💛 품번 0297
접시·컵 38개입, 홈파티 설거지 걱정 덜기.

✔ GS25 12월 케이크 판매 1~11월 월평균보다 177.5%↑, 와인 80.3%↑

※ 홈파티 소비: 뉴데일리·메트로신문(12/9)
※ {NOTE}

#광고 #쿠팡추천템 #생활용품 #홈파티 #크리스마스 #테이블보 #연말""",
    "products": [prod(1, CLOTH, N_CLOTH, "C", "0295"), prod(2, LIGHT, N_LIGHT, "C", "0296"), prod(3, PLATE, N_PLATE, "C", "0297")],
})
print("ok")
