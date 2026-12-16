# 출처와 검증 범위

이 팩에는 **사용자 지침**, **팩이 제안하는 기본안**, **대상 프로젝트에서 확인할 사실**이 함께 있다. 설계 사례와 설정 예시는 선택을 돕는 자료다. 특정 표준의 적합성이나 서비스 사용 승인을 입증하지 않는다.

## 현재 근거

아래 날짜는 이 팩에서 자료를 확인한 날이다. 제품의 출시일이나 설치해야 하는 버전을 의미하지 않는다.

| 근거 | 구분과 확인일 | 적용 범위와 한계 |
|---|---|---|
| [저장소의 보안 및 작업 규칙](../../AGENTS.md) | 프로젝트 지침 · 2026-12-15 | 승인 범위, 정보 보호, 금지 작업과 위험 보고. 외부 도구 또는 특정 목적지의 승인 내역은 포함하지 않는다. |
| 스킬팩 개발 원칙 | 팩 기본안 · 2026-12-15 | 기술 기본값, 구현 순서, 리팩토링 조건. [개발 원칙](../principles/engineering-principles.md)과 [복잡도 판단](../principles/simplicity.md)에 반영했다. |
| [기술 선택](../../skills/solution-architect/SKILL.md)과 [작업 조율](../../skills/project-manager/SKILL.md) | 팩 기본안 · 2026-12-15 | 설계 대안 비교와 검증 책임. 폴더 구조, 명명 예시, 장비 예약의 응답 코드, 리뷰 등급은 팩의 제안이다. |
| [ESLint 예시](../../templates/eslint/eslint.config.mjs) | 로컬 ESLint 8.56.0 · 2026-12-15 | 평면 설정을 명시해 일반 JS 모듈을 검사했다. 엄격한 동등 비교는 통과했고 느슨한 비교는 `eqeqeq` 위반으로 감지했다. JSX·TS 규칙은 미검증이다. |
| [TypeScript 예시](../../templates/typescript/tsconfig.base.json) | 로컬 TypeScript 6.0.2 · 2026-12-15 | `tsc --help --all`의 옵션과 예시 상속을 확인했다. `number`에 숫자를 대입하면 통과하고 `null` 대입은 오류가 발생했다. 앱 빌드 설정은 별도다. |
| [Ruff 예시](../../templates/python/ruff.toml) | 로컬 Ruff 0.12.10 · 2026-12-15 | 배포본의 설정 예시와 로컬 실행을 확인했다. 정상 코드와 미사용 import 오류 `F401`을 구분했다. |
| [Prettier 예시](../../templates/prettier/.prettierrc.json) | 로컬 Prettier 3.6.2 · 2026-12-15 | 합성 JS 함수에 두 칸 들여쓰기, 작은따옴표와 세미콜론을 적용하고 재실행 결과가 같은지 확인했다. 다른 파서와 프로젝트 설정의 조합은 미검증이다. |

## 대상 프로젝트에서 확인할 자료

1. 기존 결정 기록, 요청의 인수 조건, 관련 파일과 테스트에서 유지할 계약을 찾는다.
2. 기술 버전은 선언 범위와 잠금 파일의 해석 결과, 실제 실행 환경을 구분한다. 실행할 수 없는 경우 확인한 정보만 인용한다. 위 로컬 도구 버전을 다른 프로젝트의 적용 버전으로 가정하지 않는다.
3. 환경별 승인 기록과 운영 목표, 측정 기간과 조건을 대조한다. 내부 주소·비밀값·원본 로그 대신 공개 가능한 문서 식별자나 관련 파일명과 요약만 남긴다.
4. 근거가 충돌하면 [판단 우선순위](../principles/decision-priority.md)를 적용한다. 예를 들어 런타임 동작을 두고 의견이 갈리면 대상 버전의 승인된 자료 또는 격리된 재현 결과가 필요하다.

## 미확인 외부 참고 후보

아래는 주제별로 검토할 **자료명**이다. 이 팩을 만들 때 외부 원문을 조회하지 않았다. 모두 적용 버전 미지정, 미검증 상태이며 자동으로 내려받거나 공식 근거로 인용하지 않는다.

| 분야 | 검토 후보 | 채택 전에 확인할 사항 |
|---|---|---|
| 화면과 상태 | React, TypeScript Handbook, TanStack Query, Zustand, Panda CSS 공식 문서 | 실제 패키지 버전의 지원 범위와 적용할 API |
| UI 구조·접근성·성능 | Bulletproof React, Feature-Sliced Design, WCAG, Web Vitals | 구조가 필요한 규모, 적용할 기준과 측정법 |
| 서버와 API | FastAPI, Node.js, OpenAPI Specification, RFC 9110, RFC 9457, Google API Design Guide | 대상 버전, 적용 조항, 기존 응답 계약과 예외 |
| 설계 패턴 | The Twelve-Factor App, Domain-Driven Design, Clean Architecture | 분리 근거와 프로젝트의 복잡도 제한 |
| 저장소 | PostgreSQL, Supabase 공식 문서, SQL Style Guide | 배포 버전과 지원 기능, 제약·권한·실행 계획의 실제 근거 |
| 배포·관측 | 적용 공급자의 Well-Architected 또는 Architecture Framework, Google SRE, Terraform Style Guide, FinOps Framework | 승인된 환경, 복구 목표와 비용 기준 |
| 보안 | OWASP ASVS, Top 10, Cheat Sheet Series, NIST CSF·SSDF, CIS Controls·Benchmarks, SLSA | 적용 판본, 검토 대상과 증거, 조직의 필수 통제 |
| 코드·테스트 | Google Engineering Practices, 언어별 Style Guide, PEP 8, ESLint, Prettier, Ruff, Testing Library, Sonar Cognitive Complexity | 실제 도구 및 규칙 버전, 팀이 채택한 범위 |

## 갱신 방법

프로젝트가 기준을 채택하거나 버전·정책이 바뀌면 영향받는 항목만 다시 확인한다. 승인된 경로와 자료가 확인될 때만 **자료명 · 판본 또는 버전 · 항목 위치 · 적용 대상 · 확인일 · 확인한 내용 · 미검증 범위**를 위 표에 추가한다. 해당 주제 문서의 규칙과 확인 사례를 함께 갱신한다. 미확인 자료는 후보로 유지하고, 이전 근거가 새 버전에도 유효하다고 추정하지 않는다.
