"""2026-12-11(금, 식품의 날) 게시물 6개 → docs/posts/2026-12-11/{A,B,C,A2,B2,C2}
점심: 올겨울 귤·딸기·사과 값 작년보다 내린다(농경연 12월 관측) → 제철 과일 / 퇴근길: 토요일 아침 영하권 추위 → 주말 집에서 따끈한 샤브샤브
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from templates import (A_CSS, AD, B_CSS, C_CSS, DISC, ROOT, a_slide, c_foot, c_prod, img, page, write)  # noqa: E402,F401

DATE = "2026-12-11"
DL = "2026.12.11 (금)"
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


TANG, BERRY, APPLE = "9838470870", "9858726374", "9811806866"
NABE, BEEF, BROTH = "9124623829", "8461448367", "6850774776"
N_TANG = "제주 햇 노지감귤 중과 3kg"
N_BERRY = "논산 설향 딸기 대과 500g"
N_APPLE = "청송 햇 부사 사과 3kg"
N_NABE = "마이셰프 소고기 밀푀유나베 2인분 밀키트"
N_BEEF = "호주산 소고기 샤브샤브용 (냉동)"
N_BROTH = "샘표 담백한 샤브샤브 육수"

# ═════════ A · 점심 12:00 — 올겨울 귤·딸기·사과 값 작년보다 내린다 ═════════
SRC1 = "출처: 국민일보·연합뉴스(12/9), 아주경제(12/11) — 농촌경제연구원"
n = 5
a1 = [
    a_slide(1, n, """<div class="tag">생활 · 물가</div>
<h1>올겨울 과일값<br><span class="hl">작년보다 내려요</span></h1>
<p class="lead">귤·딸기·사과<br>생산·출하 늘어 값 하락</p>""", SRC1, DL),
    a_slide(2, n, """<h2>노지<span class="hl">감귤</span></h2>
<div class="fig"><div><small>도매 5㎏</small><strong>1만4천원</strong></div><div><small>작년 12월</small><strong>1만6500원</strong></div></div>
<div class="box">생산량 <b class="hl">43만2천t</b>(5.1%↑)<br>소매 10개 3577원 <b class="hl">17.4%↓</b></div>""", SRC1, DL),
    a_slide(3, n, """<h2>설향 <span class="hl">딸기</span></h2>
<div class="fig"><div><small>도매 2㎏</small><strong>3만8천원</strong></div><div><small>작년 12월</small><strong>4만100원</strong></div></div>
<div class="box">이달 출하량 <b class="hl">7.7%↑</b><br>소매 500g 1만2308원 <b class="hl">14.4%↓</b></div>""", SRC1, DL),
    a_slide(4, n, """<h2>부사 <span class="hl">사과</span></h2>
<div class="fig"><div><small>도매 10㎏</small><strong>5만5천원</strong></div><div><small>작년 12월</small><strong>8만3300원</strong></div></div>
<div class="box">생산량 <b class="hl">50만2천t</b>(12.1%↑)<br>잦은 비·일조량 부족은 <b class="hl">변수</b></div>""", SRC1, DL),
    a_slide(5, n, f"""<h2>값 내린 <span class="hl">제철 과일</span></h2>
<ol class="prod"><li><b>1</b><img src="{img(TANG)}"><div>제주 노지감귤<span>햇귤 · 중과 3kg</span></div></li>
<li><b>2</b><img src="{img(BERRY)}"><div>설향 딸기<span>논산 · 대과 500g</span></div></li>
<li><b>3</b><img src="{img(APPLE)}"><div>부사 사과<span>청송 햇사과 · 3kg</span></div></li></ol>
<p class="lead" style="font-size:36px">🔗 프로필 링크 → 12/11 점심 ①~③</p>""", "", DL),
]
write(DATE, "A", a1, {
    "title": "올겨울 귤·딸기·사과 값 작년보다 내린다",
    "slot": 1,
    "caption": f"""{DISC}

[생활뉴스] 올겨울 과일값 내려요 🍊🍓🍎 귤·딸기·사과 작년보다 싸게

