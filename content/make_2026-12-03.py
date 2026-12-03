"""2026-12-03(목, 생활용품의 날) 게시물 6개 → docs/posts/2026-12-03/{A,B,C,A2,B2,C2}
점심: 비 그친 뒤 4일 아침 영하권·일교차 최대 17도 → 출근길 방한 생활템 / 퇴근길: 독감 의심환자 유행기준 3배·입원 970명 → 손씻기·마스크 위생템
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from templates import (A_CSS, AD, B_CSS, C_CSS, DISC, ROOT, a_slide, c_foot, c_prod, img, page, write)  # noqa: E402,F401

DATE = "2026-12-03"
DL = "2026.12.03 (목)"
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


FOOT, GLV, LEG = "9794063416", "9738541430", "9826376322"
MSK, HWS, SAN = "8918384370", "7706079868", "8213703748"
N_FOOT = "FOCUS 핫해요 발열 깔창 핫팩 남성용 30세트"
N_GLV = "내손품 스마트폰 터치 기모 방한장갑"
N_LEG = "라발스 1+1 기모 융털 방한 레그워머"
N_MSK = "플로라 KF94 국산 새부리형 마스크 대형 10매입×10개"
N_HWS = "닥터케이콩 버블킹 핸드워시 레몬향"
N_SAN = "퓨렐 휴대용 손소독제 59ml 2개"

# ═════════ A · 점심 12:00 — 비 그친 뒤 내일 아침 영하권 ═════════
SRC1 = "출처: 톱스타뉴스·월요신문(12/3), 세계일보(12/2) — 기상청"
n = 5
a1 = [
    a_slide(1, n, """<div class="tag">생활 · 날씨</div>
<h1>비 그치면<br><span class="hl">내일 아침 영하</span></h1>
<p class="lead">4일 아침 5~10도 뚝<br>일교차 최대 17도</p>""", SRC1, DL),
    a_slide(2, n, """<h2>오늘(3일) <span class="hl">날씨</span></h2>
<div class="fig"><div><small>서울 아침</small><strong>10도</strong></div><div><small>서울 낮</small><strong>13도</strong></div></div>
<div class="box">비는 <b class="hl">낮 12시~오후 3시</b> 사이 그쳐<br>서울 <b class="hl">오후 맑음</b></div>""", SRC1, DL),
    a_slide(3, n, """<h2>내일(4일) <span class="hl">출근길</span></h2>
<div class="fig"><div><small>아침 최저</small><strong>-3~8도</strong></div><div><small>낮 최고</small><strong>10~19도</strong></div></div>
<div class="box">파주 <b class="hl">-3도</b> · 이천 <b class="hl">-2도</b> · 수원 <b class="hl">0도</b><br>진주 일교차 <b class="hl">17도</b> (0도→17도)</div>""", SRC1, DL),
    a_slide(4, n, """<h2>이번 주 <span class="hl">체크</span></h2>
<ul class="chk"><li>내일 아침 <span class="hl">한 겹 더</span> 입기</li><li>5일(토) 전국 비 <span class="hl">10~60㎜</span></li><li>토요일 밤 중부 등 <span class="hl">시간당 10~20㎜</span></li><li>동해안 <span class="hl">강풍·너울</span> 주의</li></ul>""", SRC1, DL),
    a_slide(5, n, f"""<h2>출근길 <span class="hl">방한템</span></h2>
<ol class="prod"><li><b>1</b><img src="{img(FOOT)}"><div>발열 깔창 핫팩<span>FOCUS · 핫해요 30세트</span></div></li>
<li><b>2</b><img src="{img(GLV)}"><div>폰 터치 기모 장갑<span>내손품 · 방한장갑</span></div></li>
<li><b>3</b><img src="{img(LEG)}"><div>융털 레그워머<span>라발스 · 1+1</span></div></li></ol>
<p class="lead" style="font-size:36px">🔗 프로필 링크 → 12/3 점심 ①~③</p>""", "", DL),
]
write(DATE, "A", a1, {
    "title": "비 그친 뒤 4일 아침 영하권, 일교차 최대 17도",
    "slot": 1,
    "caption": f"""{DISC}

