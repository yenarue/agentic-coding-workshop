---
name: single-html-page-builder
description: "single-file HTML page 작업에서 index.html을 만들거나 수정할 때 쓰는 skill. html-builder agent를 사용해 index.html만 처리하고, 간단한 코드리뷰 검사를 수행한 뒤, 턴 종료 후 Stop hook으로 자동 commit 흐름을 연결한다."
---

# single-html-page-builder

단일 `index.html`만 다루는 재사용 workflow skill이다. 사용자의 자연어 요구사항을 받아 `html-builder` agent로 페이지를 만들거나 수정하고, 구현 후 간단한 코드리뷰 검사를 수행한다. 턴 종료 시에는 기존 Stop hook이 `index.html` 변경 여부를 기준으로 자동 commit을 처리한다.

## Workflow

1. 사용자의 페이지 요구사항을 확인한다.
2. 부족한 정보가 있으면 최대 3개만 질문한다.
3. 답변이 없으면 기본값으로 진행하고, 추정한 내용을 보고한다.
4. 확인된 `html-builder` agent name을 사용해 `index.html` 하나만 생성 또는 수정한다.
5. HTML/CSS/JS는 모두 `index.html` 안에 작성한다.
6. React, Vue, npm, 외부 CDN은 사용하지 않는다.
7. semantic HTML과 모바일 반응형 viewport를 적용한다.
8. 구현 후 코드리뷰를 수행한다.

## Code Review Check

- `<html`, `<head`, `<body` 존재 여부를 확인한다.
- `<style>` 존재 여부를 확인한다.
- viewport meta 존재 여부를 확인한다.
- 외부 CDN 또는 script import가 없는지 확인한다.
- 불필요한 추가 파일이 없는지 확인한다.
- `index.html` 외 파일이 수정되지 않았는지 확인한다.

## Stop Hook Linkage

- 이 skill은 hook을 직접 실행하지 않는다.
- 턴 종료 후 기존 Stop hook이 `index.html` 변경 여부를 기준으로 자동 commit을 처리한다고 안내한다.
- hook이나 `git push`는 직접 수행하지 않는다.

## Operating Notes

- 이 skill은 단일 HTML 페이지 작업에만 사용한다.
- `index.html` 외의 다중 파일 구조가 필요하면 이 workflow의 범위를 벗어난다.
- 별도 테스트 실행은 필요하지 않으면 수행하지 않고, 결과만 간단히 보고한다.
