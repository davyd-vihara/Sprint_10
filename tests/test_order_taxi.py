import allure
import pytest

import data
from page_object.locators.order_taxi_page_locators import OrderTaxiPageLocators
from page_object.pages.order_taxi_page import OrderTaxiPage


class TestOrderTaxi:
    """Заказ тарифа Такси: форма, тарифы, полный флоу."""

    @allure.title("Открывается форма заказа со всеми 6 тарифами, один активный")
    def test_open_order_taxi_form(self, driver, build_route):
        with allure.step("Проверить отображение формы заказа Такси"):
            order_taxi = OrderTaxiPage(driver)
            assert order_taxi.open_order_taxi_form() is True

    @allure.title("При наведении на иконку i отображается описание тарифа по ТЗ")
    @pytest.mark.xfail(reason="Баг: описание тарифа или всплывающее окно")
    @pytest.mark.parametrize(
        "card, subtitle_card, pop_up_card, expect_subtitle",
        (
            (
                OrderTaxiPageLocators.CARD_OF_FARE_WORKER,
                OrderTaxiPageLocators.SUBTITLE_POP_UP_DESCRIPTION_OF_FARE_WORKER,
                OrderTaxiPageLocators.POP_UP_DESCRIPTION_OF_FARE_WORKER,
                data.TARIFF_TAXI_WORKER,
            ),
            (
                OrderTaxiPageLocators.CARD_OF_FARE_SLEEPY,
                OrderTaxiPageLocators.SUBTITLE_POP_UP_DESCRIPTION_OF_FARE_SLEEPY,
                OrderTaxiPageLocators.POP_UP_DESCRIPTION_OF_FARE_SLEEPY,
                data.TARIFF_TAXI_SLEEPY,
            ),
            (
                OrderTaxiPageLocators.CARD_OF_FARE_VACATION,
                OrderTaxiPageLocators.SUBTITLE_POP_UP_DESCRIPTION_OF_FARE_VACATION,
                OrderTaxiPageLocators.POP_UP_DESCRIPTION_OF_FARE_VACATION,
                data.TARIFF_TAXI_VACATION,
            ),
            (
                OrderTaxiPageLocators.CARD_OF_FARE_TALKATIVE,
                OrderTaxiPageLocators.SUBTITLE_POP_UP_DESCRIPTION_OF_FARE_TALKATIVE,
                OrderTaxiPageLocators.POP_UP_DESCRIPTION_OF_FARE_TALKATIVE,
                data.TARIFF_TAXI_TALKATIVE,
            ),
            (
                OrderTaxiPageLocators.CARD_OF_FARE_COMFORT,
                OrderTaxiPageLocators.SUBTITLE_POP_UP_DESCRIPTION_OF_FARE_COMFORT,
                OrderTaxiPageLocators.POP_UP_DESCRIPTION_OF_FARE_COMFORT,
                data.TARIFF_TAXI_COMFORT,
            ),
            (
                OrderTaxiPageLocators.CARD_OF_FARE_GLOSSY,
                OrderTaxiPageLocators.SUBTITLE_POP_UP_DESCRIPTION_OF_FARE_GLOSSY,
                OrderTaxiPageLocators.POP_UP_DESCRIPTION_OF_FARE_GLOSSY,
                data.TARIFF_TAXI_GLOSSY,
            ),
        ),
    )
    def test_open_description_of_rate(
        self, driver, build_route, card, subtitle_card, pop_up_card, expect_subtitle
    ):
        with allure.step("Проверить отображение описания тарифа"):
            order_taxi = OrderTaxiPage(driver)
            assert (
                order_taxi.open_description_of_rate(
                    card, subtitle_card, pop_up_card, expect_subtitle
                )
                is True
            )

    @allure.title("Под тарифами отображаются поля: Телефон, Способ оплаты, Комментарий, Требования")
    def test_visible_block_with_fields(self, driver, build_route):
        with allure.step("Проверить отображение полей для заказа"):
            order_taxi = OrderTaxiPage(driver)
            assert order_taxi.visible_block_with_fields() is True

    @allure.title("Появляется окно ожидания машины (по ТЗ)")
    def test_switch_to_car_search(self, driver, build_route):
        with allure.step("Проверить переход на поиск Такси"):
            order_taxi = OrderTaxiPage(driver)
            assert order_taxi.switch_to_car_search() is True

    @allure.title("После таймера отображается окно совершенного заказа")
    def test_create_order_taxi(self, driver, build_route):
        with allure.step("Проверить создание заказа Такси"):
            order_taxi = OrderTaxiPage(driver)
            assert order_taxi.create_order_taxi() is True

    @allure.title("В деталях заказа указана стоимость, совпадающая с тарифом")
    def test_open_details_order_taxi_page(self, driver, build_route):
        with allure.step("Проверить детали заказа и стоимость"):
            order_taxi = OrderTaxiPage(driver)
            assert order_taxi.open_details_order_taxi_page() is True

    @allure.title("По кнопке Отмена окно заказа закрывается")
    @pytest.mark.xfail(reason="Баг: закрытие заказа")
    def test_close_order_taxi_page(self, driver, build_route):
        with allure.step("Проверить закрытие заказа Такси"):
            order_taxi = OrderTaxiPage(driver)
            assert order_taxi.close_order_taxi_page() is True