· 한국농촌경제연구원 12월 농업관측(12/9 발표)
· 노지감귤 도매 5㎏ 1만4천원 안팎 — 작년 12월 1만6500원
· 감귤 생산량 43만2천t(5.1%↑), 소매 10개 3577원(17.4%↓, 7일 기준)
· 딸기 도매 2㎏ 3만8천원 안팎 — 작년 4만100원, 이달 출하량 7.7%↑
· 딸기 소매 500g 1만2308원(14.4%↓)
· 사과(후지) 도매 10㎏ 5만5천원 — 작년 8만3300원, 생산량 50만2천t(12.1%↑)

✔ 잦은 비·일조량 부족은 변수 — 비가 이어지면 봄 가격이 오를 수 있다는 전망도
✔ 겨울 과일은 지금이 사기 좋은 때

🔗 제철 과일 ①~③은 프로필 링크에 있어요
🛒 더 많은 먹거리는 @0315_pick

출처: 국민일보·연합뉴스(2026.12.09), 아주경제(2026.12.11) — 한국농촌경제연구원

#광고 #생활뉴스 #과일값 #감귤 #딸기 #사과 #제철과일""",
    "products": [prod(1, TANG, N_TANG, "A"), prod(2, BERRY, N_BERRY, "A"), prod(3, APPLE, N_APPLE, "A")],
})