[생활뉴스] 비 그치면 내일 아침 영하 🥶 출근길 한 겹 더

· 3일(목) 서울 아침 10도·낮 13도, 비는 낮 12시~오후 3시 사이 그쳐
· 4일(금) 아침 기온 전날보다 5~10도가량 낮아져
· 4일 아침 최저 -3~8도, 낮 최고 10~19도
· 파주 -3도, 이천 -2도, 수원·춘천·대전 0도
· 진주 아침 0도 → 낮 17도, 일교차 17도
· 5일(토) 전국 비, 서울·경기·강원 등 10~60㎜

✔ 내일 출근길 장갑·핫팩 챙기기
✔ 주말 비 소식, 동해안은 강풍·너울 주의

🔗 출근길 방한템 ①~③은 프로필 링크에 있어요
🛒 더 많은 생활템은 @0315_pick

출처: 톱스타뉴스·월요신문(2026.12.03), 세계일보(2026.12.02) — 기상청 예보

#광고 #생활뉴스 #날씨 #한파 #출근길 #핫팩 #방한용품""",
    "products": [prod(1, FOOT, N_FOOT, "A"), prod(2, GLV, N_GLV, "A"), prod(3, LEG, N_LEG, "A")],
})

# ═════════ A2 · 퇴근길 18:00 — 독감 의심환자 유행기준 3배 ═════════
SRC2 = "출처: 세계일보(12/1·12/2)·YTN사이언스(11/30) — 질병관리청"
n = 5
a2 = [
    a_slide(1, n, """<div class="tag">생활 · 건강</div>
<h1>독감 환자<br><span class="hl">유행기준 3배</span></h1>
<p class="lead">입원환자 970명<br>지난 절기 정점보다 많아</p>""", SRC2, DL),
    a_slide(2, n, """<h2>독감 <span class="hl">의심환자</span></h2>
<div class="fig"><div><small>외래 1000명당</small><strong>41.1명</strong></div><div><small>유행기준</small><strong>12.9명</strong></div></div>
<div class="box">47주차(11월 셋째 주) 기준<br>병원급 입원 <b class="hl">970명</b></div>""", SRC2, DL),
    a_slide(3, n, """<h2>아이들이 <span class="hl">특히 많아</span></h2>
<div class="fig"><div><small>7~12세</small><strong>100.5명</strong></div><div><small>13~18세</small><strong>70.2명</strong></div></div>
<div class="box">RSV 입원도 <b class="hl">92명→214명</b><br>(병원급 입원, 44주→47주)</div>""", SRC2, DL),
    a_slide(4, n, """<h2>질병청 <span class="hl">예방수칙</span></h2>
<ul class="chk"><li>올바른 <span class="hl">손씻기</span></li><li><span class="hl">기침 예절</span> 지키기</li><li>붐비는 실내 <span class="hl">마스크</span></li><li>주기적 <span class="hl">환기</span> · 고위험군 <span class="hl">접종</span></li></ul>""", SRC2, DL),
    a_slide(5, n, f"""<h2>독감철 <span class="hl">위생템</span></h2>
<ol class="prod"><li><b>1</b><img src="{img(MSK)}"><div>KF94 새부리형<span>플로라 · 국산 대형</span></div></li>
<li><b>2</b><img src="{img(HWS)}"><div>거품 핸드워시<span>닥터케이콩 · 버블킹</span></div></li>
<li><b>3</b><img src="{img(SAN)}"><div>휴대용 손소독제<span>퓨렐 · 59ml 2개</span></div></li></ol>
<p class="lead" style="font-size:36px">🔗 프로필 링크 → 12/3 저녁 ①~③</p>""", "", DL),
]
write(DATE, "A2", a2, {
    "title": "독감 의심환자 유행기준 3배, 입원 970명",
    "slot": 2,
    "caption": f"""{DISC}

[생활뉴스] 독감 의심환자 유행기준 3배 😷 손씻기·마스크 챙기세요

· 47주차 외래 1000명당 독감 의심환자 41.1명 (유행기준 12.9명)
· 병원급 입원환자 970명 — 지난 절기 최고치보다 많아
· 7~12세 100.5명, 13~18세 70.2명으로 학령기에 많아
· RSV 입원도 44주 92명 → 47주 214명

✔ 올바른 손씻기·기침 예절
✔ 붐비는 실내에선 마스크, 주기적 환기
✔ 고위험군은 예방접종 서두르기

🔗 독감철 위생템 ①~③은 프로필 링크에 있어요
🛒 더 많은 생활템은 @0315_pick

출처: 세계일보(2026.12.01·12.02), YTN사이언스(2026.11.30) — 질병관리청 감염병 표본감시

#광고 #생활뉴스 #독감 #인플루엔자 #손씻기 #마스크 #손소독제""",
    "products": [prod(1, MSK, N_MSK, "A"), prod(2, HWS, N_HWS, "A"), prod(3, SAN, N_SAN, "A")],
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


write(DATE, "B", [poll("내일 아침 영하권!<br>나의 출근 방한템은? 🥶", "4일 아침 -3~8도, 전날보다 5~10도 뚝 · 기상청",
                       [("롱패딩 하나로 끝", "안에 뭘 입든"), ("목도리·장갑 풀장착", "얼굴만 빼꼼"),
                        ("그냥 버틴다", "멋은 추위를 이김"), ("신발 속 발열 깔창 핫팩", "발이 따뜻하면 다 따뜻")], FOOT)], {
    "title": "출근길 방한템 투표",
    "slot": 1,
    "caption": f"""{DISC}

📊 내일 아침 영하권! 나의 출근 방한템은? 🥶
댓글에 번호로 투표해주세요!

1️⃣ 롱패딩 하나로 끝
2️⃣ 목도리·장갑 풀장착
3️⃣ 그냥 버틴다
4️⃣ 신발 속 발열 깔창 핫팩

※ 4일 아침 최저 -3~8도, 전날보다 5~10도가량 낮아져 (기상청 예보, 톱스타뉴스 12/3·세계일보 12/2)

🔗 4번 FOCUS 발열 깔창 핫팩 링크는 프로필에
👥 발 시려서 맨날 동동거리는 친구 태그

#광고 #투표 #공감 #한파 #출근길 #핫팩""",
    "products": [prod(1, FOOT, N_FOOT, "B")],
})

write(DATE, "B2", [poll("독감 유행 중!<br>밖에서 돌아오면 나는? 🧼", "독감 의심환자 유행기준의 3배 · 질병관리청",
                        [("손부터 씻는다", "30초 꼼꼼히"), ("일단 눕는다", "씻는 건 나중에"),
                         ("물로만 대충", "비누는 사치"), ("손소독제 늘 들고 다님", "가방마다 하나씩")], SAN)], {
    "title": "독감철 손 위생 습관 투표",
    "slot": 2,
    "caption": f"""{DISC}

📊 독감 유행 중! 밖에서 돌아오면 나는? 🧼
댓글에 번호로 투표해주세요!

1️⃣ 손부터 씻는다
2️⃣ 일단 눕는다
3️⃣ 물로만 대충
4️⃣ 손소독제 늘 들고 다님

※ 47주차 외래 1000명당 독감 의심환자 41.1명, 유행기준 12.9명 (질병관리청, 세계일보 12/2)

🔗 4번 퓨렐 휴대용 손소독제 링크는 프로필에
👥 집에 오면 바로 눕는 친구 태그

#광고 #투표 #공감 #독감 #손씻기 #손소독제""",
    "products": [prod(1, SAN, N_SAN, "B")],
})

# ═════════ C · 상품소개 ═════════
NOTE = "12/3 쿠팡 검색 기준 · 가격은 바뀔 수 있어요"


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
    c_cover("내일 아침 영하 🥶", "출근길", "방한템", "BEST3", [FOOT, GLV, LEG]),
    c_prod(1, "0250", FOOT, "발열 깔창<br>핫팩", ["FOCUS 핫해요 깔창 핫팩", "신발에 깔기만", "남성용 30세트 · KC인증"],
           ["💰 1만원대", "📦 로켓배송"]),
    c_prod(2, "0251", GLV, "폰 터치<br>기모 장갑", ["내손품 방한장갑", "낀 채로 폰 터치", "논슬립 · 생활방수"],
           ["💰 1만원 이하", "📦 로켓배송"]),
    c_prod(3, "0252", LEG, "융털<br>레그워머", ["라발스 기모 레그워머", "다리·무릎까지 보온", "1+1 남녀공용"],
           ["💰 1만원대", "🚚 무료배송"]),
    c_howto("0250~0252"),
], {
    "title": "출근길 방한템 BEST3",
    "slot": 1,
    "caption": f"""{DISC}

내일 아침 영하 🥶 출근길 방한템 BEST3

❤️구매 방법❤️
프로필 링크 클릭 → 품번 검색

1. FOCUS 핫해요 발열 깔창 핫팩 💛 품번 0250
신발에 깔기만 하면 발이 따뜻하게. 남성용 30세트.

2. 내손품 스마트폰 터치 기모 방한장갑 💛 품번 0251
장갑 낀 채로 폰 터치, 논슬립·생활방수.

3. 라발스 1+1 기모 융털 레그워머 💛 품번 0252
다리·무릎까지 덮는 융털 토시, 남녀공용.

✔ 4일 아침 최저 -3~8도, 전날보다 5~10도가량 낮아져

※ 날씨: 기상청 예보(톱스타뉴스 12/3·세계일보 12/2)
※ {NOTE}

#광고 #쿠팡추천템 #생활용품 #핫팩 #터치장갑 #레그워머 #방한용품""",
    "products": [prod(1, FOOT, N_FOOT, "C", "0250"), prod(2, GLV, N_GLV, "C", "0251"), prod(3, LEG, N_LEG, "C", "0252")],
})

