import allure
import pytest

import data
from page_object.locators.drawing_route_page_locators import DrawingRoutePageLocators
from page_object.pages.drawing_route_page import DrawingRoutePage


class TestRouteSelectionBlock:
    """Отрисовка блока с выбором маршрута."""

    @allure.title(
        "При вводе двух разных адресов под полями отображается блок с выбором маршрута"
    )
    @pytest.mark.parametrize(
        "address_from, address_where",
        (
            (data.ADDRESS_FROM, data.ADDRESS_WHERE),
            (data.ADDRESS_WHERE, data.ADDRESS_FROM),
        ),
    )
    def test_route_selection_block_different_addresses(
        self, driver, address_from, address_where
    ):
        with allure.step("Проверить отображение блока выбора маршрута"):
            drawing_route = DrawingRoutePage(driver)
            assert (
                drawing_route.building_route(
                    address_from,
                    address_where,
                    DrawingRoutePageLocators.ROUTE_SELECTION_BLOCK,
                )
                is True
            )

    @allure.title(
        "При одинаковых адресах отображается блок с текстом 'Авто Бесплатно В пути 0 мин.'"
    )
    @pytest.mark.parametrize(
        "address_from, address_where",
        (
            (data.ADDRESS_FROM, data.ADDRESS_FROM),
            (data.ADDRESS_WHERE, data.ADDRESS_WHERE),
        ),
    )
    def test_route_selection_block_same_address(
        self, driver, address_from, address_where
    ):
        with allure.step(
            "Проверить отображение блока маршрута с нулевым временем в пути"
        ):
            drawing_route = DrawingRoutePage(driver)
            assert (
                drawing_route.building_route(
                    address_from,
                    address_where,
                    DrawingRoutePageLocators.TEXT_RESULT_ROUTE_SELECTION_BLOCK,
                )
                is True
            )
