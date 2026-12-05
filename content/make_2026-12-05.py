"""2026-12-05(토, 소형가전의 날) 게시물 6개 → docs/posts/2026-12-05/{A,B,C,A2,B2,C2}
점심: 주말 전국 강한 겨울비, 많은 곳 120㎜ 이상 → 실내 빨래 말리는 가전 / 퇴근길: 목요일(10일)까지 비 소식, 수도권 10일 비 또는 눈 → 젖은 신발·눅눅함 잡는 가전
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from templates import (A_CSS, AD, B_CSS, C_CSS, DISC, ROOT, a_slide, c_foot, c_prod, img, page, write)  # noqa: E402,F401

DATE = "2026-12-05"
DL = "2026.12.05 (토)"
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


RACK, CIRC, DRY = "9824176866", "5346040112", "7216908117"
SHOE, STEAM, DEHUM = "9507113621", "6528214120", "8796985748"
N_RACK = "지은다솜 전기 온열 빨래건조대 접이식 (소형)"
N_CIRC = "듀플렉스 에어 서큘레이터 DP-24BF"
N_DRY = "마이디어 전기 건조기 3kg MD-H3TW"
N_SHOE = "주코 라비에어 신발건조기 ZS-JG911W"
N_STEAM = "필립스 핸디형 스팀다리미 1000 시리즈"
N_DEHUM = "LANGDOO 미니 제습기 DH06"

# ═════════ A · 점심 12:00 — 주말 강한 겨울비 ═════════
SRC1 = "출처: 이투데이·세계일보(12/4)·서울경제·톱스타뉴스(12/5) — 기상청"
n = 5
a1 = [
    a_slide(1, n, """<div class="tag">생활 · 날씨</div>
<h1>주말 겨울비<br><span class="hl">120㎜ 이상</span></h1>
<p class="lead">오늘(5일)~내일 전국에<br>돌풍·천둥번개 동반</p>""", SRC1, DL),
    a_slide(2, n, """<h2>5~6일 <span class="hl">예상 비</span></h2>
<div class="fig"><div><small>서울·인천·경기</small><strong>30~80㎜</strong></div><div><small>전북</small><strong>50~100㎜</strong></div></div>
<div class="box">강원 동해안·산지, 전북 등<br>많은 곳 <b class="hl">120㎜ 이상</b></div>""", SRC1, DL),
    a_slide(3, n, """<h2>비 · <span class="hl">바람</span></h2>
<div class="fig"><div><small>수도권 시간당</small><strong>20㎜</strong></div><div><small>순간풍속</small><strong>55㎞/h</strong></div></div>
<div class="box">서울 겨울 석 달 평년 비 <b class="hl">67.6㎜</b><br>이틀 새 그만큼 내릴 수도</div>""", SRC1, DL),
    a_slide(4, n, """<h2>오늘 <span class="hl">이것 조심</span></h2>
<ul class="chk"><li>지하차도·하천변 산책로 <span class="hl">피하기</span></li><li>낙엽이 막은 <span class="hl">배수구</span> 확인</li><li>서해안·남해안·제주 <span class="hl">강풍</span></li><li>기온은 평년보다 <span class="hl">높아요</span></li></ul>""", SRC1, DL),
    a_slide(5, n, f"""<h2>빨래는 <span class="hl">실내에서</span></h2>
<ol class="prod"><li><b>1</b><img src="{img(RACK)}"><div>전기 온열 빨래건조대<span>지은다솜 · 접이식 소형</span></div></li>
<li><b>2</b><img src="{img(CIRC)}"><div>에어 서큘레이터<span>듀플렉스 · DP-24BF</span></div></li>
<li><b>3</b><img src="{img(DRY)}"><div>전기 건조기 3kg<span>마이디어 · MD-H3TW</span></div></li></ol>
<p class="lead" style="font-size:36px">🔗 프로필 링크 → 12/5 점심 ①~③</p>""", "", DL),
]
write(DATE, "A", a1, {
    "title": "주말 전국 강한 겨울비, 많은 곳 120㎜ 이상",
    "slot": 1,
    "caption": f"""{DISC}

