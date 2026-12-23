"""다음 발행 시각까지 남은 초를 출력한다(대기 체인용).

GitHub 의 schedule(cron)은 하루 몇 번만, 무작위로 늦게 돌아서 정시 발행이 안 된다.
그래서 publish.yml 은 발행 후 이 값만큼 기다렸다가 자기 자신을 다시 실행(workflow_dispatch)한다.
- 아직 안 올라간 게시물 중 가장 이른 발행 시각(지금 이후)을 찾는다.
- 6시간 안에 없으면 0 을 출력(체인 종료). 다음 날은 아침 콘텐츠 push(links/**)가 체인을 다시 시작한다.
- 최대 MAX_WAIT 초까지만 기다린다(그보다 멀면 MAX_WAIT 뒤 다시 계산).
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from common import iter_posts, load_config, missing_links, now_kst, publish_time  # noqa: E402

HORIZON = 6 * 3600
MAX_WAIT = 5 * 3600 + 40 * 60  # 작업 1개 최대 6시간 제한 안쪽
MAX_ATTEMPTS = 3


def main() -> int:
    cfg = load_config()
    now = now_kst()
    best = None
    for _, post in iter_posts():
        if post.get("status") in ("published", "hold", "missed") or post.get("attempts", 0) >= MAX_ATTEMPTS:
            continue
        if missing_links(post):
            continue
        sec = (publish_time(post, cfg) - now).total_seconds()
        if -4 * 3600 < sec <= 0:
            sec = 900  # 시간이 지났는데 아직 못 올린 글: 15분 뒤 다시 시도
        if 0 < sec <= HORIZON and (best is None or sec < best):
            best = sec
    print(int(min(best + 30, MAX_WAIT)) if best else 0)  # 30초 여유
    return 0


if __name__ == "__main__":
    sys.exit(main())
