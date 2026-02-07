from selenium.webdriver import ActionChains
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait


class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.timeout = 10
        self.wait = WebDriverWait(self.driver, self.timeout)

    def go_to_url(self, url: str) -> None:
        self.driver.get(url)

    def find_element_with_wait(self, element: tuple):
        self.wait.until(expected_conditions.visibility_of_element_located(element))
        return self.driver.find_element(*element)

    def click_to_element(self, element: tuple) -> None:
        self.wait.until(expected_conditions.element_to_be_clickable(element))
        el = self.driver.find_element(*element)
        ActionChains(self.driver).move_to_element(el).perform()
        ActionChains(self.driver).click(el).perform()

    def add_text_to_element(self, element: tuple, text: str) -> None:
        self.find_element_with_wait(element).send_keys(text)

    def get_text_to_element(self, element: tuple) -> str:
        return self.find_element_with_wait(element).text

    def not_find_element_on_page(self, element: tuple):
        return self.wait.until(
            expected_conditions.invisibility_of_element_located(element)
        )

    def wait_while_disappear_element_on_page(self, element: tuple, timeout: int = 35):
        wait = WebDriverWait(self.driver, timeout)
        return wait.until(expected_conditions.invisibility_of_element_located(element))

    def hover_element(self, element: tuple) -> None:
        """Наведение курсора на элемент (для всплывающих подсказок)."""
        el = self.find_element_with_wait(element)
        ActionChains(self.driver).move_to_element(el).perform()
