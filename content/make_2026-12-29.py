"""2026-12-29(화, 식품의 날) 게시물 6개 → docs/posts/2026-12-29/{A,B,C,A2,B2,C2}
점심: 아침 영하 12도 한파, 겨울 간식값 올라(호박고구마 100g 849원 +6.1%) → 집에서 즐기는 고구마 간식
퇴근길(릴스): 사흘 뒤 새해, 떡국 떡이 딱딱해지는 이유와 보관·끓이기 → 새해 첫 떡국 재료
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from templates import (A_CSS, AD, B_CSS, C_CSS, DISC, ROOT, a_slide, c_foot, c_prod, code_for, img, page, write)  # noqa: E402,F401

DATE = "2026-12-29"
DL = "2026.12.29 (화)"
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


def prod(no, pid, name, key):
    return {"no": no, "name": name, "code": code_for(pid), "coupang_url": f"https://www.coupang.com/vp/products/{pid}",
            "affiliate_url": link(pid, key)}


POT, ROAST, BAR = "9240520620", "6576944081", "9386030241"
TTEOK, BONE, MANDU = "1278087108", "6258501948", "6077848680"
N_POT = "해남 달망 호박고구마 3kg 특상"
N_ROAST = "곰곰 달콤 군고구마 (냉동)"
N_BAR = "트루나 3번 찌고 3번 구운 군고구마바"
N_TTEOK = "풀무원 순쌀 떡국떡"
N_BONE = "양반 한우사골곰탕 460g 5개"
N_MANDU = "해태 고향만두 300g 6봉"
K = {p: code_for(p) for p in (POT, ROAST, BAR, TTEOK, BONE, MANDU)}

# ═════════ A · 점심 12:00 — 영하 12도, 겨울 간식값 ═════════
SRC_W = "출처: 더페어(12/29) — 기상청"
SRC_P = "출처: 연합뉴스(12/26) — 한국소비자원 참가격"
n = 5
a1 = [
    a_slide(1, n, """<div class="tag">생활 · 물가</div>
<h1>아침 <span class="hl">영하 12도</span><br>군고구마 값도<br>올랐다</h1>
<p class="lead">호박고구마 100g 849원<br>1년 새 6.1%↑</p>""", "출처: 더페어(12/29) — 기상청 · 연합뉴스(12/26) — 참가격", DL),
    a_slide(2, n, """<h2>오늘(29일) <span class="hl">아침</span></h2>
<div class="fig"><div><small>서울 아침</small><strong>-6도</strong></div><div><small>춘천 아침</small><strong>-10도</strong></div></div>
<div class="box">전국 아침 <b class="hl">-12~0도</b><br>낮 최고 0~8도 · 서울 2도<br>교량·터널 입출구 살얼음</div>""", SRC_W, DL),
    a_slide(3, n, """<h2>겨울 간식 <span class="hl">12월 값</span></h2>
<div class="fig"><div><small>호박고구마 100g</small><strong>849원</strong></div><div><small>1년 전보다</small><strong>6.1%↑</strong></div></div>
<div class="box">밤고구마 100g 778원 <b class="hl">3.2%↑</b><br>미니꿀호떡 16개 4,630원 <b class="hl">11.6%↑</b></div>""", SRC_P, DL),
    a_slide(4, n, """<h2>추위는 <span class="hl">내일까지</span></h2>
<ul class="chk"><li>30일 아침<br><span class="hl">-10~-1도</span></li><li>31일 추위 잠시 주춤<br>전국에 <span class="hl">비나 눈</span></li><li>강원·경북 동해안<br><span class="hl">건조특보</span> · 불조심</li></ul>""", SRC_W, DL),
    a_slide(5, n, f"""<h2>집에서 즐기는 <span class="hl">고구마</span></h2>
<ol class="prod"><li><b>1</b><img src="{img(POT)}"><div>해남 호박고구마 3kg<span>품번 {K[POT]} · 직접 굽기</span></div></li>
<li><b>2</b><img src="{img(ROAST)}"><div>냉동 군고구마<span>품번 {K[ROAST]} · 데우기만</span></div></li>
<li><b>3</b><img src="{img(BAR)}"><div>군고구마바<span>품번 {K[BAR]} · 간식용</span></div></li></ol>
<p class="lead" style="font-size:36px">🔗 프로필 링크 → 품번 검색</p>""", "", DL),
]
write(DATE, "A", a1, {
    "title": "아침 영하 12도, 겨울 간식 군고구마 값도 올랐다",
    "caption": f"""{DISC}

