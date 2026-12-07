"""2026-12-07(월, 생활용품의 날) 게시물 6개 → docs/posts/2026-12-07/{A,B,C,A2,B2,C2}
점심: 대설인데 전국 겨울비, 목요일까지 오락가락 → 실내건조 빨래템 / 퇴근길: 상용직 가구 쓸 돈(처분가능소득) 첫 감소 → 대용량 생필품
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from templates import (A_CSS, AD, B_CSS, C_CSS, DISC, ROOT, a_slide, c_foot, c_prod, img, page, write)  # noqa: E402,F401

DATE = "2026-12-07"
DL = "2026.12.07 (월)"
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


DET, RACK, DEO = "8106337814", "7180955044", "2992065"
TIS, BIG, WET = "9422008152", "8700312265", "9616321052"
N_DET = "뷰카 퍼펙트 딥클린 실내건조용 액상세제 3L 2개"
N_RACK = "코멧 홈 접이식 대형 빨래건조대"
N_DEO = "샤프란 케어 섬유탈취제 상쾌한향 본품"
N_TIS = "깨끗한지 천연펄프 엠보싱 3겹 화장지 30롤 2개"
N_BIG = "크로바 액티브겔 세탁세제 일반드럼겸용 13L"
N_WET = "담다 클래식 캡형 물티슈 100매 10개"

# ═════════ A · 점심 12:00 — 대설인데 전국 겨울비 ═════════
SRC1 = "출처: 스페셜타임스·뉴스S·위키트리(12/7) — 기상청"
n = 5
a1 = [
    a_slide(1, n, """<div class="tag">생활 · 날씨</div>
<h1>대설인데<br><span class="hl">전국 겨울비</span></h1>
<p class="lead">목요일까지 비 오락가락<br>빨래는 실내건조로</p>""", SRC1, DL),
    a_slide(2, n, """<h2>오늘 <span class="hl">전국 기온</span></h2>
<div class="fig"><div><small>아침 최저</small><strong>7~15도</strong></div><div><small>낮 최고</small><strong>9~19도</strong></div></div>
<div class="box">평년보다 <b class="hl">높은</b> 기온<br>평년 아침 <b class="hl">영하 7~영상 3도</b></div>""", SRC1, DL),
    a_slide(3, n, """<h2>7~8일 <span class="hl">예상 비</span></h2>
<div class="fig"><div><small>강원 동해안·산지</small><strong>30~80㎜</strong></div><div><small>남부 일부</small><strong>10~60㎜</strong></div></div>
<div class="box">서울·인천·경기 <b class="hl">5~20㎜</b><br>순간풍속 <b class="hl">초속 15m</b> 안팎</div>""", SRC1, DL),
    a_slide(4, n, """<h2>이번 주 <span class="hl">이것도 체크</span></h2>
<ul class="chk"><li>8일 수도권 <span class="hl">늦은 오후</span> 그쳐</li><li>9·10일 다시 <span class="hl">전국 비</span></li><li>9일 강원 산지 눈 <span class="hl">5~20㎝</span></li><li>미세먼지는 <span class="hl">'좋음'</span></li></ul>""", SRC1, DL),
    a_slide(5, n, f"""<h2>비 오는 주 <span class="hl">빨래템</span></h2>
<ol class="prod"><li><b>1</b><img src="{img(DET)}"><div>실내건조용 세제<span>뷰카 · 3L 2개</span></div></li>
<li><b>2</b><img src="{img(RACK)}"><div>접이식 대형 건조대<span>코멧 홈</span></div></li>
<li><b>3</b><img src="{img(DEO)}"><div>섬유탈취제<span>샤프란 케어 · 상쾌한향</span></div></li></ol>
<p class="lead" style="font-size:36px">🔗 프로필 링크 → 12/7 점심 ①~③</p>""", "", DL),
]
write(DATE, "A", a1, {
    "title": "대설인데 전국 겨울비, 목요일까지 오락가락",
    "slot": 1,
    "caption": f"""{DISC}

[생활뉴스] 대설인데 전국 겨울비 ☔ 목요일까지 오락가락