write(DATE, "C2", [
    c_cover("독감 유행기준 3배 😷", "독감철", "위생템", "BEST3", [MSK, HWS, SAN]),
    c_prod(1, "0253", MSK, "KF94<br>새부리형", ["플로라 KF94 국산 마스크", "새부리형 대형", "10매입 × 10개"],
           ["💰 1만원대", "😷 국산 KF94"]),
    c_prod(2, "0254", HWS, "거품<br>핸드워시", ["닥터케이콩 버블킹", "거품형 핸드워시", "레몬향"],
           ["💰 1만원 이하", "🚚 무료배송"]),
    c_prod(3, "0255", SAN, "휴대용<br>손소독제", ["퓨렐 휴대용 손소독제", "가방에 쏙 59ml", "2개 구성"],
           ["💰 1만원대", "📦 로켓배송"]),
    c_howto("0253~0255"),
], {
    "title": "독감철 위생템 BEST3",
    "slot": 2,
    "caption": f"""{DISC}

독감 유행기준 3배 😷 독감철 위생템 BEST3

❤️구매 방법❤️
프로필 링크 클릭 → 품번 검색

1. 플로라 KF94 국산 새부리형 마스크 대형 💛 품번 0253
붐비는 실내·대중교통용, 10매입×10개.

2. 닥터케이콩 버블킹 핸드워시 레몬향 💛 품번 0254
거품형 핸드워시로 손씻기 습관.

3. 퓨렐 휴대용 손소독제 59ml 2개 💛 품번 0255
가방·차에 하나씩 두는 휴대용.

✔ 47주차 독감 의심환자 1000명당 41.1명, 유행기준(12.9명)의 3배

※ 독감: 질병관리청(세계일보 12/2)
※ {NOTE}

#광고 #쿠팡추천템 #생활용품 #독감 #KF94마스크 #핸드워시 #손소독제""",
    "products": [prod(1, MSK, N_MSK, "C", "0253"), prod(2, HWS, N_HWS, "C", "0254"), prod(3, SAN, N_SAN, "C", "0255")],
})
print("ok")
