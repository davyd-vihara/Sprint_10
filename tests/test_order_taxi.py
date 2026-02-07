import allure
import pytest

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
        "tariff_index",
        [0, 1, 2, 3, 4, 5],
        ids=[
            "Рабочий",
            "Сонный",
            "Отпускной",
            "Разговорчивый",
            "Утешительный",
            "Глянцевый",
        ],
    )
    def test_open_description_of_rate(self, driver, build_route, tariff_index):
        with allure.step("Проверить отображение описания тарифа"):
            order_taxi = OrderTaxiPage(driver)
            assert order_taxi.open_description_of_rate_for_tariff(tariff_index) is True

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

    @allure.title(
        "Полный флоу: Рабочий, столик для ноутбука, заказ, ожидание, детали, отмена"
    )
    @pytest.mark.xfail(reason="Баг: окно заказа не закрывается по кнопке Отмена")
    def test_full_flow_taxi_order(self, driver, build_route):
        with allure.step(
            "Рабочий → Столик для ноутбука → Ввести номер и заказать → окно ожидания → окно заказа → Детали (стоимость) → Отмена"
        ):
            order_taxi = OrderTaxiPage(driver)
            assert order_taxi.full_flow_worker_with_laptop() is True
