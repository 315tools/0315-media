"""2026-12-17(목, 생활용품의 날) 게시물 6개 → docs/posts/2026-12-17/{A,B,C,A2,B2,C2}
점심: 비 그치고 내일 서울 영하 1도, 토 영하 4도 → 수도 동파 예방 / 퇴근길: 은행 달력 606만부에도 품귀 → 2027 달력·다이어리
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from templates import (A_CSS, AD, B_CSS, C_CSS, DISC, ROOT, a_slide, c_foot, c_prod, img, page, write)  # noqa: E402,F401

DATE = "2026-12-17"
DL = "2026.12.17 (목)"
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


MET, TAP, TAPE = "8468966374", "9737467676", "9736132449"
DESK, WALL, DIARY = "9705870641", "8982829338", "9658025906"
N_MET = "수도계량기 동파방지 패딩 보온커버 1개"
N_TAP = "겨울 수도꼭지 동파방지 보온 커버 2개"
N_TAPE = "수도관 동파방지 보온테이프 2m 3개"
N_DESK = "모닝글로리 2027 모닝 스탠딩 캘린더 중"
N_WALL = "탐사 2027 A3 패턴 벽걸이 달력"
N_DIARY = "인디고 2027 오피셜 A5 위클리 다이어리"

# ═════════ A · 점심 12:00 — 비 그치고 영하권, 수도 동파 예방 ═════════
SRC1 = "출처: 이코노미톡뉴스·이투데이(12/17) — 기상청"
SRC1B = "출처: 뉴스핌·머니투데이(11/15) — 서울시"
n = 5
a1 = [
    a_slide(1, n, """<div class="tag">생활 · 날씨</div>
<h1>비 그치면 영하권<br><span class="hl">수도부터 챙기세요</span></h1>
<p class="lead">서울 아침 금 영하 1도 · 토 영하 4도<br>추워지기 전 동파 예방 체크</p>""", SRC1, DL),
    a_slide(2, n, """<h2>서울 아침 <span class="hl">최저기온</span></h2>
<div class="fig"><div><small>18일(금)</small><strong>영하 1도</strong></div><div><small>19일(토)</small><strong>영하 4도</strong></div></div>
<div class="box">전국은 금 영하 5~영상 4도<br>토 <b class="hl">영하 8~영상 3도</b><br>젖은 길 얼어 빙판·살얼음 주의</div>""", SRC1, DL),
    a_slide(3, n, """<h2>지난겨울 서울 <span class="hl">동파</span></h2>
<div class="fig"><div><small>수도계량기 동파</small><strong>2754건</strong></div><div><small>전년보다</small><strong>+34.6%</strong></div></div>
<div class="box">절반 가까이(49.1%)가 <b class="hl">복도식 아파트</b><br>영하 10도 이하였던 날은<br>7일에서 11일로 늘었어요</div>""", SRC1B, DL),
    a_slide(4, n, """<h2>추워지기 전 <span class="hl">체크</span></h2>
<ul class="chk"><li>계량기함은 <span class="hl">마른 헌옷·수건</span>으로 채우기</li><li>젖은 보온재는 마른 것으로 교체</li><li>얼었다면 <span class="hl">미지근한 물·따뜻한 수건</span>으로 천천히</li><li>계량기가 깨졌다면(서울)<br>다산콜 <span class="hl">120</span>에 신고</li></ul>""", SRC1B, DL),
    a_slide(5, n, f"""<h2>우리 집 수도 <span class="hl">보온템</span></h2>
<ol class="prod"><li><b>1</b><img src="{img(MET)}"><div>수도계량기 보온커버<span>패딩형 · 1개</span></div></li>
<li><b>2</b><img src="{img(TAP)}"><div>수도꼭지 보온 커버<span>야외 수도꼭지용 · 2개</span></div></li>
<li><b>3</b><img src="{img(TAPE)}"><div>수도관 보온테이프<span>감아 쓰는 스펀지형 · 2m 3개</span></div></li></ol>
<p class="lead" style="font-size:36px">🔗 프로필 링크 → 12/17 점심 ①~③</p>""", "", DL),
]
write(DATE, "A", a1, {
    "title": "비 그치고 영하권, 수도 동파 예방 체크",
    "slot": 1,
    "caption": f"""{DISC}

[생활뉴스] 비 그치면 다시 영하권 🥶 추워지기 전 수도부터 챙기세요

