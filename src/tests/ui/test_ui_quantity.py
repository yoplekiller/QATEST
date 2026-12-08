import allure
import pytest



@pytest.mark.ui
@allure.feature("상품 관리")
@allure.story("수량 조절")
@allure.severity(allure.severity_level.NORMAL)
class TestQuantity:

    @allure.title("수량 증가/감소 버튼 동작 확인")
    @allure.description("""
    **목적:** 상품 상세 팝업에서 수량 조절 버튼이 정상 작동하는지 확인

    **테스트 단계:**
    1. 마켓컬리 메인 페이지 접속
    2. '과자' 검색
    3. 세 번째 상품의 담기 버튼 클릭 (최대 구매 수량에 걸리면 4·5번째 상품으로)
    4. 수량 올리기 버튼 2회 클릭
    5. 수량 내리기 버튼 1회 클릭
    6. 최종 수량이 시작값 +1인지 확인

    **예상 결과:** 수량이 올바르게 조절됨 (시작값 +1)
    """)
    # TC: TC-UI-021, TC-UI-022 (SC-UI-012)
    def test_quantity_buttons(self, kurly_main_page, kurly_search_page):
        """
        수량 증가/감소 버튼이 정상 작동하는지 확인
        """
        try:
            with allure.step("마켓컬리 메인 페이지로 이동"):
                kurly_main_page.open_main_page()

            with allure.step("'과자' 검색"):
                kurly_main_page.search_goods("과자")
                kurly_main_page.wait_until_url_contains("search", timeout=10)

            with allure.step("상품 선택 팝업에서 수량 2회 증가 → 1회 감소 (3번째 상품부터)"):
                # 상품마다 '최대 구매 수량'이 달라서(예: 2개 제한 상품은 2 → 3이 막힘),
                # 막히면 다음 상품으로 넘어간다(2026-12-09, CI 간헐 실패 원인).
                # 옵션형 상품은 0, 단일 상품은 1부터 시작해서(2026-09-20 실측)
                # 고정값 대신 시작값 기준 상대 변화(+2-1=+1)로 검증한다.
                def adjust():
                    start = kurly_search_page.get_quantity_in_alt()
                    kurly_search_page.quantity_up_in_alt(times=2)
                    kurly_search_page.quantity_down_in_alt(times=1)
                    return start

                used_n, initial_quantity = kurly_search_page.open_alt_and_run([3, 4, 5], adjust)
                allure.attach(f"{used_n}번째 상품으로 확인", name="사용한_상품",
                              attachment_type=allure.attachment_type.TEXT)

            with allure.step("최종 수량 확인"):
                expected_quantity = initial_quantity + 1
                assert kurly_search_page.is_diplayed_quantity_in_alt(expected_quantity), \
                    f"❌ 수량이 예상과 다릅니다 (초기: {initial_quantity}, 기대: {expected_quantity})"

                allure.attach(
                    "수량 조절 버튼이 정상적으로 작동했습니다",
                    name="테스트_결과",
                    attachment_type=allure.attachment_type.TEXT
                )
        except Exception as e:
            kurly_search_page.take_screenshot("수량조절_실패")
            raise