# ═════════ A2 · 퇴근길 18:00 — 내일 아침 영하권, 주말 집에서 따끈하게 ═════════
SRC2 = "출처: 스페셜타임스·경기일보(12/11) — 기상청"
n = 5
a2 = [
    a_slide(1, n, """<div class="tag">생활 · 날씨</div>
<h1>내일 아침<br><span class="hl">영하권 추위</span></h1>
<p class="lead">비구름 걷히고 기온 뚝<br>주말엔 따뜻하게</p>""", SRC2, DL),
    a_slide(2, n, """<h2>오늘 <span class="hl">기온</span></h2>
<div class="fig"><div><small>전국 아침</small><strong>0~6도</strong></div><div><small>전국 낮</small><strong>6~13도</strong></div></div>
<div class="box">오늘까지는 <b class="hl">평년보다 포근</b><br>미세먼지 대체로 <b class="hl">좋음~보통</b></div>""", SRC2, DL),
    a_slide(3, n, """<h2>내일(토) <span class="hl">아침</span></h2>
<div class="fig"><div><small>중부·남부내륙</small><strong>5~8도↓</strong></div><div><small>아침 기온</small><strong>영하권</strong></div></div>
<div class="box">오늘보다 <b class="hl">5~8도</b> 떨어져요<br>동해안 순간풍속 <b class="hl">55㎞/h</b> 안팎</div>""", SRC2, DL),
    a_slide(4, n, """<h2>추운 주말 <span class="hl">체크</span></h2>
<ul class="chk"><li>비·눈 뒤 <span class="hl">빙판길·살얼음</span> 조심</li><li>아침 외출엔 <span class="hl">한 겹 더</span></li><li>강원 산지 눈 <span class="hl">1~3㎝</span></li><li>장보기는 <span class="hl">오늘 저녁</span>에 미리</li></ul>""", SRC2, DL),
    a_slide(5, n, f"""<h2>집에서 <span class="hl">따끈한 냄비</span></h2>
<ol class="prod"><li><b>1</b><img src="{img(NABE)}"><div>소고기 밀푀유나베<span>마이셰프 · 2인분 밀키트</span></div></li>
<li><b>2</b><img src="{img(BEEF)}"><div>샤브샤브용 소고기<span>호주산 · 냉동</span></div></li>
<li><b>3</b><img src="{img(BROTH)}"><div>샤브샤브 육수<span>샘표 · 담백한 맛</span></div></li></ol>
<p class="lead" style="font-size:36px">🔗 프로필 링크 → 12/11 저녁 ①~③</p>""", "", DL),
]
write(DATE, "A2", a2, {
    "title": "내일 아침 영하권 추위, 주말엔 따뜻하게",
    "slot": 2,
    "caption": f"""{DISC}

[생활뉴스] 내일 아침 영하권 🥶 주말엔 집에서 따뜻하게

· 11일(금) 아침 0~6도, 낮 6~13도로 평년보다 포근
· 12일(토) 중부·남부내륙 아침 기온 5~8도 떨어져 영하권
· 동해안 중심 순간풍속 55㎞/h(15m/s) 안팎 강한 바람
· 10~11일 강원 산지 눈 1~3㎝(중·북부 산지 5㎝ 이상)
· 8일부터 내린 비·눈으로 빙판길·도로 살얼음 주의

✔ 아침 외출엔 한 겹 더, 미끄러운 길 조심
✔ 추운 주말 저녁은 집에서 따끈한 냄비요리 어때요

🔗 샤브샤브템 ①~③은 프로필 링크에 있어요
🛒 더 많은 먹거리는 @0315_pick

출처: 스페셜타임스·경기일보(2026.12.11) — 기상청 예보

#광고 #생활뉴스 #날씨 #영하권 #주말요리 #밀푀유나베 #샤브샤브""",
    "products": [prod(1, NABE, N_NABE, "A"), prod(2, BEEF, N_BEEF, "A"), prod(3, BROTH, N_BROTH, "A")],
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


write(DATE, "B", [poll("겨울 과일 🍊<br>딱 하나만 고르면?", "올겨울 감귤 소매가 작년보다 17.4%↓ · 농경연",
                       [("딸기", "겨울엔 딸기 디저트"), ("사과", "아침 사과는 금사과"),
                        ("한라봉·레드향", "비싸도 맛있으면 OK"), ("귤", "이불 속 귤 까먹기")], TANG)], {
    "title": "겨울 과일 하나만 고르기 투표",
    "slot": 1,
    "caption": f"""{DISC}

📊 겨울 과일 🍊 딱 하나만 고르면?
댓글에 번호로 투표해주세요!

1️⃣ 딸기
2️⃣ 사과
3️⃣ 한라봉·레드향
4️⃣ 귤

※ 노지감귤 소매 10개 3577원, 작년보다 17.4% 내려 (농촌경제연구원 12월 관측, 연합뉴스 12/9)

🔗 4번 제주 노지감귤 링크는 프로필에
👥 겨울마다 손 노래지는 친구 태그

#광고 #투표 #공감 #겨울과일 #귤 #제철과일""",
    "products": [prod(1, TANG, N_TANG, "B")],
})

write(DATE, "B2", [poll("내일 아침 영하권 🥶<br>추운 주말 저녁 메뉴는?", "12일 중부·남부내륙 아침 영하권 · 기상청",
                        [("배달 앱 켜기", "나가기 싫어"), ("라면 하나 끓이기", "국물은 라면이지"),
                         ("뜨끈한 국밥집", "외투 입고 출동"), ("집에서 밀푀유나베", "냄비째 보글보글")], NABE)], {
    "title": "추운 주말 저녁 메뉴 투표",
    "slot": 2,
    "caption": f"""{DISC}

📊 내일 아침 영하권 🥶 추운 주말 저녁 메뉴는?
댓글에 번호로 투표해주세요!

1️⃣ 배달 앱 켜기
2️⃣ 라면 하나 끓이기
3️⃣ 뜨끈한 국밥집
4️⃣ 집에서 밀푀유나베

※ 12일(토) 중부·남부내륙 아침 기온 5~8도 떨어져 영하권 (기상청 예보, 스페셜타임스 12/11)

🔗 4번 소고기 밀푀유나베 밀키트 링크는 프로필에
👥 주말에 같이 냄비 끓일 친구 태그

#광고 #투표 #공감 #주말메뉴 #밀푀유나베 #영하권""",
    "products": [prod(1, NABE, N_NABE, "B")],
})

# ═════════ C · 상품소개 ═════════
NOTE = "12/11 쿠팡 검색 기준 · 가격은 바뀔 수 있어요"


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
    c_cover("올겨울 과일값 내려요 🍊", "값 내린", "제철 과일", "BEST3", [TANG, BERRY, APPLE]),
    c_prod(1, "0298", TANG, "제주<br>노지감귤", ["제주 햇 노지감귤", "중과 3kg 한 박스", "겨울 이불 속 간식"],
           ["💰 1만원대", "🚚 무료배송"]),
    c_prod(2, "0299", BERRY, "설향<br>딸기", ["논산 설향 딸기", "대과 500g (15과)", "디저트·생과로"],
           ["💰 2만원대", "🚚 무료배송"]),
    c_prod(3, "0300", APPLE, "부사<br>사과", ["청송 햇 부사 사과", "3kg 한 박스", "아침 한 알"],
           ["💰 1만원대", "🚚 무료배송"]),
    c_howto("0298~0300"),
], {
    "title": "값 내린 제철 과일 BEST3",
    "slot": 1,
    "caption": f"""{DISC}

올겨울 과일값 내려요 🍊 값 내린 제철 과일 BEST3

❤️구매 방법❤️
프로필 링크 클릭 → 품번 검색

1. 제주 햇 노지감귤 중과 3kg 💛 품번 0298
겨울 이불 속 간식, 제주 노지감귤 한 박스.

2. 논산 설향 딸기 대과 500g 💛 품번 0299
대과 15과 한 팩, 디저트·생과로.

3. 청송 햇 부사 사과 3kg 💛 품번 0300
아침 한 알, 청송 햇 부사.

✔ 노지감귤 도매 5㎏ 1만4천원(작년 1만6500원), 딸기 2㎏ 3만8천원(작년 4만100원), 사과 10㎏ 5만5천원(작년 8만3300원)

※ 과일값: 한국농촌경제연구원 12월 관측(국민일보·연합뉴스 12/9)
※ {NOTE}

#광고 #쿠팡추천템 #식품 #제철과일 #감귤 #딸기 #사과""",
    "products": [prod(1, TANG, N_TANG, "C", "0298"), prod(2, BERRY, N_BERRY, "C", "0299"), prod(3, APPLE, N_APPLE, "C", "0300")],
})

