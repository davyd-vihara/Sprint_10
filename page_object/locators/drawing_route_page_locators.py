from selenium.webdriver.common.by import By


class DrawingRoutePageLocators:
    INPUT_ADDRESS_FROM = (By.XPATH, ".//*[@placeholder='Хамовнический Вал, 18']")
    INPUT_ADDRESS_WHERE = (By.XPATH, ".//*[@placeholder='Льва Толстого, 16']")
    START_POINT = (
        By.XPATH,
        ".//*[@class='ymaps-2-1-79-placemark-overlay ymaps-2-1-79-user-selection-none'][1]",
    )
    END_POINT = (
        By.XPATH,
        ".//*[@class='ymaps-2-1-79-placemark-overlay ymaps-2-1-79-user-selection-none'][2]",
    )
    ROUTE_SELECTION_BLOCK = (By.XPATH, ".//*[@class='type-picker shown']")
    TEXT_RESULT_ROUTE_SELECTION_BLOCK = (
        By.XPATH,
        ".//*[contains(@class,'results') and contains(.,'В пути 0 мин')]",
    )
