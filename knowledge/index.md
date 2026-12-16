# 개발 기준 찾기

변경할 동작에서 시작한다. 예를 들어 검색어를 지웠는데 이전 결과가 보이면 **상태 관리**에서 조회 조건과 응답 순서를 살펴본다. 조회 자체가 느리다는 측정값이 있을 때 **쿼리 최적화**로 넘어간다.

| 판단할 내용 | 필요한 문서 |
|---|---|
| 범위와 근거 | [개발 원칙](principles/engineering-principles.md) · [복잡도 판단](principles/simplicity.md) · [우선순위와 적용 수준](principles/decision-priority.md) |
| 화면 구성 | [프론트엔드 구조](frontend/architecture.md) · [컴포넌트](frontend/component-design.md) · [상태 관리](frontend/state-management.md) |
| 화면 구현과 검증 | [프론트엔드 컨벤션](frontend/convention.md) · [접근성](frontend/accessibility.md) · [성능](frontend/performance.md) |
| 서버 구성 | [백엔드 구조](backend/architecture.md) · [백엔드 컨벤션](backend/convention.md) |
| 호출 계약 | [API](backend/api-design.md) · [오류 처리](backend/error-handling.md) · [인증과 권한](backend/authentication.md) |
| 데이터 | [스키마](database/schema-design.md) · [쿼리 최적화](database/query-optimization.md) · [마이그레이션](database/migration.md) |
| 운영 | [인프라 선택](infrastructure/architecture.md) · [환경 분리](infrastructure/environments.md) · [배포와 복구](infrastructure/deployment.md) · [관측](infrastructure/observability.md) |
| 보안 | [애플리케이션](security/application-security.md) · [인프라](security/infrastructure-security.md) · [데이터 보호](security/data-protection.md) |
| 품질 | [공통 규칙과 설정 예시](quality/convention.md) · [리뷰 판정](quality/code-review.md) · [테스트 설계와 증거](quality/testing.md) |
| 자료 확인 | [출처·검증 범위·갱신 절차](references/source-registry.md) |

## 스킬에 연결하는 방식

스킬은 이 색인을 거치지 않고 각 주제 문서를 직접 가리킨다. 문서를 추가할 때는 해당 스킬에 읽을 조건을 함께 적고, 이 색인의 관련 행과 출처 기록을 갱신한다. 프로젝트 밖에서 팩 전체를 사용할 때는 `skills/`, `knowledge/`, `templates/`의 상대 위치를 유지한다.

연결과 템플릿 검사는 저장소 루트에서 `python3 -B tests/test_knowledge.py`로 실행한다. 실제 판단은 [평가 사례](../skills/skill-evaluator/references/scenarios.md)의 새 작업 맥락에서 별도로 비교한다.