[생활뉴스] 주말 전국 강한 겨울비 🌧️ 많은 곳 120㎜ 이상

· 5일(토) 아침 전남·광주·제주부터 시작, 오후엔 전국으로
· 5~6일 예상 강수량: 서울·인천·경기 30~80㎜, 강원 30~100㎜, 전북 50~100㎜
· 강원 동해안·산지, 전북, 제주 산지 등 많은 곳 120㎜ 이상
· 수도권은 낮부터 자정까지 시간당 20㎜ 안팎 강한 비
· 순간풍속 시속 55㎞ 안팎, 서해안·남해안·제주는 시속 70㎞ 이상
· 서울 겨울(12~2월) 평년 강수량 67.6㎜ — 이틀 새 그만큼 내릴 수도
· 기온은 평년보다 높아요: 5일 낮 최고 10~18도

✔ 지하차도·하천변 산책로는 피하고, 낙엽 막힌 배수구 확인
✔ 빨래는 실내에서 말리기

🔗 실내 빨래 말리는 ①~③은 프로필 링크에 있어요
🛒 더 많은 소형가전은 @0315_pick

출처: 이투데이(2026.12.04)·세계일보(2026.12.04)·서울경제(2026.12.05)·톱스타뉴스(2026.12.05) — 기상청 예보

#광고 #생활뉴스 #날씨 #주말날씨 #겨울비 #실내건조 #빨래건조대""",
    "products": [prod(1, RACK, N_RACK, "A"), prod(2, CIRC, N_CIRC, "A"), prod(3, DRY, N_DRY, "A")],
})