군고구마 좋아하는 친구한테 보내주세요 🍠 [생활뉴스] 아침 영하 12도, 겨울 간식 값도 올랐다

· 29일(화) 아침 전국 -12~0도, 서울 -6도·춘천 -10도, 낮 최고 0~8도(서울 2도)
· 교량·고가도로·터널 입출구 빙판길·살얼음 주의, 강원·경북 동해안 건조특보
· 30일 아침 -10~-1도, 31일 추위 잠시 주춤하고 전국에 비나 눈 (기상청)
· 12월 호박고구마 100g 849원(1년 전보다 6.1%↑), 밤고구마 100g 778원(3.2%↑)
· 미니꿀호떡 16개입 4,630원(11.6%↑) (한국소비자원 참가격)

✔ 길에서 사 먹기 부담되면 집에서 구워 먹기

🔗 집에서 즐기는 고구마: 품번 {K[POT]} · {K[ROAST]} · {K[BAR]} → 프로필 링크에서 번호 검색

출처: 더페어(2026.12.29) — 기상청 · 연합뉴스(2026.12.26) — 한국소비자원 참가격

#광고 #생활뉴스 #오늘날씨 #물가 #군고구마""",
    "products": [prod(1, POT, N_POT, "A"), prod(2, ROAST, N_ROAST, "A"), prod(3, BAR, N_BAR, "A")],
})

