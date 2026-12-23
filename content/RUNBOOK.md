# 매일 콘텐츠 제작 순서 (예약 작업용)

0315 미디어 3채널(@0315news · @0315_zzal · @0315_pick)의 **오늘자** 게시물을 만든다.
발행은 GitHub Actions(publish.yml)가 한다: 시간이 됐고 링크가 다 채워진 게시물만 올라간다.
(12/4부터) GitHub cron 은 하루 몇 번만 늦게 돌아서, publish.yml 은 발행 후 다음 발행 시각까지 기다렸다가 자기 자신을 다시 실행한다(scripts/next_due.py).
체인은 아침 콘텐츠 push(links/** 변경)로 시작되므로 **links.py make 결과를 반드시 커밋·push** 한다.
**채널마다 하루 2개(총 6개)**. 발행 시각(KST, config/channels.json 의 times):
| 채널 | 1회차(slot 1, 폴더 A·B·C) | 2회차(slot 2, 폴더 A2·B2·C2) |
| A 뉴스 | 12:00 | 18:00 |
| B 짤 | 12:20 | 18:30 |
| C 픽 | 12:40 | 19:00 |
**형식(12/23 변경): 1회차 = 카드, 2회차(퇴근길) = 릴스 영상.** 두 달간 카드만으로 조회수가 거의 0이라, 팔로워가 아닌 사람에게도 보여 주는 릴스를 섞어 비교한다.
2회차도 카드를 함께 만든다(릴스 처리가 실패하면 발행 스크립트가 카드로 대신 올림).
post.json 에 "slot": 1 또는 2 를 넣는다. 1회차와 2회차는 주제·상품을 다르게(같은 날 분야는 같아도 됨).
매일 오전 9시 예약 작업이 혼자 만든다(파트너스 API 사용, 사용자 컴퓨터 불필요). 점심 게시물(12:00) 전에 6개 모두 push 를 끝낸다.

## 1. 오늘 분야 정하기
config/channels.json 의 weekly_plan 에서 오늘 요일 분야(생활용품/식품/소형가전/특이한 상품)를 고른다.
지난 게시물(docs/posts/*/*/post.json)과 상품이 겹치지 않게 한다.

## 2. 소재 찾기
- **금지 주제: 정치(선거·정당·정치인·정책 논쟁), 전쟁·무력 충돌·테러·군사.** 사건사고·재난 피해를 상품 판매로 잇지 않는다. (config/channels.json banned_topics)
- A(뉴스): 오늘·어제 실제 뉴스 중 오늘 분야 상품과 자연스럽게 이어지는 생활 정보 기사. WebSearch 로 2곳 이상 확인,
  모든 수치에 출처(언론사·날짜) 표기. 지어낸 수치 금지.
- B(짤): 같은 주제로 공감 투표 1장(질문 + 보기 3~4개, 마지막 보기에 상품 연결). 결과 수치 지어내지 않음.
  커뮤니티 글은 소재 참고만, 캡처 금지.
- C(픽): 같은 주제 상품 BEST3, 상품마다 1장 + 표지 + 구매방법 장. 품번은 아래 "품번" 항목대로.

## 품번 (세 채널 공통, 상품 1개 = 번호 1개)
- 번호는 직접 정하지 않는다. templates 의 **code_for(상품번호)** 를 부르면 이미 소개한 상품은 기존 번호, 새 상품은 다음 번호가 나온다(config/product_codes.json 에 저장, 반드시 함께 커밋).
- A·B·C 모든 게시물의 products[].code 와 본문·카드에 품번을 적는다. 예: "품번 0373 → 프로필 링크에서 번호 검색". "12/23 점심 ①~③" 식 안내는 쓰지 않는다.
- 마지막에 python3 scripts/codes.py 로 빠진 번호를 채우고 python3 scripts/linkpage.py 가 오류 없이 도는지 확인.
- 프로필 링크 페이지는 전체 상품을 번호로 찾는 한 페이지다. 다른 채널 이름은 페이지에 넣지 않는다.

## 릴스 만들기 (A2·B2·C2)
- write(..., reel={...}) 로 장면을 적고 python3 scripts/reel.py docs/posts/<날짜>/{A2,B2,C2} 실행. 장면 형식은 scripts/reel.py 맨 위 설명, 예시는 docs/posts/2026-12-23/{A2,B2,C2}/reel.json.
- 10~13초. **첫 화면이 전부다**: 뉴스 제목이 아니라 보는 사람 이야기로, 3줄 이내("20대 3명 중 1명 '나한테 줄래'"). 장면마다 글 한 가지만.
- A: hook → fact 2~3개 → cta / B: hook → poll → (fact) → cta / C: hook(사진) → prod 3개 → cta
- 수치는 본문과 같은 출처만, fact 의 src 에 적는다. 광고 띠는 스크립트가 영상 내내 넣는다(빼지 않기).
- "글자가 넘치는 장면" 오류가 나면 문구를 줄인다. ffmpeg 로 몇 장면을 뽑아 직접 확인.
- 매일 같은 첫 문장·구성을 되풀이하지 않는다.

