# Agentic AI Workshop Practice Repo

이 저장소는 삼성전자 `에이전틱 코딩(Agentic Coding) 실전과정` 자료를 바탕으로 한 실습 레포지토리입니다.
핵심 주제는 `LLM의 한계`, `하네스 엔지니어링`, `Agentic Coding 워크플로우`, 그리고 이를 실제 파일 수정과 테스트에 연결하는 방법입니다.

## 학습 포인트

- LLM은 정답 검증기가 아니라 생성기라는 점을 이해한다.
- Hallucination, 실시간성 한계, 기억 한계, 컨텍스트 한계를 구분한다.
- 좋은 결과는 좋은 모델만으로 나오지 않으며, 프롬프트 엔지니어링, 컨텍스트 엔지니어링, 하네스 엔지니어링이 함께 필요하다는 점을 익힌다.
- Agentic Coding은 `Explore -> Plan -> Code -> Test -> Commit` 반복 루프로 동작한다.
- Claude Code, Codex 같은 도구의 강점은 단발성 답변보다 프로젝트 단위 맥락 이해, 다중 파일 수정, 테스트 연계에 있다.

## 실습 흐름

- 먼저 `codex-project/AGENTS.md`의 작업 원칙을 확인한다.
- `codex-project/index.html`을 중심으로 화면 구조와 스타일을 수정한다.
- 필요하면 `codex-project/tools/hooks/auto_commit_index_html.py` 같은 훅 예제를 참고한다.
- 브라우저 또는 로컬 서버로 결과를 검증한다.
- 여행 페이지 템플릿처럼 step 단위로 작업을 분해하고, 필요한 경우 테스트와 자동 커밋 흐름까지 연결한다.

## 저장소 구성

- `codex-project/index.html`: 실제 페이지 본문
- `codex-project/weather-text.json`: 날씨 출력 예시 데이터
- `codex-project/weather-requests.txt`: 날씨 API 요청 기록
- `codex-project/tools/hooks/auto_commit_index_html.py`: `index.html` 자동 커밋용 훅 예제
- `codex-project/docs/hooks/auto_commit_index_html.md`: 훅 설명 문서
- `codex-project/AGENTS.md`: 프로젝트 작업 지침
- `codex-project/tools/mcp/firecrawl.mjs`: MCP 연동 예제

## 실행 방법

이 프로젝트는 별도 빌드 없이 정적 파일로 확인할 수 있습니다.

1. `codex-project/index.html`을 브라우저에서 직접 연다.
2. 또는 간단한 로컬 서버로 확인한다.

```bash
cd codex-project
python3 -m http.server 4173
```

그다음 브라우저에서 `http://localhost:4173`을 연다.

## 작업 기준

- 변경 범위는 실습 목적에 맞게 최소화한다.
- HTML, CSS, 정적 데이터 파일의 관계를 함께 확인한다.
- 수정 후에는 브라우저에서 화면이 정상 표시되는지 확인한다.
- 에이전트 작업을 쓸 때는 검증 기준, 권한 범위, 컨텍스트 관리가 함께 설계되어야 한다.

## 메모

- 이 레포는 학습용이므로 기능 확장보다 이해하기 쉬운 구조와 명확한 변경 기록이 중요하다.
- 실습 중 생성된 파일이나 훅 관련 산출물은 해당 디렉터리 안에서 관리한다.
