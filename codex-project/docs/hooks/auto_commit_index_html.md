# auto_commit_index_html hook

이 문서는 Codex `Stop` 훅이 `index.html` 변경이 있을 때만 자동 커밋하도록 만드는 구성과 동작을 설명한다.

## 목적

- Codex 작업 종료 시 `index.html`만 자동 커밋한다.
- `index.html` 변경이 없으면 아무 작업도 하지 않는다.
- `index.html` 외 파일은 자동 커밋 대상에 넣지 않는다.

## 파일 구조

- [`.codex/rules/default.rules`](/Users/yenarue/Developers/agentic-ai-workshop/codex-project/.codex/rules/default.rules)
- [`.codex/hooks.json`](/Users/yenarue/Developers/agentic-ai-workshop/codex-project/.codex/hooks.json)
- [`tools/hooks/auto_commit_index_html.py`](/Users/yenarue/Developers/agentic-ai-workshop/codex-project/tools/hooks/auto_commit_index_html.py)
- `.codex/logs/auto_commit_index_html.log`는 wrapper 실행 시 자동 생성된다.

## Rules 역할

- Codex가 sandbox 밖에서 실행할 수 있는 명령을 `python3 tools/hooks/auto_commit_index_html.py`와 `py tools/hooks/auto_commit_index_html.py`로만 제한한다.
- `git commit`, `git add .`, `git add -A`, `py` 단독 실행은 허용하지 않는다.
- 다른 shell 명령은 이 규칙으로 자동 허용하지 않는다.

## Stop 훅 역할

- `.codex/hooks.json`의 `Stop` 이벤트가 wrapper를 호출한다.
- macOS/Linux는 `python3 tools/hooks/auto_commit_index_html.py`를 사용한다.
- Windows는 `py tools/hooks/auto_commit_index_html.py`를 사용한다.

## Wrapper 동작

1. `git rev-parse --show-toplevel`로 repo root를 찾는다.
2. `.codex/logs/auto_commit_index_html.log`를 append 모드로 연다.
3. 실행 시각, repo root, Python executable, OS 정보를 기록한다.
4. Python, Git, Git repo 여부, `index.html` 존재 여부, `git user.name`, `git user.email`, `.git/index.lock` 존재 여부를 확인한다.
5. `git status --porcelain -- index.html`로 `index.html` 변경만 확인한다.
6. 변경이 없으면 `NO_INDEX_HTML_CHANGE`를 출력하고 종료한다.
7. 변경이 있으면 `git add -- index.html`만 실행한다.
8. `pre-commit`이 설치되어 있으면 `sys.executable -m pre_commit run --files index.html`를 실행한다.
9. `pre-commit`이 없으면 `PRE_COMMIT_NOT_INSTALLED_SKIP`을 기록하고 계속 진행한다.
10. `pre-commit` 실패 시 `PRE_COMMIT_FAILED`를 기록하고 종료한다.
11. 다시 `git add -- index.html`만 실행한다.
12. `git diff --cached --quiet -- index.html`로 staged 변경을 확인한다.
13. staged 변경이 없으면 `NO_STAGED_INDEX_HTML_CHANGE`를 기록하고 종료한다.
14. staged 변경이 있으면 `git commit -m "auto: update index.html"`을 실행한다.
15. 성공 시 `COMMIT_SUCCESS`와 commit hash를 기록한다.
16. 실패 시 `GIT_COMMIT_FAILED`와 에러 메시지를 기록한다.

## 로그 위치

- 로그 파일: `.codex/logs/auto_commit_index_html.log`
- 로그 디렉터리가 없으면 wrapper가 생성한다.
- 로그 파일은 자동 커밋 대상에 포함하지 않는다.

## Trust 필요 여부

- 이 `Stop` 훅은 프로젝트 로컬 `.codex/` 레이어가 trusted 상태여야 실행될 수 있다.
- Codex CLI에서는 `/hooks`로 훅 정의를 확인하고 trust 해야 한다.

## 테스트 방법

- 이번 턴에서는 실제 테스트를 실행하지 않는다.
- 이후 검증 시에는 `Stop` 훅을 trusted 상태로 둔 뒤 `index.html` 수정 유무에 따라 로그와 커밋 결과를 확인하면 된다.
