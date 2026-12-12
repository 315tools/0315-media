"""2026-12-12(토, 소형가전의 날) 게시물 6개 → docs/posts/2026-12-12/{A,B,C,A2,B2,C2}
점심: 주말 아침 영하권·일교차 10~15도 → 집콕 온열가전 / 퇴근길: 독감 의심환자 7주 연속 증가 → 실내 공기 관리 가전
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from templates import (A_CSS, AD, B_CSS, C_CSS, DISC, ROOT, a_slide, c_foot, c_prod, img, page, write)  # noqa: E402,F401

DATE = "2026-12-12"
DL = "2026.12.12 (토)"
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




YO, BANG, FOOT = "9150828084", "9114250491", "9748502002"
HUM, AIR, THERMO = "9165143367", "7487533628", "9839985235"
N_YO = "한일의료기 탄소열선 고급 전기요 HL-D205"
N_BANG = "한일의료기 카본 열선 탄소 전기방석"
N_FOOT = "메리드웰 온열 전기 발난로 발찜질기"
N_HUM = "듀플렉스 간편세척 포트형 가열식 가습기 4.5L"
N_AIR = "필립스 미니 공기청정기 600 시리즈"
N_THERMO = "세이프스타트2 비접촉식 온도계 TH-22"

# ═════════ A · 점심 12:00 — 주말 아침 영하권, 일교차 10~15도 ═════════
SRC1 = "출처: 국제뉴스(12/12)·아시아경제(12/11) — 기상청"
n = 5
a1 = [
    a_slide(1, n, """<div class="tag">생활 · 날씨</div>
<h1>주말 아침<br><span class="hl">영하권 추위</span></h1>
<p class="lead">비 그치고 기온 뚝<br>낮과 밤 10~15도 차이</p>""", SRC1, DL),
    a_slide(2, n, """<h2>오늘(토) <span class="hl">기온</span></h2>
<div class="fig"><div><small>서울 아침</small><strong>-1도</strong></div><div><small>서울 낮</small><strong>6도</strong></div></div>
<div class="box">대전 0도 · 대구 1도 · 부산 3도<br>강원 산지 <b class="hl">-8~-4도</b></div>""", SRC1, DL),
    a_slide(3, n, """<h2>내일(일) <span class="hl">날씨</span></h2>
<div class="fig"><div><small>아침</small><strong>-2~6도</strong></div><div><small>낮</small><strong>8~13도</strong></div></div>
<div class="box">오후부터 <b class="hl">제주·남부 비</b><br>제주 10~30㎜ · 남부 5㎜ 안팎</div>""", SRC1, DL),
    a_slide(4, n, """<h2>추운 주말 <span class="hl">체크</span></h2>
<ul class="chk"><li>내륙 곳곳 <span class="hl">짙은 안개</span>(200m 미만)</li><li>강·계곡 주변 <span class="hl">도로 살얼음</span></li><li>일교차 커요, <span class="hl">겉옷 한 겹 더</span></li><li>집에선 <span class="hl">발·허리 따뜻하게</span></li></ul>""", SRC1, DL),
    a_slide(5, n, f"""<h2>집콕 <span class="hl">온열 가전</span></h2>
<ol class="prod"><li><b>1</b><img src="{img(YO)}"><div>탄소열선 전기요<span>한일의료기 · HL-D205</span></div></li>
<li><b>2</b><img src="{img(BANG)}"><div>카본 전기방석<span>한일의료기 · 탄소 열선</span></div></li>
<li><b>3</b><img src="{img(FOOT)}"><div>온열 발난로<span>메리드웰 · 발찜질기</span></div></li></ol>
<p class="lead" style="font-size:36px">🔗 프로필 링크 → 12/12 점심 ①~③</p>""", "", DL),
]
write(DATE, "A", a1, {
    "title": "주말 아침 영하권, 일교차 10~15도",
    "slot": 1,
    "caption": f"""{DISC}

[생활뉴스] 주말 아침 영하권 🥶 낮과 밤 기온 차 10~15도