write(DATE, "C2", [
    c_cover("내일 아침 영하권 🥶", "추운 주말", "샤브샤브", "BEST3", [NABE, BEEF, BROTH]),
    c_prod(1, "0301", NABE, "소고기<br>밀푀유나베", ["마이셰프 밀키트", "소고기 밀푀유나베", "2인분 한 냄비"],
           ["💰 1만원대", "📦 로켓프레시"]),
    c_prod(2, "0302", BEEF, "샤브샤브용<br>소고기", ["호주산 샤브샤브용", "냉동 슬라이스", "육수에 살짝 데쳐서"],
           ["💰 1만원대", "📦 로켓프레시"]),
    c_prod(3, "0303", BROTH, "샤브샤브<br>육수", ["샘표 담백한 육수", "샤브샤브 국물 베이스", "칼국수·죽 마무리까지"],
           ["💰 1만원대", "📦 로켓배송"]),
    c_howto("0301~0303"),
], {
    "title": "추운 주말 샤브샤브 BEST3",
    "slot": 2,
    "caption": f"""{DISC}

내일 아침 영하권 🥶 추운 주말 샤브샤브 BEST3

❤️구매 방법❤️
프로필 링크 클릭 → 품번 검색

1. 마이셰프 소고기 밀푀유나베 2인분 밀키트 💛 품번 0301
소고기 밀푀유나베 2인분 밀키트, 추운 날 한 냄비.

2. 호주산 소고기 샤브샤브용 (냉동) 💛 품번 0302
샤브샤브용 냉동 소고기, 육수에 살짝 데쳐서.

3. 샘표 담백한 샤브샤브 육수 💛 품번 0303
담백한 샤브샤브 국물, 칼국수·죽 마무리까지.

✔ 12일(토) 중부·남부내륙 아침 기온 5~8도 떨어져 영하권

※ 날씨: 기상청 예보(스페셜타임스·경기일보 12/11)
※ {NOTE}

#광고 #쿠팡추천템 #식품 #샤브샤브 #밀푀유나베 #주말요리 #영하권""",
    "products": [prod(1, NABE, N_NABE, "C", "0301"), prod(2, BEEF, N_BEEF, "C", "0302"), prod(3, BROTH, N_BROTH, "C", "0303")],
})
print("ok")