· 비·눈: 오늘 오전까지 전국 대부분, 강원 내륙·산지 등은 낮(12~15시)까지
· 18일(금) 아침 최저: 전국 영하 5도~영상 4도, 서울 영하 1도
· 19일(토) 아침 최저: 전국 영하 8도~영상 3도, 서울 영하 4도
· 지난겨울 서울 수도계량기 동파 2754건, 전년보다 34.6% 증가. 복도식 아파트가 49.1%

✔ 계량기함은 마른 헌옷·수건으로 채우고, 젖었으면 교체
✔ 수도관이 얼면 미지근한 물이나 따뜻한 수건으로 천천히 녹이기
✔ 계량기가 깨졌다면 직접 분해하지 말고 신고(서울은 다산콜 120)
✔ 내일 아침 이면도로·그늘진 길 빙판 주의

🔗 수도 보온템 ①~③은 프로필 링크에 있어요
🛒 더 많은 생활템은 @0315_pick

출처: 이코노미톡뉴스·이투데이(2026.12.17) — 기상청 예보 / 뉴스핌·머니투데이(2026.11.15) — 서울시

#광고 #생활뉴스 #날씨 #영하권 #동파예방 #수도계량기 #생활용품""",
    "products": [prod(1, MET, N_MET, "A"), prod(2, TAP, N_TAP, "A"), prod(3, TAPE, N_TAPE, "A")],
})