· 7일(월) 아침 최저 7~15도, 낮 최고 9~19도 — 평년보다 높아
· 7~8일 예상 강수량: 강원 동해안·산지 30~80㎜(많은 곳 100㎜ 이상)
· 광주·전남, 부산·울산·경남 10~60㎜, 서울·인천·경기 5~20㎜
· 순간풍속 초속 15m 안팎(산지 20m 안팎)
· 8일 수도권은 늦은 오후 그치고, 9·10일 다시 전국 비
· 9일 강원 산지 눈 5~20㎝(많은 곳 30㎝ 이상)
· 미세먼지는 '좋음'

✔ 비 오는 날이 길어요 — 빨래는 실내건조로
✔ 남부·제주 오후 돌풍·천둥번개 주의

🔗 비 오는 주 빨래템 ①~③은 프로필 링크에 있어요
🛒 더 많은 생활템은 @0315_pick

출처: 스페셜타임스·뉴스S·위키트리(2026.12.07) — 기상청 예보

#광고 #생활뉴스 #날씨 #겨울비 #실내건조 #빨래건조대 #생활용품""",
    "products": [prod(1, DET, N_DET, "A"), prod(2, RACK, N_RACK, "A"), prod(3, DEO, N_DEO, "A")],
})

# ═════════ A2 · 퇴근길 18:00 — 상용직 가구 쓸 돈 첫 감소 ═════════
SRC2 = "출처: 이투데이(12/6)·YTN(11/26) — 국가데이터처"
n = 5
a2 = [
    a_slide(1, n, """<div class="tag">생활 · 소비</div>
<h1>소득 늘어도<br><span class="hl">쓸 돈은 줄었다</span></h1>
<p class="lead">상용직 가구 처분가능소득<br>3분기 기준 첫 감소</p>""", SRC2, DL),
    a_slide(2, n, """<h2>상용직 가구 <span class="hl">월평균</span></h2>
<div class="fig"><div><small>총소득</small><strong>+1.7%</strong></div><div><small>세금·이자 등</small><strong>+10.4%</strong></div></div>
<div class="box">쓸 수 있는 돈(처분가능소득)<br><b class="hl">546만원 · 0.8%↓</b></div>""", SRC2, DL),
    a_slide(3, n, """<h2>소득의 <span class="hl">24%</span>가 빠져나가</h2>
<div class="fig"><div><small>비소비지출 비중</small><strong>24.0%</strong></div><div><small>이자비용</small><strong>+17.5%</strong></div></div>
<div class="box">1년 전 비중 <b class="hl">22.1%</b><br>이자비용 월 <b class="hl">21만8805원</b></div>""", SRC2, DL),
    a_slide(4, n, """<h2>전체 가구 <span class="hl">3분기</span></h2>
<ul class="chk"><li>월평균 소득 <span class="hl">548만원</span>, 0.8%↑</li><li>물가 빼면 실질소득 <span class="hl">2.1%↓</span></li><li>실질 소비지출 <span class="hl">제자리</span></li><li>적자가구 비율 <span class="hl">24%</span></li></ul>""", SRC2, DL),
    a_slide(5, n, f"""<h2>쟁여두는 <span class="hl">생필품</span></h2>
<ol class="prod"><li><b>1</b><img src="{img(TIS)}"><div>3겹 화장지 30롤×2<span>깨끗한지 · 천연펄프</span></div></li>
<li><b>2</b><img src="{img(BIG)}"><div>대용량 세탁세제 13L<span>크로바 · 드럼겸용</span></div></li>
<li><b>3</b><img src="{img(WET)}"><div>캡형 물티슈 10팩<span>담다 클래식 · 100매</span></div></li></ol>
<p class="lead" style="font-size:36px">🔗 프로필 링크 → 12/7 저녁 ①~③</p>""", "", DL),
]
write(DATE, "A2", a2, {
    "title": "상용직 가구 쓸 돈 3분기 첫 감소, 소득 24%가 세금·이자 등으로",
    "slot": 2,
    "caption": f"""{DISC}

[생활뉴스] 소득 늘어도 쓸 돈은 줄었다 💸 상용직 가구 처분가능소득 첫 감소

· 올해 3분기 상용근로자 가구 월평균 총소득 718만5928원, 1년 전보다 1.7%↑
· 세금·이자·사회보험료 등 비소비지출 172만5528원, 10.4%↑
· 소득 중 비소비지출 비중 24.0%(1년 전 22.1%)
· 이자비용 월 21만8805원, 17.5%↑
· 처분가능소득 546만400원, 0.8%↓ — 3분기 기준 2019년 통계 개편 이후 첫 감소
· 전체 가구는 월평균 소득 548만원(0.8%↑), 실질소득 2.1%↓, 실질 소비지출 제자리

✔ 자주 쓰는 생필품은 단가 비교해서 대용량으로
✔ 쟁여둘 땐 보관 공간·유통기한도 함께 체크

🔗 쟁여두는 생필품 ①~③은 프로필 링크에 있어요
🛒 더 많은 생활템은 @0315_pick

출처: 이투데이(2026.12.06, 국가데이터처 가계동향조사 분석)·YTN(2026.11.26)

#광고 #생활뉴스 #가계동향 #생필품 #대용량 #화장지 #생활용품""",
    "products": [prod(1, TIS, N_TIS, "A"), prod(2, BIG, N_BIG, "A"), prod(3, WET, N_WET, "A")],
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


write(DATE, "B", [poll("목요일까지 비 ☔<br>이번 주 빨래는?", "7~8일 비, 9·10일 다시 전국 비 · 기상청",
                       [("비 그칠 때까지 미룬다", "양말 재고 확인"), ("빨래방 건조기로", "한 번에 뽀송"),
                        ("방에 널고 보일러", "습도는 덤"), ("실내건조 세제로 빨기", "꿉꿉한 냄새 잡기")], DET)], {
    "title": "비 오는 주 빨래 투표",
    "slot": 1,
    "caption": f"""{DISC}

📊 목요일까지 비 ☔ 이번 주 빨래는?
댓글에 번호로 투표해주세요!

1️⃣ 비 그칠 때까지 미룬다
2️⃣ 빨래방 건조기로
3️⃣ 방에 널고 보일러
4️⃣ 실내건조 세제로 빨기

※ 7~8일 전국 비, 9·10일 다시 전국 비 (기상청 예보, 위키트리 12/7)

🔗 4번 뷰카 실내건조용 세제 링크는 프로필에
👥 빨래 미루고 있는 친구 태그

#광고 #투표 #공감 #겨울비 #빨래 #실내건조""",
    "products": [prod(1, DET, N_DET, "B")],
})

write(DATE, "B2", [poll("쓸 돈은 줄었다 💸<br>생필품 아끼는 법은?", "상용직 가구 처분가능소득 0.8%↓ · 이투데이",
                        [("필요할 때 조금씩", "그때그때 산다"), ("1+1·할인 때만", "세일 알림 필수"),
                         ("브랜드 대신 PB상품", "가성비가 최고"), ("대용량으로 쟁이기", "화장지 30롤×2")], TIS)], {
    "title": "생필품 아끼는 법 투표",
    "slot": 2,
    "caption": f"""{DISC}

📊 쓸 돈은 줄었다 💸 생필품 아끼는 법은?
댓글에 번호로 투표해주세요!

1️⃣ 필요할 때 조금씩
2️⃣ 1+1·할인 때만
3️⃣ 브랜드 대신 PB상품
4️⃣ 대용량으로 쟁이기

※ 3분기 상용근로자 가구 처분가능소득 546만400원, 1년 전보다 0.8% 감소 (이투데이 12/6, 국가데이터처 가계동향조사 분석)

🔗 4번 깨끗한지 3겹 화장지 링크는 프로필에
👥 쟁이기 장인 친구 태그

#광고 #투표 #공감 #생필품 #절약 #대용량""",
    "products": [prod(1, TIS, N_TIS, "B")],
})

# ═════════ C · 상품소개 ═════════
NOTE = "12/7 쿠팡 검색 기준 · 가격은 바뀔 수 있어요"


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
    c_cover("목요일까지 비 ☔", "비 오는 주", "빨래템", "BEST3", [DET, RACK, DEO]),
    c_prod(1, "0274", DET, "실내건조용<br>세제", ["뷰카 퍼펙트 딥클린", "실내건조용 액상세제", "3L × 2개"],
           ["💰 1만원대", "📦 로켓배송"]),
    c_prod(2, "0275", RACK, "접이식 대형<br>빨래건조대", ["코멧 홈", "접이식 대형", "안 쓸 땐 접어서 보관"],
           ["💰 1만원대", "📦 로켓배송"]),
    c_prod(3, "0276", DEO, "섬유<br>탈취제", ["샤프란 케어", "상쾌한향 본품", "칙칙 뿌리는 스프레이"],
           ["💰 1만원대", "📦 로켓배송"]),
    c_howto("0274~0276"),
], {
    "title": "비 오는 주 빨래템 BEST3",
    "slot": 1,
    "caption": f"""{DISC}

목요일까지 비 ☔ 비 오는 주 빨래템 BEST3

❤️구매 방법❤️
프로필 링크 클릭 → 품번 검색

1. 뷰카 퍼펙트 딥클린 실내건조용 액상세제 3L 2개 💛 품번 0274
실내건조용으로 나온 액상세제.

2. 코멧 홈 접이식 대형 빨래건조대 💛 품번 0275
펼쳐서 널고, 안 쓸 땐 접어서 보관.

3. 샤프란 케어 섬유탈취제 상쾌한향 💛 품번 0276
덜 마른 옷·커튼에 칙칙.

✔ 7~8일 전국 비, 9·10일 다시 전국 비

※ 날씨: 기상청 예보(위키트리·스페셜타임스 12/7)
※ {NOTE}

#광고 #쿠팡추천템 #생활용품 #실내건조 #빨래건조대 #섬유탈취제 #겨울비""",
    "products": [prod(1, DET, N_DET, "C", "0274"), prod(2, RACK, N_RACK, "C", "0275"), prod(3, DEO, N_DEO, "C", "0276")],
})

