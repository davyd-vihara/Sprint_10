import allure
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait

import data
import helpers
from page_object.locators.order_taxi_page_locators import OrderTaxiPageLocators
from page_object.pages.base_page import BasePage

TARIFF_DESCRIPTIONS = [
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
]


class OrderTaxiPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        self.cost_of_order: str | None = None

    @allure.step("Переключение на таб Оптимальный")
    def switch_to_tab_optimal(self) -> bool:
        price_of_trip = self.get_text_to_element(OrderTaxiPageLocators.TEXT_PRICE_OF_TRIP)
        self.find_element_with_wait(OrderTaxiPageLocators.TAB_NO_ACTIVE_OPTIMAL)
        self.click_to_element(OrderTaxiPageLocators.TAB_NO_ACTIVE_OPTIMAL)
        if (
            price_of_trip != self.get_text_to_element(OrderTaxiPageLocators.TEXT_PRICE_OF_TRIP)
            and self.find_element_with_wait(OrderTaxiPageLocators.TEXT_DURATION_OF_TRIP)
            and self.get_text_to_element(OrderTaxiPageLocators.TAB_ACTIVE) == "Оптимальный"
        ):
            return True
        return False

    @allure.step("Переключение на таб Быстрый")
    def switch_to_tab_fast(self) -> bool:
        self.find_element_with_wait(OrderTaxiPageLocators.TAB_FAST)
        self.click_to_element(OrderTaxiPageLocators.TAB_FAST)
        if self.get_text_to_element(OrderTaxiPageLocators.TAB_ACTIVE) == "Быстрый":
            return True
        return False

    @allure.step("Проверка активности кнопки Вызвать такси при табе Быстрый")
    def is_button_call_taxi_visible(self) -> bool:
        return bool(self.find_element_with_wait(OrderTaxiPageLocators.BUTTON_CALL_TAXI))

    @allure.step("Переключение на таб Свой")
    def switch_to_tab_mine(self) -> bool:
        self.find_element_with_wait(OrderTaxiPageLocators.TAB_NO_ACTIVE_MINE)
        self.click_to_element(OrderTaxiPageLocators.TAB_NO_ACTIVE_MINE)
        if self.get_text_to_element(OrderTaxiPageLocators.TAB_ACTIVE) == "Свой":
            return True
        return False

    @allure.step("Открытие раздела Драйв")
    def switch_movement_type_to_drive(self) -> bool:
        self.find_element_with_wait(OrderTaxiPageLocators.TAB_NO_ACTIVE_MINE)
        self.click_to_element(OrderTaxiPageLocators.TAB_NO_ACTIVE_MINE)
        self.find_element_with_wait(OrderTaxiPageLocators.TAB_MOVEMENT_TYPE_DRIVE)
        self.click_to_element(OrderTaxiPageLocators.TAB_MOVEMENT_TYPE_DRIVE)
        if self.find_element_with_wait(OrderTaxiPageLocators.BUTTON_ORDER_DRIVE):
            return True
        return False

    @allure.step("Открыть форму заказа Такси")
    def open_order_taxi_form(self) -> bool:
        self.find_element_with_wait(OrderTaxiPageLocators.BUTTON_CALL_TAXI)
        self.click_to_element(OrderTaxiPageLocators.BUTTON_CALL_TAXI)
        self.cost_of_order = self.get_text_to_element(
            OrderTaxiPageLocators.COST_OF_ORDER_IN_TARIFF
        )
        if self.find_element_with_wait(
            OrderTaxiPageLocators.SET_TARIFF_CARDS
        ) and self.find_element_with_wait(OrderTaxiPageLocators.TAB_TARIFF_CARD_ACTIVE):
            return True
        return False

    @allure.step("Открыть описание тарифа (наведение на иконку i)")
    def open_description_of_rate(
        self, card: tuple, subtitle_card: tuple, pop_up_card: tuple, expect_subtitle: str
    ) -> bool:
        self.open_order_taxi_form()
        self.click_to_element(card)
        self.find_element_with_wait(OrderTaxiPageLocators.ICON_INFO_ACTIVE_TARIFF)
        self.hover_element(OrderTaxiPageLocators.ICON_INFO_ACTIVE_TARIFF)
        if self.find_element_with_wait(pop_up_card) and self.get_text_to_element(
            subtitle_card
        ) == expect_subtitle:
            return True
        return False

    @allure.step("Открыть описание тарифа по индексу (наведение на иконку i)")
    def open_description_of_rate_for_tariff(self, tariff_index: int) -> bool:
        card, subtitle, pop_up, expected_text = TARIFF_DESCRIPTIONS[tariff_index]
        return self.open_description_of_rate(card, subtitle, pop_up, expected_text)

    @allure.step("Отображение полей для заказа Такси")
    def visible_block_with_fields(self) -> bool:
        self.open_order_taxi_form()
        if (
            self.find_element_with_wait(OrderTaxiPageLocators.FIELD_PHONE)
            and self.find_element_with_wait(OrderTaxiPageLocators.FIELD_COMMENT)
            and self.find_element_with_wait(OrderTaxiPageLocators.FIELD_PAYMENT_METHOD)
            and self.find_element_with_wait(
                OrderTaxiPageLocators.FIELD_REQUIREMENTS_FOR_ORDER
            )
        ):
            return True
        return False

    @allure.step("Переключение на поиск Такси")
    def switch_to_car_search(self) -> bool:
        self.open_order_taxi_form()
        self.find_element_with_wait(OrderTaxiPageLocators.BUTTON_CREATE_ORDER)
        self.click_to_element(OrderTaxiPageLocators.BUTTON_CREATE_ORDER)
        if (
            self.get_text_to_element(OrderTaxiPageLocators.TITLE_CAR_SEARCH)
            == "Поиск машины"
            and self.find_element_with_wait(OrderTaxiPageLocators.COUNTDOWN_TIMER)
            and self.find_element_with_wait(OrderTaxiPageLocators.BUTTON_CLOSE_ORDER)
            and self.find_element_with_wait(OrderTaxiPageLocators.BUTTON_DETAILS_ORDER)
        ):
            return True
        return False

    @allure.step("Создание заказа Такси")
    def create_order_taxi(self) -> bool:
        self.switch_to_car_search()
        wait_order = WebDriverWait(self.driver, 60)
        wait_order.until(
            expected_conditions.visibility_of_element_located(
                OrderTaxiPageLocators.NUMBER_CAR
            )
        )
        if (
            self.find_element_with_wait(OrderTaxiPageLocators.TITLE_CAR_SEARCH)
            and self.find_element_with_wait(OrderTaxiPageLocators.NUMBER_CAR)
            and self.find_element_with_wait(OrderTaxiPageLocators.ICON_TARIFF)
            and self.find_element_with_wait(OrderTaxiPageLocators.AVATAR_DRIVER)
            and self.find_element_with_wait(OrderTaxiPageLocators.RATING_DRIVER)
            and self.find_element_with_wait(OrderTaxiPageLocators.NAME_DRIVER)
        ):
            return True
        return False

    @allure.step("Закрытие заказа Такси")
    def close_order_taxi_page(self) -> bool:
        self.create_order_taxi()
        self.find_element_with_wait(OrderTaxiPageLocators.BUTTON_CLOSE_ORDER)
        self.click_to_element(OrderTaxiPageLocators.BUTTON_CLOSE_ORDER)
        if self.not_find_element_on_page(OrderTaxiPageLocators.BUTTON_CLOSE_ORDER):
            return True
        return False

    @allure.step("Открытие деталки заказа Такси")
    def open_details_order_taxi_page(self) -> bool:
        self.create_order_taxi()
        self.find_element_with_wait(OrderTaxiPageLocators.BUTTON_DETAILS_ORDER)
        self.click_to_element(OrderTaxiPageLocators.BUTTON_DETAILS_ORDER)
        self.find_element_with_wait(
            OrderTaxiPageLocators.COST_OF_ORDER_IN_DETAILS_CREATED_ORDER
        )
        cost_of_order_in_details = self.get_text_to_element(
            OrderTaxiPageLocators.COST_OF_ORDER_IN_DETAILS_CREATED_ORDER
        )
        numeric_cost_in_details = helpers.extract_price(cost_of_order_in_details)
        numeric_initial_cost = helpers.extract_price(self.cost_of_order)
        if numeric_cost_in_details == numeric_initial_cost:
            return True
        return False

    @allure.step("Выбрать тариф Рабочий")
    def select_tariff_worker(self) -> None:
        self.find_element_with_wait(OrderTaxiPageLocators.CARD_OF_FARE_WORKER)
        self.click_to_element(OrderTaxiPageLocators.CARD_OF_FARE_WORKER)

    @allure.step("Включить чекбокс Столик для ноутбука")
    def set_laptop_table_checkbox(self) -> None:
        self.find_element_with_wait(OrderTaxiPageLocators.CHECKBOX_LAPTOP_TABLE)
        self.click_to_element(OrderTaxiPageLocators.CHECKBOX_LAPTOP_TABLE)

    @allure.step("Полный флоу: Рабочий, столик, заказ, ожидание машины, детали, отмена")
    def full_flow_worker_with_laptop(self) -> bool:
        self.open_order_taxi_form()
        self.select_tariff_worker()
        self.cost_of_order = self.get_text_to_element(
            OrderTaxiPageLocators.COST_OF_ORDER_IN_TARIFF
        )
        self.set_laptop_table_checkbox()
        self.find_element_with_wait(OrderTaxiPageLocators.BUTTON_CREATE_ORDER)
        self.click_to_element(OrderTaxiPageLocators.BUTTON_CREATE_ORDER)
        if self.get_text_to_element(
            OrderTaxiPageLocators.TITLE_CAR_SEARCH
        ) != "Поиск машины" or not self.find_element_with_wait(
            OrderTaxiPageLocators.COUNTDOWN_TIMER
        ):
            return False
        wait_order = WebDriverWait(self.driver, 60)
        wait_order.until(
            expected_conditions.visibility_of_element_located(
                OrderTaxiPageLocators.NUMBER_CAR
            )
        )
        if not self.find_element_with_wait(
            OrderTaxiPageLocators.NUMBER_CAR
        ) or not self.find_element_with_wait(OrderTaxiPageLocators.NAME_DRIVER):
            return False
        self.find_element_with_wait(OrderTaxiPageLocators.BUTTON_DETAILS_ORDER)
        self.click_to_element(OrderTaxiPageLocators.BUTTON_DETAILS_ORDER)
        self.find_element_with_wait(
            OrderTaxiPageLocators.COST_OF_ORDER_IN_DETAILS_CREATED_ORDER
        )
        cost_in_details = self.get_text_to_element(
            OrderTaxiPageLocators.COST_OF_ORDER_IN_DETAILS_CREATED_ORDER
        )
        if helpers.extract_price(cost_in_details) != helpers.extract_price(
            self.cost_of_order
        ):
            return False
        self.find_element_with_wait(OrderTaxiPageLocators.BUTTON_CLOSE_ORDER)
        self.click_to_element(OrderTaxiPageLocators.BUTTON_CLOSE_ORDER)
        self.find_element_with_wait(OrderTaxiPageLocators.BUTTON_CLOSE_ORDER)
        self.click_to_element(OrderTaxiPageLocators.BUTTON_CLOSE_ORDER)
        wait_close = WebDriverWait(self.driver, 15)
        wait_close.until(
            expected_conditions.visibility_of_element_located(
                OrderTaxiPageLocators.BUTTON_CALL_TAXI
            )
        )
        return True
