from selenium.webdriver.common.by import By


class OrderTaxiPageLocators:
    TAB_ACTIVE = (By.XPATH, ".//*[@class='mode active']")
    TAB_NO_ACTIVE_FAST = (By.XPATH, ".//*[@class='mode'][text()='Быстрый']")
    TAB_FAST = (By.XPATH, ".//*[contains(@class,'mode')][text()='Быстрый']")
    TAB_NO_ACTIVE_OPTIMAL = (By.XPATH, ".//*[@class='mode'][text()='Оптимальный']")
    TAB_NO_ACTIVE_MINE = (By.XPATH, ".//*[@class='mode'][text()='Свой']")
    BUTTON_CALL_TAXI = (By.XPATH, ".//*[text()='Вызвать такси']")
    TEXT_PRICE_OF_TRIP = (By.XPATH, ".//*[@class='results-text']//*[@class='text']")
    TEXT_DURATION_OF_TRIP = (
        By.XPATH,
        ".//*[@class='results-text']//*[@class='duration']",
    )
    TAB_MOVEMENT_TYPE_DRIVE = (By.XPATH, ".//*[@src='/static/media/drive.fa5137d7.svg']")
    BUTTON_ORDER_DRIVE = (By.XPATH, ".//*[text()='Забронировать']")
    SET_TARIFF_CARDS = (By.XPATH, ".//*[@class='tariff-cards']")
    TAB_TARIFF_CARD_ACTIVE = (By.XPATH, ".//*[@class='tcard active']")
    POP_UP_DESCRIPTION_OF_FARE_WORKER = (By.XPATH, ".//*[@id='tariff-card-0']")
    POP_UP_DESCRIPTION_OF_FARE_SLEEPY = (By.XPATH, ".//*[@id='tariff-card-1']")
    POP_UP_DESCRIPTION_OF_FARE_VACATION = (By.XPATH, ".//*[@id='tariff-card-2']")
    POP_UP_DESCRIPTION_OF_FARE_TALKATIVE = (By.XPATH, ".//*[@id='tariff-card-3']")
    POP_UP_DESCRIPTION_OF_FARE_COMFORT = (By.XPATH, ".//*[@id='tariff-card-4']")
    POP_UP_DESCRIPTION_OF_FARE_GLOSSY = (By.XPATH, ".//*[@id='tariff-card-5']")
    SUBTITLE_POP_UP_DESCRIPTION_OF_FARE_WORKER = (
        By.XPATH,
        ".//*[@id='tariff-card-0']//*[@class='i-dPrefix']",
    )
    SUBTITLE_POP_UP_DESCRIPTION_OF_FARE_SLEEPY = (
        By.XPATH,
        ".//*[@id='tariff-card-1']//*[@class='i-dPrefix']",
    )
    SUBTITLE_POP_UP_DESCRIPTION_OF_FARE_VACATION = (
        By.XPATH,
        ".//*[@id='tariff-card-2']//*[@class='i-dPrefix']",
    )
    SUBTITLE_POP_UP_DESCRIPTION_OF_FARE_TALKATIVE = (
        By.XPATH,
        ".//*[@id='tariff-card-3']//*[@class='i-dPrefix']",
    )
    SUBTITLE_POP_UP_DESCRIPTION_OF_FARE_COMFORT = (
        By.XPATH,
        ".//*[@id='tariff-card-4']//*[@class='i-dPrefix']",
    )
    SUBTITLE_POP_UP_DESCRIPTION_OF_FARE_GLOSSY = (
        By.XPATH,
        ".//*[@id='tariff-card-5']//*[@class='i-dPrefix']",
    )
    CARD_OF_FARE_WORKER = (By.XPATH, ".//*[@data-for='tariff-card-0']/..")
    CARD_OF_FARE_SLEEPY = (By.XPATH, ".//*[@data-for='tariff-card-1']/..")
    CARD_OF_FARE_VACATION = (By.XPATH, ".//*[@data-for='tariff-card-2']/..")
    CARD_OF_FARE_TALKATIVE = (By.XPATH, ".//*[@data-for='tariff-card-3']/..")
    CARD_OF_FARE_COMFORT = (By.XPATH, ".//*[@data-for='tariff-card-4']/..")
    CARD_OF_FARE_GLOSSY = (By.XPATH, ".//*[@data-for='tariff-card-5']/..")
    ICON_INFO_ACTIVE_TARIFF = (
        By.XPATH,
        ".//*[@class='tcard active']//*[@customclass='tcard-i']",
    )
    FIELD_PHONE = (By.XPATH, ".//*[@class='np-text']")
    FIELD_COMMENT = (By.XPATH, ".//*[@name='comment']")
    FIELD_PAYMENT_METHOD = (By.XPATH, ".//*[@class='pp-text']")
    FIELD_REQUIREMENTS_FOR_ORDER = (By.XPATH, ".//*[@class='reqs-head']")
    CHECKBOX_LAPTOP_TABLE = (
        By.XPATH,
        ".//*[contains(.,'Столик для ноутбука')]",
    )
    BUTTON_CREATE_ORDER = (By.XPATH, ".//*[@class='smart-button-main']")
    TITLE_CAR_SEARCH = (By.XPATH, ".//*[@class='order-header-title']")
    COUNTDOWN_TIMER = (By.XPATH, ".//*[@class='order-header-time']")
    NUMBER_CAR = (By.XPATH, ".//*[@class='number']")
    BUTTON_CLOSE_ORDER = (By.XPATH, ".//*[@style='transform: rotate(45deg);']")
    BUTTON_DETAILS_ORDER = (By.XPATH, ".//*[@alt='burger']")
    ICON_TARIFF = (By.XPATH, ".//*[@alt='Car']")
    RATING_DRIVER = (By.XPATH, ".//*[@class='order-btn-rating']")
    AVATAR_DRIVER = (By.XPATH, ".//*[@src='/static/media/bender.e90e5089.svg']")
    NAME_DRIVER = (By.XPATH, "//div[@class='order-btn-group'][1]/div[2]")
    COST_OF_ORDER_IN_DETAILS_CREATED_ORDER = (
        By.XPATH,
        "//div[@class='order-details-row'][.//img[@alt='Info']]//div[@class='o-d-sh']",
    )
    COST_OF_ORDER_IN_TARIFF = (
        By.XPATH,
        ".//*[@class='tcard active']//*[@class='tcard-price']",
    )
