import allure
import pytest

import data
from page_object.pages.drawing_route_page import DrawingRoutePage


class TestDrawingRoute:
    """Отрисовка маршрута: две точки начала и конца на карте."""

    @allure.title("При вводе двух разных адресов на карте отображаются две точки маршрута")
    @pytest.mark.parametrize(
        "address_from, address_where",
        (
            (data.ADDRESS_FROM, data.ADDRESS_WHERE),
            (data.ADDRESS_WHERE, data.ADDRESS_FROM),
        ),
    )
    def test_drawing_route_points_on_map(self, driver, address_from, address_where):
        with allure.step("Проверить, что на карте отображаются две точки (начало и конец)"):
            drawing_route = DrawingRoutePage(driver)
            drawing_route.building_route(address_from, address_where)
            assert drawing_route.are_start_and_end_points_visible() is True