write(DATE, "C2", [
    c_cover("쓸 돈은 줄었다 💸", "쟁여두는", "생필품", "BEST3", [TIS, BIG, WET]),
    c_prod(1, "0277", TIS, "3겹<br>화장지", ["깨끗한지 천연펄프", "엠보싱 3겹", "30롤 × 2개"],
           ["💰 2만원대", "🚚 무료배송"]),
    c_prod(2, "0278", BIG, "대용량<br>세탁세제", ["크로바 액티브겔", "일반·드럼 겸용", "13L 말통"],
           ["💰 1만원대", "🧺 13L"]),
    c_prod(3, "0279", WET, "캡형<br>물티슈", ["담다 클래식", "캡형 100매", "10팩 묶음"],
           ["💰 1만원대", "🚚 무료배송"]),
    c_howto("0277~0279"),
], {
    "title": "쟁여두는 생필품 BEST3",
    "slot": 2,
    "caption": f"""{DISC}

쓸 돈은 줄었다 💸 쟁여두는 생필품 BEST3

❤️구매 방법❤️
프로필 링크 클릭 → 품번 검색

1. 깨끗한지 천연펄프 엠보싱 3겹 화장지 30롤 2개 💛 품번 0277
천연펄프 3겹, 30롤 두 팩.

2. 크로바 액티브겔 세탁세제 일반드럼겸용 13L 💛 품번 0278
일반·드럼 겸용 대용량 말통.

3. 담다 클래식 캡형 물티슈 100매 10개 💛 품번 0279
캡형 100매, 10팩 묶음.

✔ 3분기 상용직 가구 처분가능소득 0.8% 감소

※ 이투데이(12/6, 국가데이터처 가계동향조사 분석)
※ {NOTE}

#광고 #쿠팡추천템 #생활용품 #생필품 #화장지 #세탁세제 #물티슈""",
    "products": [prod(1, TIS, N_TIS, "C", "0277"), prod(2, BIG, N_BIG, "C", "0278"), prod(3, WET, N_WET, "C", "0279")],
})
print("ok")