· 12일(토) 아침 서울·인천 -1도, 대전 0도, 대구 1도, 부산 3도
· 강원 산지 -8~-4도, 중부·남부내륙 0도 안팎
· 낮 최고 서울 6도, 대전 8도, 부산 13도 — 일교차 10~15도 안팎
· 강원남부·충북북부·경북내륙 아침 짙은 안개(가시거리 200m 미만)
· 13일(일) 아침 -2~6도, 낮 8~13도, 오후부터 제주·남부 비(제주 10~30㎜, 남부 5㎜ 안팎)

✔ 강·계곡 주변 도로 살얼음 조심
✔ 추운 주말, 집에서는 발·허리부터 따뜻하게

🔗 집콕 온열 가전 ①~③은 프로필 링크에 있어요
🛒 더 많은 생활템은 @0315_pick

출처: 국제뉴스(2026.12.12), 아시아경제(2026.12.11) — 기상청 예보

#광고 #생활뉴스 #날씨 #영하권 #일교차 #전기요 #온열가전""",
    "products": [prod(1, YO, N_YO, "A"), prod(2, BANG, N_BANG, "A"), prod(3, FOOT, N_FOOT, "A")],
})

# ═════════ A2 · 퇴근길 18:00 — 독감 의심환자 7주 연속 증가 ═════════
SRC2 = "출처: SBS·뉴스핌(12/11) — 질병관리청"
n = 5
a2 = [
    a_slide(1, n, """<div class="tag">생활 · 건강</div>
<h1>독감 환자<br><span class="hl">7주 연속 증가</span></h1>
<p class="lead">입원환자 2020년 1월 이후 최다<br>예방접종 아직이라면</p>""", SRC2, DL),
    a_slide(2, n, """<h2>의심환자 <span class="hl">추이</span></h2>
<div class="fig"><div><small>42주 (1천명당)</small><strong>17.7명</strong></div><div><small>49주 (1천명당)</small><strong>54.1명</strong></div></div>
<div class="box">외래환자 1천명당 의심환자<br><b class="hl">7주 연속</b> 늘었어요</div>""", SRC2, DL),
    a_slide(3, n, """<h2>입원 <span class="hl">환자</span></h2>
<div class="fig"><div><small>49주 입원</small><strong>1738명</strong></div><div><small>지난 절기 정점</small><strong>708명</strong></div></div>
<div class="box">입원환자 중 <b class="hl">65세 이상 68.4%</b><br>7~12세 의심환자 <b class="hl">125.9명</b>(1천명당)</div>""", SRC2, DL),
    a_slide(4, n, """<h2>지금 <span class="hl">챙길 것</span></h2>
<ul class="chk"><li>예방접종은 <span class="hl">주소지 상관없이</span></li><li>위탁의료기관·<span class="hl">보건소</span>에서</li><li>외출 뒤 <span class="hl">손 씻기</span></li><li>건조한 실내 <span class="hl">자주 환기</span></li></ul>""", SRC2, DL),
    a_slide(5, n, f"""<h2>겨울 <span class="hl">실내 관리</span> 가전</h2>
<ol class="prod"><li><b>1</b><img src="{img(HUM)}"><div>가열식 가습기<span>듀플렉스 · 포트형 4.5L</span></div></li>
<li><b>2</b><img src="{img(AIR)}"><div>미니 공기청정기<span>필립스 · 600 시리즈</span></div></li>
<li><b>3</b><img src="{img(THERMO)}"><div>비접촉식 온도계<span>세이프스타트2 · TH-22</span></div></li></ol>
<p class="lead" style="font-size:36px">🔗 프로필 링크 → 12/12 저녁 ①~③</p>""", "", DL),
]
write(DATE, "A2", a2, {
    "title": "독감 의심환자 7주 연속 증가",
    "slot": 2,
    "caption": f"""{DISC}

[생활뉴스] 독감 환자 7주 연속 증가 🤧 입원환자 2020년 1월 이후 최다

· 질병관리청 49주 표본감시: 외래환자 1천명당 의심환자 54.1명 (42주 17.7명)
· 7주 연속 증가, 7~12세 125.9명·13~18세 100.3명으로 학령기에서 높아
· 49주 입원환자 1738명 — 지난 절기 정점(708명)의 2배 넘어
· 입원환자 중 65세 이상 68.4%
· 접종률 65세 이상 77.3%, 6개월~14세 65.6%

✔ 예방접종은 주소지 상관없이 위탁의료기관·보건소에서
✔ 외출 뒤 손 씻기, 건조한 실내는 자주 환기

🔗 겨울 실내 관리 가전 ①~③은 프로필 링크에 있어요
🛒 더 많은 생활템은 @0315_pick

출처: SBS·뉴스핌(2026.12.11) — 질병관리청

#광고 #생활뉴스 #독감 #건강 #예방접종 #가습기 #공기청정기""",
    "products": [prod(1, HUM, N_HUM, "A"), prod(2, AIR, N_AIR, "A"), prod(3, THERMO, N_THERMO, "A")],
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


write(DATE, "B", [poll("영하권 주말 아침 🥶<br>이불 밖 나오는 시간은?", "12일 서울 아침 -1도 · 기상청",
                       [("알람 한 번에 벌떡", "추위 따위"), ("5분만… 세 번", "스누즈 장인"),
                        ("점심 먹을 때쯤", "주말이니까"), ("전기요 켜고 안 나감", "여기가 천국")], YO)], {
    "title": "영하권 주말 아침 이불 밖 시간 투표",
    "slot": 1,
    "caption": f"""{DISC}

📊 영하권 주말 아침 🥶 이불 밖 나오는 시간은?
댓글에 번호로 투표해주세요!

1️⃣ 알람 한 번에 벌떡
2️⃣ 5분만… 세 번
3️⃣ 점심 먹을 때쯤
4️⃣ 전기요 켜고 안 나감

※ 12일(토) 서울 아침 -1도, 강원 산지 -8~-4도 (기상청 예보, 국제뉴스 12/12)

🔗 4번 한일의료기 탄소열선 전기요 링크는 프로필에
👥 주말엔 이불과 한 몸인 친구 태그

#광고 #투표 #공감 #주말아침 #이불밖은위험해 #전기요""",
    "products": [prod(1, YO, N_YO, "B")],
})

write(DATE, "B2", [poll("겨울 아침 🌵<br>목 칼칼할 때 나는?", "독감 의심환자 7주 연속 증가 · 질병관리청",
                        [("따뜻한 물 한 잔", "기본 중의 기본"), ("목캔디 하나", "가방에 항상"),
                         ("젖은 수건 널기", "자취생 가습법"), ("가습기 밤새 틀기", "아침이 촉촉")], HUM)], {
    "title": "겨울 아침 목 칼칼할 때 투표",
    "slot": 2,
    "caption": f"""{DISC}

📊 겨울 아침 🌵 목 칼칼할 때 나는?
댓글에 번호로 투표해주세요!

1️⃣ 따뜻한 물 한 잔
2️⃣ 목캔디 하나
3️⃣ 젖은 수건 널기
4️⃣ 가습기 밤새 틀기

※ 독감 의심환자 외래 1천명당 54.1명, 7주 연속 증가 (질병관리청 49주, SBS 12/11)
※ 열이 나고 아프면 병원 진료를 받으세요

🔗 4번 듀플렉스 가열식 가습기 링크는 프로필에
👥 겨울마다 목 잠기는 친구 태그

#광고 #투표 #공감 #겨울 #건조 #가습기""",
    "products": [prod(1, HUM, N_HUM, "B")],
})

# ═════════ C · 상품소개 ═════════
NOTE = "12/12 쿠팡 검색 기준 · 가격은 바뀔 수 있어요"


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
    c_cover("주말 아침 영하권 🥶", "집콕", "온열 가전", "BEST3", [YO, BANG, FOOT]),
    c_prod(1, "0304", YO, "탄소열선<br>전기요", ["한일의료기 HL-D205", "탄소열선 고급 전기요", "침대·바닥에 깔고 쏙"],
           ["💰 2만원대", "🚀 로켓배송"]),
    c_prod(2, "0305", BANG, "카본<br>전기방석", ["한일의료기 카본 열선", "탄소 전기방석", "소파·의자 위에"],
           ["💰 1만원대", "🚀 로켓배송"]),
    c_prod(3, "0306", FOOT, "온열<br>발난로", ["메리드웰 온열 발난로", "발 넣는 발찜질기", "책상 밑·소파 앞에"],
           ["💰 2만원대", "🚀 로켓배송"]),
    c_howto("0304~0306"),
], {
    "title": "집콕 온열 가전 BEST3",
    "slot": 1,
    "caption": f"""{DISC}

주말 아침 영하권 🥶 집콕 온열 가전 BEST3

❤️구매 방법❤️
프로필 링크 클릭 → 품번 검색

1. 한일의료기 탄소열선 고급 전기요 HL-D205 💛 품번 0304
침대·바닥에 깔고 쏙, 탄소열선 전기요.

2. 한일의료기 카본 열선 탄소 전기방석 💛 품번 0305
소파·의자 위에 올려 쓰는 전기방석.

3. 메리드웰 온열 전기 발난로 발찜질기 💛 품번 0306
책상 밑·소파 앞에 두는 발난로.

✔ 12일(토) 서울 아침 -1도, 강원 산지 -8~-4도, 일교차 10~15도

※ 날씨: 기상청 예보(국제뉴스 12/12·아시아경제 12/11)
※ {NOTE}

#광고 #쿠팡추천템 #소형가전 #온열가전 #전기요 #전기방석 #발난로""",
    "products": [prod(1, YO, N_YO, "C", "0304"), prod(2, BANG, N_BANG, "C", "0305"), prod(3, FOOT, N_FOOT, "C", "0306")],
})