# ═════════ A2 · 퇴근길 18:00 — 새해 떡국 떡 (릴스) ═════════
SRC_K = "출처: 경향신문(12/27)"
n = 5
a2 = [
    a_slide(1, n, """<div class="tag">생활 · 음식</div>
<h1>떡국 떡이<br><span class="hl">딱딱한 건</span><br>실력 탓 아니다</h1>
<p class="lead">사흘 뒤 새해 첫 떡국<br>보관부터 끓이기까지</p>""", "출처: 경향신문(12/27) · 위키트리(12/18)", DL),
    a_slide(2, n, """<h2>왜 <span class="hl">굳을까?</span></h2>
<div class="fig"><div><small>전분이 빨리 굳는 온도</small><strong>0~4도</strong></div></div>
<div class="box">냉장고 온도가 바로 이 구간<br>떡을 <b class="hl">냉장 보관</b>하면<br>금방 딱딱해져요</div>""", "출처: 경향신문(12/27) — 농촌진흥청 자료", DL),
    a_slide(3, n, """<h2>남은 떡은 <span class="hl">냉동</span></h2>
<ul class="chk"><li>지퍼백에 공기 빼고<br><span class="hl">펼쳐서</span> 얼리기</li><li>되도록 <span class="hl">2~3개월</span> 안에<br>녹은 떡은 다시 얼리지 않기</li><li>곰팡이 보이면<br><span class="hl">통째로 버리기</span></li></ul>""", "출처: 경향신문(12/27) · 위키트리(12/18)", DL),
    a_slide(4, n, """<h2>이렇게 <span class="hl">끓여요</span></h2>
<div class="fig"><div><small>굳은 떡 찬물에</small><strong>10~20분</strong></div><div><small>끓는 육수에 중불</small><strong>2~4분</strong></div></div>
<div class="box">뜨거운 물에 불리면 겉만 풀어져요<br>말랑해지면 <b class="hl">바로 불 끄기</b></div>""", SRC_K, DL),
    a_slide(5, n, f"""<h2>새해 첫 <span class="hl">떡국 재료</span></h2>
<ol class="prod"><li><b>1</b><img src="{img(TTEOK)}"><div>순쌀 떡국떡<span>품번 {K[TTEOK]} · 풀무원</span></div></li>
<li><b>2</b><img src="{img(BONE)}"><div>한우사골곰탕<span>품번 {K[BONE]} · 육수로</span></div></li>
<li><b>3</b><img src="{img(MANDU)}"><div>고향만두 6봉<span>품번 {K[MANDU]} · 떡만둣국</span></div></li></ol>
<p class="lead" style="font-size:36px">🔗 프로필 링크 → 품번 검색</p>""", "", DL),
]
write(DATE, "A2", a2, {
    "title": "사흘 뒤 새해, 떡국 떡이 딱딱한 건 실력 탓 아니다",
    "caption": f"""{DISC}

새해 떡국 끓일 친구한테 보내주세요 🥣 [생활정보] 떡국 떡이 딱딱한 건 실력 탓이 아니다

· 떡의 전분은 0~4도에서 빨리 굳음 — 냉장고에 두면 금방 딱딱 (경향신문 12/27, 농촌진흥청 자료)
· 남은 떡은 지퍼백에 공기 빼고 펼쳐서 냉동, 되도록 2~3개월 안에
· 녹은 떡은 다시 얼리지 않기, 곰팡이 보이면 떼어내지 말고 통째로 버리기 (위키트리 12/18)
· 굳은 떡은 찬물에 10~20분, 뜨거운 물에 불리면 겉만 풀어짐
· 육수가 끓은 뒤 넣고 중불에 2~4분, 말랑해지면 바로 불 끄기

🔗 새해 첫 떡국 재료: 품번 {K[TTEOK]} · {K[BONE]} · {K[MANDU]} → 프로필 링크에서 번호 검색

출처: 경향신문(2026.12.27) · 위키트리(2026.12.18)

#광고 #생활정보 #떡국 #새해 #집밥""",
    "products": [prod(1, TTEOK, N_TTEOK, "A"), prod(2, BONE, N_BONE, "A"), prod(3, MANDU, N_MANDU, "A")],
}, reel={"style": "A", "scenes": [
    {"type": "hook", "tag": "생활정보", "title": "떡국 떡<br>매번<br><em>딱딱</em>하죠?", "sub": "실력 탓 아니에요"},
    {"type": "fact", "label": "떡이 빨리 굳는 온도", "value": "0~4도", "note": "냉장고에 두면 금방 딱딱",
     "src": "경향신문 12/27 · 농촌진흥청 자료"},
    {"type": "fact", "label": "굳은 떡, 찬물에 몇 분?", "value": "10~20", "note": "뜨거운 물은 겉만 풀어져요",
     "src": "경향신문 12/27"},
    {"type": "fact", "label": "끓는 육수에 중불", "value": "2~4분", "note": "말랑해지면 바로 불 끄기",
     "src": "경향신문 12/27"},
    {"type": "cta", "title": "새해 첫 떡국<br><em>쫄깃하게</em>", "pids": [TTEOK, BONE, MANDU]},
]})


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


write(DATE, "B", [poll("아침 영하 12도 🥶<br>지금 당기는 겨울 간식?", "호박고구마 100g 849원 · 1년 새 6.1%↑ (참가격)",
                       [("꿀 흐르는 호떡", "입천장 조심"), ("팥 붕어빵", "머리부터 vs 꼬리부터"),
                        ("어묵 국물 한 컵", "손 녹이는 용"), ("호호 군고구마", f"냉동 군고구마 · 품번 {K[ROAST]}")], ROAST)], {
    "title": "아침 영하 12도, 지금 당기는 겨울 간식은? 투표",
    "caption": f"""{DISC}

간식 메이트 태그 🍠 아침 영하 12도, 지금 당기는 겨울 간식은?
댓글에 번호로 투표해주세요!

1️⃣ 꿀 흐르는 호떡
2️⃣ 팥 붕어빵
3️⃣ 어묵 국물 한 컵
4️⃣ 호호 군고구마

※ 29일 아침 전국 -12~0도 (더페어 12/29, 기상청) · 12월 호박고구마 100g 849원, 1년 전보다 6.1%↑ (연합뉴스 12/26, 한국소비자원 참가격)

🔗 4번 냉동 군고구마 품번 {K[ROAST]} → 프로필 링크에서 번호 검색

#광고 #투표 #공감 #겨울간식 #군고구마""",
    "products": [prod(1, ROAST, N_ROAST, "B")],
})