# ═════════ A2 · 퇴근길 18:00 — 목요일까지 비 ═════════
SRC2 = "출처: 세계일보(12/4) — 기상청"
n = 5
a2 = [
    a_slide(1, n, """<div class="tag">생활 · 날씨</div>
<h1>다음 주도<br><span class="hl">목요일까지 비</span></h1>
<p class="lead">수도권 10일엔<br>비 또는 눈 가능성</p>""", SRC2, DL),
    a_slide(2, n, """<h2>날짜별 <span class="hl">비 소식</span></h2>
<ul class="chk"><li>5~6일(토·일) <span class="hl">강한 겨울비</span></li><li>7일(월) 전국 <span class="hl">흐리고 비</span></li><li>8일~10일 오전 <span class="hl">비 가능성</span></li><li>강원 9일 오후, 수도권 10일 <span class="hl">비 또는 눈</span></li></ul>""", SRC2, DL),
    a_slide(3, n, """<h2>서울 <span class="hl">기온</span></h2>
<div class="fig"><div><small>8일(화) 아침/낮</small><strong>7/11도</strong></div><div><small>11일(금) 아침/낮</small><strong>2/8도</strong></div></div>
<div class="box">평년보다 높다가<br>날이 갈수록 <b class="hl">기온 내려가요</b></div>""", SRC2, DL),
    a_slide(4, n, """<h2>출퇴근 <span class="hl">체크</span></h2>
<ul class="chk"><li>우산은 <span class="hl">가방에 상비</span></li><li>여벌 <span class="hl">양말</span> 챙기기</li><li>젖은 신발은 <span class="hl">그날 말리기</span></li><li>실내 <span class="hl">습기</span> 관리</li></ul>""", SRC2, DL),
    a_slide(5, n, f"""<h2>눅눅함 <span class="hl">잡기</span></h2>
<ol class="prod"><li><b>1</b><img src="{img(SHOE)}"><div>신발건조기<span>주코 라비에어 · ZS-JG911W</span></div></li>
<li><b>2</b><img src="{img(STEAM)}"><div>핸디형 스팀다리미<span>필립스 · 1000 시리즈</span></div></li>
<li><b>3</b><img src="{img(DEHUM)}"><div>미니 제습기<span>LANGDOO · DH06</span></div></li></ol>
<p class="lead" style="font-size:36px">🔗 프로필 링크 → 12/5 저녁 ①~③</p>""", "", DL),
]
write(DATE, "A2", a2, {
    "title": "다음 주도 목요일까지 비, 수도권 10일 비 또는 눈",
    "slot": 2,
    "caption": f"""{DISC}

[생활뉴스] 비 그쳐도 끝이 아니에요 ☔ 다음 주 목요일까지 비 소식

· 5~6일 주말 강한 겨울비에 이어 7일(월)도 전국 흐리고 비
· 8일부터 10일(목) 오전 사이에도 전국 대부분 비 가능성
· 강원은 9일 오후, 수도권은 10일 비 또는 눈으로 바뀔 가능성
· 서울 기온: 8일 아침 7도·낮 11도 → 11일 아침 2도·낮 8도
· 평년보다 높다가 날이 갈수록 기온이 내려가요

✔ 우산은 가방에, 여벌 양말도 하나
✔ 젖은 신발·옷은 그날 바로 말리기

🔗 눅눅함 잡는 ①~③은 프로필 링크에 있어요
🛒 더 많은 소형가전은 @0315_pick

출처: 세계일보(2026.12.04) — 기상청 중기예보

#광고 #생활뉴스 #날씨 #다음주날씨 #겨울비 #신발건조기 #제습기""",
    "products": [prod(1, SHOE, N_SHOE, "A"), prod(2, STEAM, N_STEAM, "A"), prod(3, DEHUM, N_DEHUM, "A")],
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


write(DATE, "B", [poll("주말 내내 비 🌧️<br>빨래는 어떻게?", "5~6일 많은 곳 120㎜ 이상 · 기상청",
                       [("다음 주로 미룬다", "일단 쌓아두기"), ("보일러 틀고 방에 널기", "방 안이 빨래방"),
                        ("코인빨래방 건조기", "우산 쓰고 출동"), ("온열 건조대에 착", "실내에서 뽀송")], RACK)], {
    "title": "비 오는 주말 빨래 투표",
    "slot": 1,
    "caption": f"""{DISC}

📊 주말 내내 비 🌧️ 빨래는 어떻게?
댓글에 번호로 투표해주세요!

1️⃣ 다음 주로 미룬다
2️⃣ 보일러 틀고 방에 널기
3️⃣ 코인빨래방 건조기
4️⃣ 온열 건조대에 착

※ 5~6일 전국 비, 많은 곳 120㎜ 이상 (기상청 예보, 이투데이 12/4·서울경제 12/5)

🔗 4번 지은다솜 전기 온열 빨래건조대 링크는 프로필에
👥 빨래 쌓인 친구 태그

#광고 #투표 #공감 #주말날씨 #겨울비 #빨래건조대""",
    "products": [prod(1, RACK, N_RACK, "B")],
})

write(DATE, "B2", [poll("목요일까지 비 예보 ☔<br>젖은 운동화는?", "8~10일 오전 전국 비 가능성 · 세계일보",
                        [("신문지 꾹꾹", "아날로그의 정석"), ("드라이기로 말리기", "30분째 윙윙"),
                         ("그냥 다른 신발", "신발장 총동원"), ("신발건조기에 꽂기", "자고 나면 뽀송")], SHOE)], {
    "title": "젖은 운동화 말리기 투표",
    "slot": 2,
    "caption": f"""{DISC}

📊 목요일까지 비 예보 ☔ 젖은 운동화는?
댓글에 번호로 투표해주세요!

1️⃣ 신문지 꾹꾹
2️⃣ 드라이기로 말리기
3️⃣ 그냥 다른 신발
4️⃣ 신발건조기에 꽂기

※ 7일(월) 전국 비, 8일~10일(목) 오전에도 전국 대부분 비 가능성 (기상청 예보, 세계일보 12/4)

🔗 4번 주코 라비에어 신발건조기 링크는 프로필에
👥 운동화 젖은 친구 태그

#광고 #투표 #공감 #겨울비 #운동화 #신발건조기""",
    "products": [prod(1, SHOE, N_SHOE, "B")],
})

# ═════════ C · 상품소개 ═════════
NOTE = "12/5 쿠팡 검색 기준 · 가격은 바뀔 수 있어요"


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
    c_cover("주말 겨울비 🌧️", "실내에서", "빨래 말리는", "BEST3", [RACK, CIRC, DRY]),
    c_prod(1, "0262", RACK, "전기 온열<br>빨래건조대", ["지은다솜 · 접이식 소형", "열선 히팅 방식", "수건·의류 실내 건조"],
           ["💰 8만원대", "📦 접이식"]),
    c_prod(2, "0263", CIRC, "에어<br>서큘레이터", ["듀플렉스 DP-24BF", "빨래 쪽으로 바람 보내기", "실내 공기 순환"],
           ["💰 1만원대", "📦 탁상형"]),
    c_prod(3, "0264", DRY, "전기 건조기<br>3kg", ["마이디어 MD-H3TW", "3kg 소형 건조기", "자가설치"],
           ["💰 19만원대", "📦 3kg"]),
    c_howto("0262~0264"),
], {
    "title": "실내에서 빨래 말리는 BEST3",
    "slot": 1,
    "caption": f"""{DISC}

주말 겨울비 🌧️ 실내에서 빨래 말리는 BEST3

❤️구매 방법❤️
프로필 링크 클릭 → 품번 검색

1. 지은다솜 전기 온열 빨래건조대 접이식 (소형) 💛 품번 0262
열선으로 데워서 말리는 접이식 건조대.

2. 듀플렉스 에어 서큘레이터 DP-24BF 💛 품번 0263
널어둔 빨래 쪽으로 바람 보내기.

3. 마이디어 전기 건조기 3kg MD-H3TW 💛 품번 0264
자가설치하는 3kg 소형 건조기.

✔ 5~6일 전국 비, 많은 곳 120㎜ 이상 — 빨래는 실내에서

※ 날씨: 기상청 예보(이투데이 12/4, 서울경제 12/5)
※ {NOTE}

#광고 #쿠팡추천템 #소형가전 #빨래건조대 #서큘레이터 #미니건조기 #실내건조""",
    "products": [prod(1, RACK, N_RACK, "C", "0262"), prod(2, CIRC, N_CIRC, "C", "0263"), prod(3, DRY, N_DRY, "C", "0264")],
})

