import allure
import pytest

from page_object.pages.order_taxi_page import OrderTaxiPage


class TestTaxiOrderPreparation:
    """Подготовка к заказу такси: табы, виды маршрута, кнопки."""

    @allure.title("При переключении Оптимальный/Быстрый меняются активный таб и время/стоимость")
    def test_switch_to_tab_optimal(self, driver, build_route):
        with allure.step("Проверить переключение на таб Оптимальный"):
            order_taxi = OrderTaxiPage(driver)
            assert order_taxi.switch_to_tab_optimal() is True

    @allure.title("При переключении на Свой активны типы передвижения")
    def test_switch_to_tab_mine(self, driver, build_route):
        with allure.step("Проверить переключение на таб Свой"):
            order_taxi = OrderTaxiPage(driver)
            assert order_taxi.switch_to_tab_mine() is True

    @allure.title("При выборе Быстрый активна кнопка Вызвать такси")
    def test_button_call_taxi_visible_on_fast(self, driver, build_route):
        with allure.step("Проверить, что кнопка Вызвать такси активна"):
            order_taxi = OrderTaxiPage(driver)
            order_taxi.switch_to_tab_fast()
            assert order_taxi.is_button_call_taxi_visible() is True

    @allure.title("При выборе Свой и Драйв активна кнопка Забронировать")
    def test_switch_movement_type_to_drive(self, driver, build_route):
        with allure.step("Проверить открытие раздела Драйв и кнопку Забронировать"):
            order_taxi = OrderTaxiPage(driver)
            assert order_taxi.switch_movement_type_to_drive() is True