write(DATE, "B2", [poll("새해 첫 떡국 🥣<br>우리 집 스타일은?", "사흘 뒤 2027년 · 경향신문 12/27",
                        [("뽀얀 사골 국물", "정석은 못 참지"), ("멸치 육수 깔끔", "시원한 맛파"),
                         ("계란 지단 듬뿍", "고명이 반"), ("만두 넣은 떡만둣국", f"고향만두 · 품번 {K[MANDU]}")], MANDU)], {
    "title": "새해 첫 떡국, 우리 집 스타일은? 투표",
    "caption": f"""{DISC}

떡국 두 그릇 먹는 친구 태그 🥣 새해 첫 떡국, 우리 집 스타일은?
댓글에 번호로 투표해주세요!

1️⃣ 뽀얀 사골 국물
2️⃣ 멸치 육수 깔끔
3️⃣ 계란 지단 듬뿍
4️⃣ 만두 넣은 떡만둣국

※ 굳은 떡국 떡은 찬물에 10~20분, 끓는 육수에 중불 2~4분 (경향신문 12/27)

🔗 4번 해태 고향만두 품번 {K[MANDU]} → 프로필 링크에서 번호 검색

#광고 #투표 #공감 #떡국 #새해""",
    "products": [prod(1, MANDU, N_MANDU, "B")],
}, reel={"style": "B", "scenes": [
    {"type": "hook", "tag": "오늘의 투표", "title": "새해 떡국<br>우리 집은<br><em>몇 번?</em>", "sub": "사흘 뒤 2027년"},
    {"type": "poll", "title": "우리 집 떡국 스타일은?", "options": ["뽀얀 사골 국물", "멸치 육수 깔끔", "계란 지단 듬뿍", "떡만둣국"], "pid": MANDU},
    {"type": "cta", "title": "4번 고른 분<br><em>만두 듬뿍</em>", "pids": [MANDU]},
]})

# ═════════ C · 상품소개 ═════════
NOTE = "12/29 쿠팡 검색 기준 · 가격은 바뀔 수 있어요"


def c_cover(hook, l1, l2, l3, pids):
    return page(C_CSS, f"""<div class="ad">{AD}</div>
<div class="hook"><span>{hook}</span></div>
<div class="big"><div style="font-size:140px">{l1}</div><div class="y" style="font-size:160px">{l2}</div><div style="font-size:190px">{l3}</div></div>
<div class="trio">{''.join(f'<img src="{img(p)}">' for p in pids)}</div>{c_foot()}""")


def c_howto(codes):
    return page(C_CSS, f"""<div class="ad">{AD}</div>
<div class="howto"><h2>구매 <span class="y">방법</span></h2>
<div class="step"><b>1</b><p>프로필 링크 클릭<small>@0315_pick 프로필 맨 위 링크</small></p></div>
<div class="step"><b>2</b><p>품번 검색<small>품번 {codes}</small></p></div>
<div class="step"><b>✓</b><p>저장해두고 살 때 꺼내보기<small>{NOTE}</small></p></div></div>{c_foot("")}""")


write(DATE, "C", [
    c_cover("아침 영하 12도, 간식값도 올랐다 🍠", "집에서 굽는", "고구마", "BEST3", [POT, ROAST, BAR]),
    c_prod(1, K[POT], POT, "해남<br>호박고구마 3kg", ["해남 달망 특상", "에어프라이어·오븐에 직접", "촉촉한 호박고구마"],
           ["💰 2만원대", "📦 3kg 한 박스"]),
    c_prod(2, K[ROAST], ROAST, "냉동<br>군고구마", ["곰곰 달콤 군고구마", "이미 구워져 데우기만", "출출할 때 바로"],
           ["💰 1만원대", "🚀 로켓배송"]),
    c_prod(3, K[BAR], BAR, "군고구마바", ["트루나 3번 찌고 3번 구운", "쫀득한 고구마 간식", "사무실 서랍 간식"],
           ["💰 1만원대", "🚀 로켓배송"]),
    c_howto(f"{K[POT]} · {K[ROAST]} · {K[BAR]}"),
], {
    "title": "집에서 굽는 고구마 간식 BEST3",
    "caption": f"""{DISC}

고구마 러버한테 보내주세요 🍠 아침 영하 12도, 간식값도 올랐다 — 집에서 즐기는 고구마 BEST3

❤️구매 방법❤️
프로필 링크 클릭 → 품번 검색

1. {N_POT} 💛 품번 {K[POT]}
에어프라이어·오븐에 직접 구워 먹는 해남 호박고구마.

2. {N_ROAST} 💛 품번 {K[ROAST]}
이미 구워져 데우기만 하면 되는 냉동 군고구마. 로켓배송.

3. {N_BAR} 💛 품번 {K[BAR]}
쫀득한 군고구마바, 서랍 간식용. 로켓배송.

✔ 12월 호박고구마 100g 849원, 1년 전보다 6.1%↑
✔ 29일 아침 전국 -12~0도, 30일도 -10~-1도

※ 연합뉴스(12/26) — 한국소비자원 참가격 · 더페어(12/29) — 기상청
※ {NOTE}

#광고 #쿠팡추천템 #겨울간식 #고구마 #간식추천""",
    "products": [prod(1, POT, N_POT, "C"), prod(2, ROAST, N_ROAST, "C"), prod(3, BAR, N_BAR, "C")],
})