## 본문
- [광고] 줄 바로 다음 첫 문장은 친구에게 보내고 싶은 한마디로. 해시태그는 **최대 5개**(인스타 제한, #광고 포함).

## 3. 상품 고르기 + 파트너스 링크 (쿠팡 파트너스 API, 컴퓨터 필요 없음)
- requests/<날짜>.json 에 검색어를 적어 push → products.yml(GitHub Actions)이 API로 검색·대표사진 저장·채널별 링크 생성
  → catalog/<날짜>.json 커밋. 끝날 때까지 기다렸다가 git pull.
  형식: {"searches":[{"key":"A","keyword":"가습기","limit":8}, ...]}  (key = 그 상품을 쓸 채널, 링크 subId 가 채널별로 붙음)
  끝났는지 확인: gh api "repos/315tools/0315-media/actions/workflows/products.yml/runs?per_page=1" 의 status/conclusion.
- **검색 API 는 시간당 약 10회 제한** → 하루 검색어 8개 이하. 같은 상품을 여러 채널에 쓰면 채널마다 key 를 달리해 따로 검색하지 말고,
  필요하면 "urls":[{"key":"B","url":"https://www.coupang.com/vp/products/<번호>"}] 로 그 채널 링크만 추가 생성.
- catalog 의 affiliate_url 이 null 인 상품 = 판매자 제한(링크 불가) → 쓰지 않는다.
- 사진은 catalog 의 image(assets/products/<번호>.jpg, 쿠팡이 파트너스용으로 주는 대표 이미지)만 쓴다.
- 후보 중 가격·로켓배송·상품명(과장 없는 것)을 보고 고른다. 상품명은 짧게 다듬되 사실과 다르게 바꾸지 않는다.
- post.json 의 products[].affiliate_url 에 catalog 링크를 바로 넣는다(links/<날짜>.md 는 기록용으로 links.py make 후 그대로 커밋).

## 4. 만들기
- content/make_2026-12-23.py 를 본떠(품번은 code_for 로 바꾸고 A2·B2·C2 에 reel 추가) content/make_<날짜>.py 를 만든다(디자인 틀은 content/templates.py 에서 import, write(날짜, 폴더, 슬라이드, post), 링크는 catalog 에서 link(pid, 채널)로) 내용·상품·사진(img(상품번호))만 바꾼다. img() 는 assets/products/<번호>.jpg 를 읽음.
  디자인(CSS)·광고 표시(맨 위 광고 띠, 캡션 첫 줄 [광고] 문구, 첫 해시태그 #광고)는 그대로 유지.
- 실행: python3 content/make_<날짜>.py
- 렌더: python3 scripts/render.py docs/posts/<날짜>/{A,B,C,A2,B2,C2}  (make 후 반드시 여섯 개 모두) → 릴스: python3 scripts/reel.py docs/posts/<날짜>/{A2,B2,C2}
- 링크 기록: python3 scripts/links.py make <날짜> (post.json 에 이미 들어간 링크가 그대로 적힘). 비어 있는 칸이 없어야 발행된다.
- 렌더된 jpg 몇 장을 직접 열어 겹침·잘림·오탈자 확인.

## 구매 안내 문구 (현재 방식)
- **프로필 링크만 안내한다.** "댓글에 '링크' 남기면 DM" 문구는 쓰지 않는다(자동 DM 아직 없음). C 의 구매방법 장도 "프로필 링크 → 품번 검색" 1가지로.
- 자동 DM 이 연결되면 이 항목을 바꾼다.
- **쿠팡 인플루언서 자동 DM 재신청 알림:** 10/22 신청 시 "참여 기준 미충족"으로 거절됨(팔로워 부족 추정). 사용자 결정: 팔로워가 쌓이면 다시 신청.
  reports/accounts.json(매일 check.yml 이 갱신, 조회수는 reports/insights.json)에서 어느 계정이든 팔로워 1,000 이상이면 보고 끝에
  "@계정 팔로워 N명 — 쿠팡 인플루언서 자동 DM 재신청해 볼까요?" 한 줄을 붙인다.

## 5. 올리기
git add -A; git commit; git pull --rebase; git push. (커밋 메시지 끝 Co-Authored-By 줄 유지)
미리보기: python3 scripts/preview.py <날짜> <출력.html> → Artifact 로 게시해 사용자에게 보여 준다.

## 6. 보고 (한국어 존댓말, 짧게)
오늘 주제, 채널별 상품, 발행 시각, 링크 비어 있는 상품(있으면 사용자가 채울 곳: links/<날짜>.md).

## 발행 안전장치 (12/23)
- 올리기 직전에 같은 글이 이미 있는지 인스타에서 확인한다. 10/30~11/20 에 인스타가 오류를 보내면서도 실제로는 올려서 같은 글이 최대 4번 올라갔다.
- 예정보다 4시간 넘게 늦은 글은 올리지 않고 "missed" 로 남긴다. missed·failed 가 있으면 보고에 적는다.
- slides/*.html 은 저장소에 올리지 않는다(.gitignore). 공개 폴더 용량 한도 때문.
