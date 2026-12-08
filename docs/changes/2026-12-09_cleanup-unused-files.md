# 2026-12-09 안 쓰는 파일 정리

## 왜
이력서에 링크하기 전에 저장소를 점검했더니, 어디서도 부르지 않는 코드와 패키지가 남아 있었다.

## 지운 것
| 파일 | 이유 |
|---|---|
| `src/config/constants.py` | 상수를 정의만 하고 아무 데서도 안 씀 |
| `src/report/generate_excel_report.py` | Allure 결과를 엑셀로 바꾸는 스크립트. CI·테스트 어디서도 실행 안 함 |
| `utils/read_product_data.py`, `src/tests/testcases/test_case.xlsx` | 엑셀에서 검색어를 읽는 코드. 쓰는 테스트 없음 |
| `utils/utilities.py` | 스크린샷 함수. 지금은 `conftest.py`가 같은 일을 함 |
| `src/tests/ui/test_add_goods_to_cart.py` | `test_ui_goods_add_flow.py`와 같은 TC(TC-UI-020~024)를 다루는 중복 테스트. 둘 다 로그인 봇 탐지로 skip 상태라 하나만 남김 |
| `requirements.txt`의 pandas, openpyxl, colorama, webdriver-manager, pytest-html | 위 파일들만 쓰던 패키지이거나 아무 데서도 안 씀 |

## 확인
- `pytest --collect-only`: 23개 정상 인식 (24 → 23, 중복 1개 제거)
- README(한/영)의 테스트 수와 폴더 구조 갱신

## 남은 일
- Jira Cloud 계정이 오래 안 써서 정지됨(`SUSPENDED_INACTIVITY`) → Jira 연결 단계가 실패해서 CI가 빨간불. 계정을 다시 살리면 해결.
- 장바구니 수량 테스트가 가끔 실패(11-28, 11-29, 12-05: + 버튼 클릭이 다른 요소에 가려짐).