write(DATE, "C2", [
    c_cover("사흘 뒤 새해 첫 떡국 🥣", "새해 첫", "떡국", "BEST3", [TTEOK, BONE, MANDU]),
    c_prod(1, K[TTEOK], TTEOK, "순쌀<br>떡국떡", ["풀무원 순쌀 떡국떡", "끓는 육수에 중불 2~4분", "남으면 펼쳐서 냉동"],
           ["💰 1만원 미만", "🚀 로켓배송"]),
    c_prod(2, K[BONE], BONE, "한우<br>사골곰탕", ["양반 460g × 5개", "데워서 떡국 육수로", "남으면 곰탕 한 그릇"],
           ["💰 1만원 미만", "🥣 5개 묶음"]),
    c_prod(3, K[MANDU], MANDU, "해태<br>고향만두", ["300g × 6봉", "떡만둣국에 듬뿍", "군만두·찐만두로도"],
           ["💰 1만원대", "📦 6봉 묶음"]),
    c_howto(f"{K[TTEOK]} · {K[BONE]} · {K[MANDU]}"),
], {
    "title": "새해 첫 떡국 재료 BEST3",
    "caption": f"""{DISC}

새해 떡국 담당 친구한테 보내주세요 🥣 사흘 뒤 새해 — 첫 떡국 재료 BEST3

❤️구매 방법❤️
프로필 링크 클릭 → 품번 검색

1. {N_TTEOK} 💛 품번 {K[TTEOK]}
끓는 육수에 중불 2~4분이면 말랑. 로켓배송.

2. {N_BONE} 💛 품번 {K[BONE]}
데워서 바로 떡국 육수로 쓰는 사골곰탕.

3. {N_MANDU} 💛 품번 {K[MANDU]}
떡만둣국에 듬뿍, 군만두로도.

✔ 떡은 0~4도에서 빨리 굳어요 — 남은 떡은 냉장 말고 냉동
✔ 굳은 떡은 찬물에 10~20분 불린 뒤 끓이기

※ 경향신문(12/27)
※ {NOTE}

#광고 #쿠팡추천템 #떡국 #새해 #집밥""",
    "products": [prod(1, TTEOK, N_TTEOK, "C"), prod(2, BONE, N_BONE, "C"), prod(3, MANDU, N_MANDU, "C")],
}, reel={"style": "C", "scenes": [
    {"type": "hook", "tag": "BEST 3", "title": "새해 첫 떡국<br><em>이것만</em> 사요", "sub": "사흘 뒤 2027년",
     "pids": [TTEOK, BONE, MANDU]},
    {"type": "prod", "pid": TTEOK, "name": "순쌀 떡국떡", "point": "끓는 육수에 중불 2~4분", "meta": "1만원 미만"},
    {"type": "prod", "pid": BONE, "name": "한우사골곰탕 5개", "point": "데워서 바로 떡국 육수로", "meta": "1만원 미만"},
    {"type": "prod", "pid": MANDU, "name": "고향만두 6봉", "point": "떡만둣국에 듬뿍", "meta": "1만원대"},
    {"type": "cta", "title": "마음에 드는<br><em>번호</em> 저장!", "pids": [TTEOK, BONE, MANDU]},
]})
print("ok", K)