# ═════════ A2 · 퇴근길 18:00 — 은행 달력 품귀 ═════════
SRC2 = "출처: 마이데일리·아시아경제(12/7)·레이디경향(12/8)"
SRC2B = "출처: 서울경제TV(11/28)"
n = 5
a2 = [
    a_slide(1, n, """<div class="tag">생활 · 트렌드</div>
<h1>은행 달력 606만부<br><span class="hl">그래도 품귀</span></h1>
<p class="lead">"걸어두면 돈 들어온다"는 속설에<br>올해도 은행 달력 구하기 경쟁</p>""", SRC2, DL),
    a_slide(2, n, """<h2>5대 은행 <span class="hl">2027 달력</span></h2>
<div class="fig"><div><small>탁상 달력</small><strong>380만부</strong></div><div><small>벽걸이 달력</small><strong>226만부</strong></div></div>
<div class="box">탁상 +1.8%, 벽걸이 -1.7%<br>모두 더해 <b class="hl">606만부</b><br>지난해보다 약 2만7000부 증가</div>""", SRC2, DL),
    a_slide(3, n, """<h2>은행 <span class="hl">다이어리</span>는 줄었다</h2>
<div class="fig"><div><small>지난해</small><strong>18만3천</strong></div><div><small>올해</small><strong>15만8천</strong></div></div>
<div class="box">다이어리·수첩 제작 <b class="hl">13.8% 감소</b><br>단위: 권 · 5대 은행 기준</div>""", SRC2, DL),
    a_slide(4, n, """<h2>다이어리 구매는 <span class="hl">늘었다</span></h2>
<ul class="chk"><li>교보문고 온라인 다이어리<br>거래액 <span class="hl">약 +37%</span> (9/1~11/24)</li><li>29CM 다이어리·노트<br>거래액 <span class="hl">2배 이상</span> (11/1~25)</li><li>에이블리 다이어리<br>거래액 <span class="hl">+37%</span> (9월부터)</li></ul>
<p class="lead" style="font-size:34px">모두 전년 같은 기간 대비</p>""", SRC2B, DL),
    a_slide(5, n, f"""<h2>새해 준비 <span class="hl">2027 달력템</span></h2>
<ol class="prod"><li><b>1</b><img src="{img(DESK)}"><div>2027 스탠딩 캘린더 중<span>모닝글로리 · 탁상용</span></div></li>
<li><b>2</b><img src="{img(WALL)}"><div>2027 패턴 벽걸이 달력<span>탐사 · A3 크기</span></div></li>
<li><b>3</b><img src="{img(DIARY)}"><div>2027 위클리 다이어리<span>인디고 오피셜 · A5 크기</span></div></li></ol>
<p class="lead" style="font-size:36px">🔗 프로필 링크 → 12/17 저녁 ①~③</p>""", "", DL),
]
write(DATE, "A2", a2, {
    "title": "은행 달력 606만부 찍어도 품귀",
    "slot": 2,
    "caption": f"""{DISC}

[생활뉴스] 은행 달력 606만부 찍어도 품귀 📅 "걸어두면 돈 들어온다"

· 5대 은행(KB국민·신한·하나·우리·NH농협) 2027년 달력 총 606만부, 지난해보다 약 2만7000부 증가
· 탁상 380만부(+1.8%), 벽걸이 226만부(-1.7%)
· 은행 다이어리·수첩은 18만3000권 → 15만8000권으로 13.8% 감소
· 교보문고 온라인 다이어리 거래액(9/1~11/24) 전년 동기 대비 약 37% 증가

✔ "돈 들어온다"는 건 속설일 뿐, 과학적 근거는 없어요
✔ 은행 달력은 지점마다 배부 시기·수량이 달라요. 가기 전에 전화로 확인
✔ 새 달력엔 가족 생일·기념일부터 옮겨 적기

🔗 2027 달력템 ①~③은 프로필 링크에 있어요
🛒 더 많은 생활템은 @0315_pick

출처: 마이데일리·아시아경제·M이코노미뉴스(2026.12.7), 레이디경향(2026.12.8), 서울경제TV(2026.11.28)

#광고 #생활뉴스 #은행달력 #2027달력 #탁상달력 #다이어리 #새해준비""",
    "products": [prod(1, DESK, N_DESK, "A"), prod(2, WALL, N_WALL, "A"), prod(3, DIARY, N_DIARY, "A")],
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


write(DATE, "B", [poll("추워진다는데 🥶<br>우리 집 수도 대비는?", "서울 아침 최저 금 영하 1도, 토 영하 4도 · 기상청",
                       [("헌옷·수건 채우기", "안 입는 옷 총출동"), ("관리실만 믿는다", "방송 나오면 그때"),
                        ("계량기가 어디 있지?", "한 번도 본 적 없음"), ("보온커버 씌우기", "패딩은 계량기도 입는다")], MET)], {
    "title": "한파 전 우리 집 수도 대비 투표",
    "slot": 1,
    "caption": f"""{DISC}

📊 추워진다는데 🥶 우리 집 수도 대비는?
댓글에 번호로 투표해주세요!

1️⃣ 헌옷·수건 채우기
2️⃣ 관리실만 믿는다
3️⃣ 계량기가 어디 있지?
4️⃣ 보온커버 씌우기

※ 서울 아침 최저 18일(금) 영하 1도, 19일(토) 영하 4도 (기상청 예보, 이코노미톡뉴스·이투데이 12/17)

🔗 4번 수도계량기 보온커버 링크는 프로필에
👥 계량기 위치 모를 것 같은 친구 태그

#광고 #투표 #공감 #영하권 #동파예방 #자취생활""",
    "products": [prod(1, MET, N_MET, "B")],
})

write(DATE, "B2", [poll("2027년 달력 📅<br>어디서 구해?", "5대 은행 달력 606만부 찍어도 품귀 · 아시아경제",
                        [("은행 달력", "걸어두면 돈 들어온다?"), ("회사·가게에서 받기", "공짜가 최고"),
                         ("폰 캘린더면 충분", "종이는 안 쓴 지 오래"), ("내 취향으로 산다", "벽에 걸 건 예뻐야지")], WALL)], {
    "title": "2027년 달력 어디서 구하나 투표",
    "slot": 2,
    "caption": f"""{DISC}

📊 2027년 달력 📅 어디서 구해?
댓글에 번호로 투표해주세요!

1️⃣ 은행 달력
2️⃣ 회사·가게에서 받기
3️⃣ 폰 캘린더면 충분
4️⃣ 내 취향으로 산다

※ 5대 은행 2027년 달력은 총 606만부인데도 품귀 (아시아경제 12/7)

🔗 4번 탐사 2027 A3 벽걸이 달력 링크는 프로필에
👥 벌써 새해 준비 끝낸 친구 태그

#광고 #투표 #공감 #2027달력 #은행달력 #새해준비""",
    "products": [prod(1, WALL, N_WALL, "B")],
})

# ═════════ C · 상품소개 ═════════
NOTE = "12/17 쿠팡 검색 기준 · 가격은 바뀔 수 있어요"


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
    c_cover("토요일 아침 서울 영하 4도 🥶", "얼기 전에", "수도 보온템", "BEST3", [MET, TAP, TAPE]),
    c_prod(1, "0334", MET, "수도계량기<br>보온커버", ["패딩형 커버 1개", "계량기와 양옆 배관을 감싸는 모양", "설치 전 계량기 크기 확인"],
           ["💰 9천원대", "🚀 로켓배송"]),
    c_prod(2, "0335", TAP, "수도꼭지<br>보온 커버 2개", ["야외 수도꼭지에 씌우는 타입", "마당·옥상·베란다 수도에", "씌우기 전 물기 닦기"],
           ["💰 7천원대", "🚀 로켓배송"]),
    c_prod(3, "0336", TAPE, "수도관<br>보온테이프", ["2m 길이 3개 구성", "배관에 빙 둘러 감는 스펀지형", "노출된 수도관에"],
           ["💰 1만원대", "🚀 로켓배송"]),
    c_howto("0334~0336"),
], {
    "title": "얼기 전에 수도 보온템 BEST3",
    "slot": 1,
    "caption": f"""{DISC}

토요일 아침 서울 영하 4도 🥶 얼기 전에 챙기는 수도 보온템 BEST3

❤️구매 방법❤️
프로필 링크 클릭 → 품번 검색

1. 수도계량기 동파방지 패딩 보온커버 💛 품번 0334
계량기와 양옆 배관을 감싸는 모양. 크기 확인 후 구매!

2. 겨울 수도꼭지 동파방지 보온 커버 2개 💛 품번 0335
마당·옥상 등 야외 수도꼭지에 씌우는 타입.

3. 수도관 동파방지 보온테이프 2m 3개 💛 품번 0336
노출된 배관에 빙 둘러 감는 스펀지형.

✔ 계량기함 빈 공간은 마른 헌옷·수건으로 채워 주세요

※ 날씨: 기상청 예보(이코노미톡뉴스·이투데이 12/17)
※ {NOTE}

#광고 #쿠팡추천템 #동파방지 #수도계량기 #보온커버 #겨울준비 #생활용품""",
    "products": [prod(1, MET, N_MET, "C", "0334"), prod(2, TAP, N_TAP, "C", "0335"), prod(3, TAPE, N_TAPE, "C", "0336")],
})

