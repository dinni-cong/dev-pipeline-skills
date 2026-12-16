# 서버 코드와 필드 이름

새 모듈, 함수, 입력 형식 또는 테스트를 추가할 때 적용한다. 프로젝트의 포매터·린트 설정, 같은 기능의 파일과 테스트, 외부 계약 순으로 확인한다. 기존 공개 이름은 호환성을 유지한다.

## 기존 규칙이 없을 때의 팩 기본안

| 대상 | Python 예시 | Node.js 예시 |
|---|---|---|
| 기능 파일 | `reservations.py` | `reservations.js` |
| 동작 함수 | `cancel_reservation` | `cancelReservation` |
| 참·거짓 판정 | `can_cancel` | `canCancel` |
| 입력 모델이 필요할 때 | `ReservationCreate` | `ReservationCreate` |
| 관련 테스트 | `test_reservations.py` | `reservations.test.js` |

- `SHOULD` 동작과 대상을 함께 쓴다. 날짜는 `reservationDate`, 시각은 `createdAt`, 기간은 `timeoutMs`처럼 의미와 단위를 드러낸다. 수량 0과 누락을 구분한다.
- `SHOULD` 입력 허용 필드와 출력 공개 필드를 따로 정한다. API의 `reservationDate`가 Python이나 DB에서 `reservation_date`라면 경계 한 곳에서 변환한다. 내부 컬럼 추가로 응답 필드가 늘지 않도록 한다.
- `AVOID` 이름 정리만을 위한 전체 재포맷, 단순 전달만 하는 계층과 사용처가 없는 범용 타입은 지양한다. 리팩터링은 프로젝트의 별도 조건을 따른다.

**검증** — 기존 검사 명령의 범위를 확인한 뒤 변경 파일만 검사한다. 합성 요청에서 날짜가 올바른 저장 필드에 대응하고 응답에 허용된 이름만 나타나는지 확인한다.

근거는 프로젝트의 개발 지침, [API 계약](api-design.md)과 [출처 기록](../references/source-registry.md)에서 확인한다.