write(DATE, "C2", [
    c_cover("목요일까지 비 ☔", "출퇴근", "눅눅함 잡는", "BEST3", [SHOE, STEAM, DEHUM]),
    c_prod(1, "0265", SHOE, "신발<br>건조기", ["주코 라비에어 ZS-JG911W", "운동화·부츠·장갑", "젖은 신발 그날 말리기"],
           ["💰 6만원대", "📦 부츠·장갑도"]),
    c_prod(2, "0266", STEAM, "핸디형<br>스팀다리미", ["필립스 1000 시리즈", "옷걸이에 건 채로 스팀", "출근 전 구김 펴기"],
           ["💰 3만원대", "📦 핸디형"]),
    c_prod(3, "0267", DEHUM, "미니<br>제습기", ["LANGDOO DH06", "만수 자동정지·수면모드", "옷장·드레스룸·욕실"],
           ["💰 11만원대", "📦 미니"]),
    c_howto("0265~0267"),
], {
    "title": "출퇴근 눅눅함 잡는 BEST3",
    "slot": 2,
    "caption": f"""{DISC}

목요일까지 비 ☔ 출퇴근 눅눅함 잡는 BEST3

❤️구매 방법❤️
프로필 링크 클릭 → 품번 검색

1. 주코 라비에어 신발건조기 ZS-JG911W 💛 품번 0265
젖은 운동화·부츠를 그날 바로.

2. 필립스 핸디형 스팀다리미 1000 시리즈 💛 품번 0266
옷걸이에 건 채로 구김 펴기.

3. LANGDOO 미니 제습기 DH06 💛 품번 0267
옷장·드레스룸·욕실 습기 관리.

✔ 7일(월) 전국 비, 8일~10일(목) 오전에도 비 가능성 — 수도권 10일 비 또는 눈

※ 날씨: 기상청 예보(세계일보 12/4)
※ {NOTE}

#광고 #쿠팡추천템 #소형가전 #신발건조기 #스팀다리미 #미니제습기 #겨울비""",
    "products": [prod(1, SHOE, N_SHOE, "C", "0265"), prod(2, STEAM, N_STEAM, "C", "0266"), prod(3, DEHUM, N_DEHUM, "C", "0267")],
})
print("ok")