write(DATE, "C2", [
    c_cover("건조한 겨울 실내 🌵", "겨울", "실내 관리", "BEST3", [HUM, AIR, THERMO]),
    c_prod(1, "0307", HUM, "가열식<br>가습기", ["듀플렉스 포트형", "가열식 가습기 4.5L", "간편세척 구조"],
           ["💰 7만원대", "🚀 로켓배송"]),
    c_prod(2, "0308", AIR, "미니<br>공기청정기", ["필립스 600 시리즈", "미니 공기청정기", "19.7㎡ · 작은 방에"],
           ["💰 10만원대", "🚀 로켓배송"]),
    c_prod(3, "0309", THERMO, "비접촉식<br>온도계", ["세이프스타트2 TH-22", "비접촉식 온도계", "1초 감지 · 국산"],
           ["💰 2만원대", "📦 판매자배송"]),
    c_howto("0307~0309"),
], {
    "title": "겨울 실내 관리 가전 BEST3",
    "slot": 2,
    "caption": f"""{DISC}

건조한 겨울 실내 🌵 겨울 실내 관리 가전 BEST3

❤️구매 방법❤️
프로필 링크 클릭 → 품번 검색

1. 듀플렉스 간편세척 포트형 가열식 가습기 4.5L 💛 품번 0307
포트형 가열식, 세척이 간편한 4.5L 가습기.

2. 필립스 미니 공기청정기 600 시리즈 💛 품번 0308
19.7㎡, 작은 방·원룸에 두기 좋은 크기.

3. 세이프스타트2 비접촉식 온도계 TH-22 💛 품번 0309
1초 감지 비접촉식 온도계, 국산.

✔ 독감 의심환자 외래 1천명당 54.1명, 7주 연속 증가 — 예방접종은 위탁의료기관·보건소에서

※ 독감 현황: 질병관리청 49주 표본감시(SBS·뉴스핌 12/11)
※ {NOTE}

#광고 #쿠팡추천템 #소형가전 #가습기 #공기청정기 #겨울실내 #건조""",
    "products": [prod(1, HUM, N_HUM, "C", "0307"), prod(2, AIR, N_AIR, "C", "0308"), prod(3, THERMO, N_THERMO, "C", "0309")],
})
print("ok")
