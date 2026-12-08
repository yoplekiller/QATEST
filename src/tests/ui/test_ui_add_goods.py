"""
상품 추가 테스트 (POM 패턴 적용)
"""
import allure
import pytest



@pytest.mark.ui
@allure.feature("상품 관리")
@allure.story("상품 추가")
@allure.severity(allure.severity_level.CRITICAL)
class TestAddGoods:
    @allure.title("상품 검색 후 장바구니 추가 테스트")
    @allure.description("""
    **목적:** 상품 검색 → 수량 조절 → 장바구니 담기 플로우가 정상 동작하는지 확인

    **테스트 단계:**
    1. 마켓컬리 메인 페이지 접속
    2. '과자' 검색
    3. 세 번째 상품의 장바구니 추가 버튼 클릭 (최대 구매 수량에 걸리면 4·5번째 상품으로)
    4. 수량 올리기 (2회)
    5. 수량 내리기 (2회)
    6. 장바구니 담기 버튼 클릭
    7. 검색 결과 확인

    **예상 결과:** 상품이 장바구니에 정상적으로 담김
    """)
    # TC: TC-UI-020, TC-UI-021, TC-UI-022, TC-UI-024 (SC-UI-012)
    def test_add_goods_to_cart(self, kurly_main_page, kurly_search_page):
        """
        상품 검색 후 장바구니에 추가하는 전체 플로우 테스트
        """
        try:
            # Given: 메인 페이지에서 상품 검색
            with allure.step("마켓컬리 메인 페이지로 이동"):
                kurly_main_page.open_main_page()

            with allure.step("'과자' 검색"):
                kurly_main_page.search_goods("과자")
                kurly_main_page.wait_until_url_contains("search", timeout=10)

            # When: 상품 추가 플로우 실행
            with allure.step("상품 선택 → 수량 조절(2회 증가, 1회 감소) → 담기 (3번째 상품부터)"):
                # 최대 구매 수량에 걸리는 상품이면 다음 상품으로 넘어간다(2026-12-09).
                def adjust_and_add():
                    kurly_search_page.quantity_up_in_alt(2)
                    kurly_search_page.quantity_down_in_alt(1)
                    return kurly_search_page.add_to_cart_in_alt()

                used_n, toast_seen = kurly_search_page.open_alt_and_run([3, 4, 5], adjust_and_add)
                allure.attach(f"{used_n}번째 상품으로 확인", name="사용한_상품",
                              attachment_type=allure.attachment_type.TEXT)

            # Then: 검색 결과 및 추가 성공 확인
            with allure.step("결과 확인"):
                kurly_search_page.take_screenshot("상품_추가_완료")

                # 예전 검증은 "페이지 소스에 '과자'가 있다"뿐이라 담기가 실패해도 통과했다.
                # 담기 성공 시에만 뜨는 토스트로 결과를 검증한다.
                assert toast_seen, "❌ '장바구니에 상품을 담았습니다' 토스트가 보이지 않음(담기 실패)"

                allure.attach(
                    "상품 추가 플로우가 성공적으로 완료되었습니다",
                    name="테스트_결과",
                    attachment_type=allure.attachment_type.TEXT
                )
        except Exception as e:
            kurly_search_page.take_screenshot("상품_추가_실패")
            raise
