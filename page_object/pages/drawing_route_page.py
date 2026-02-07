import allure

import data
from page_object.locators.drawing_route_page_locators import DrawingRoutePageLocators
from page_object.pages.base_page import BasePage


class DrawingRoutePage(BasePage):
    @allure.step("Построение маршрута")
    def building_route(
        self,
        address_from: str = data.ADDRESS_FROM,
        address_where: str = data.ADDRESS_WHERE,
        expected_result: tuple = None,
    ) -> bool:
        if expected_result is None:
            expected_result = DrawingRoutePageLocators.ROUTE_SELECTION_BLOCK
        self.go_to_url(data.BASE_URL)
        self.find_element_with_wait(DrawingRoutePageLocators.INPUT_ADDRESS_FROM)
        self.add_text_to_element(DrawingRoutePageLocators.INPUT_ADDRESS_FROM, address_from)
        self.add_text_to_element(
            DrawingRoutePageLocators.INPUT_ADDRESS_WHERE, address_where
        )
        self.find_element_with_wait(expected_result)
        return True

    @allure.step("Построение маршрута с отображением блока выбора (разные адреса)")
    def building_route_shows_selection_block(
        self,
        address_from: str = data.ADDRESS_FROM,
        address_where: str = data.ADDRESS_WHERE,
    ) -> bool:
        return self.building_route(
            address_from, address_where, DrawingRoutePageLocators.ROUTE_SELECTION_BLOCK
        )

    @allure.step("Построение маршрута с блоком «В пути 0 мин.» (одинаковые адреса)")
    def building_route_same_address_shows_block(
        self,
        address_from: str = data.ADDRESS_FROM,
        address_where: str = data.ADDRESS_WHERE,
    ) -> bool:
        return self.building_route(
            address_from,
            address_where,
            DrawingRoutePageLocators.TEXT_RESULT_ROUTE_SELECTION_BLOCK,
        )

    @allure.step("Проверка отображения двух точек маршрута на карте")
    def are_start_and_end_points_visible(self) -> bool:
        self.find_element_with_wait(DrawingRoutePageLocators.START_POINT)
        self.find_element_with_wait(DrawingRoutePageLocators.END_POINT)
        return True