write(DATE, "C2", [
    c_cover("새해까지 15일 📅", "미리 준비하는", "2027 달력템", "BEST3", [DESK, WALL, DIARY]),
    c_prod(1, "0337", DESK, "2027 모닝<br>스탠딩 캘린더 중", ["모닝글로리", "책상에 세워 두는 탁상 달력", "깔끔한 디자인"],
           ["💰 4천원대", "🚀 로켓배송"]),
    c_prod(2, "0338", WALL, "2027 A3 패턴<br>벽걸이 달력", ["탐사", "2026년 11월부터 14개월 구성", "한 달씩 보는 월캘린더"],
           ["💰 6천원대", "🚀 로켓배송"]),
    c_prod(3, "0339", DIARY, "2027 오피셜<br>위클리 다이어리", ["인디고 · A5 크기", "일주일 단위로 쓰는 위클리", "업무 일정 정리용"],
           ["💰 1만원대", "🚀 로켓배송"]),
    c_howto("0337~0339"),
], {
    "title": "미리 준비하는 2027 달력템 BEST3",
    "slot": 2,
    "caption": f"""{DISC}

새해까지 15일 📅 미리 준비하는 2027 달력템 BEST3

❤️구매 방법❤️
프로필 링크 클릭 → 품번 검색

1. 모닝글로리 2027 모닝 스탠딩 캘린더 중 💛 품번 0337
책상에 세워 두는 탁상 달력.

2. 탐사 2027 A3 패턴 벽걸이 달력 💛 품번 0338
2026년 11월부터 쓰는 14개월 구성, 사자마자 걸어도 OK.

3. 인디고 2027 오피셜 A5 위클리 다이어리 💛 품번 0339
일주일 단위로 쓰는 업무용 다이어리.

✔ 올해 은행 달력은 606만부를 찍어도 품귀래요

※ 출처: 아시아경제(12/7)
※ {NOTE}

#광고 #쿠팡추천템 #2027달력 #탁상달력 #벽걸이달력 #다이어리 #새해준비""",
    "products": [prod(1, DESK, N_DESK, "C", "0337"), prod(2, WALL, N_WALL, "C", "0338"), prod(3, DIARY, N_DIARY, "C", "0339")],
})
print("ok")
