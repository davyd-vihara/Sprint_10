import pytest
from selenium import webdriver

from page_object.pages.drawing_route_page import DrawingRoutePage


@pytest.fixture()
def driver():
    options = webdriver.ChromeOptions()
    options.add_argument("--window-size=1920,1080")
    driver = webdriver.Chrome(options=options)
    yield driver
    driver.quit()


@pytest.fixture()
def build_route(driver):
    drawing_route = DrawingRoutePage(driver)
    return drawing_route.building_route()
