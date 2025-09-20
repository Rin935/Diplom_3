from selenium.webdriver.common.by import By
from selenium.webdriver import ActionChains
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException

class BasePage:
    def __init__(self, driver, default_timeout: int = 10):
        self.driver = driver
        self.default_timeout = default_timeout

    def find_element_with_wait(self, locator, timeout=None):
        t = timeout or self.default_timeout
        WebDriverWait(self.driver, t).until(
            EC.visibility_of_element_located(locator)
        )
        return self.driver.find_element(*locator)

    def click_to_element(self, locator, timeout=None):
        t = timeout or self.default_timeout
        element = WebDriverWait(self.driver, t).until(
            EC.element_to_be_clickable(locator)
        )
        actions = ActionChains(self.driver)
        actions.move_to_element(element).click().perform()

    def add_text_to_element(self, locator, text, timeout=None):
        el = self.find_element_with_wait(locator, timeout)
        el.clear()
        el.send_keys(text)

    def get_text_from_element(self, locator, timeout=None):
        return self.find_element_with_wait(locator, timeout).text

    def scroll_to_element(self, locator, timeout=None):
        element = self.find_element_with_wait(locator, timeout)
        self.driver.execute_script("arguments[0].scrollIntoView();", element)

    def format_locator(self, locator, *args, **kwargs):
        """
        locator: tuple (By, locator_str) where locator_str can contain format placeholders.
        Returns formatted locator tuple.
        """
        method, locator_str = locator
        locator_str = locator_str.format(*args, **kwargs)
        return method, locator_str

    # duplicate safe click (kept name from original variants)
    def click_when_clickable(self, locator, timeout=None):
        t = timeout or self.default_timeout
        WebDriverWait(self.driver, t).until(
            EC.element_to_be_clickable(locator)
        )
        self.driver.find_element(*locator).click()

    def is_element_visible(self, locator, timeout=None):
        t = timeout or self.default_timeout
        try:
            WebDriverWait(self.driver, t).until(EC.visibility_of_element_located(locator))
            return True
        except TimeoutException:
            return False

    def click_with_js(self, locator, timeout=None):
        t = timeout or self.default_timeout
        element = WebDriverWait(self.driver, t).until(
            EC.presence_of_element_located(locator)
        )
        self.driver.execute_script("arguments[0].click();", element)

    def wait_for_element_visible(self, locator, timeout=5):
        WebDriverWait(self.driver, timeout).until(
            EC.visibility_of_element_located(locator)
        )

    def drag_and_drop(self, source_locator, target_locator=None, offset: tuple = None, timeout: int = None):
        """
        Перетащить элемент source на элемент target или на смещение offset (x, y).
        Указать либо target_locator, либо offset.
        """
        t = timeout or self.default_timeout
        source = WebDriverWait(self.driver, t).until(
            EC.visibility_of_element_located(source_locator)
        )
        WebDriverWait(self.driver, t).until(
            EC.element_to_be_clickable(source_locator)
        )

        actions = ActionChains(self.driver)

        if target_locator:
            target = WebDriverWait(self.driver, t).until(
                EC.visibility_of_element_located(target_locator)
            )
            WebDriverWait(self.driver, t).until(
                EC.element_to_be_clickable(target_locator)
            )
            try:
                actions.move_to_element(source).click_and_hold(source).pause(0.1)\
                       .move_to_element(target).pause(0.1).release().perform()
            except Exception:
                actions.reset_actions()
                actions.drag_and_drop(source, target).perform()
        elif offset:
            x_offset, y_offset = offset
            try:
                actions.move_to_element(source).click_and_hold(source).pause(0.1)\
                       .move_by_offset(x_offset, y_offset).pause(0.1).release().perform()
            except Exception:
                actions.reset_actions()
                actions.drag_and_drop_by_offset(source, x_offset, y_offset).perform()
        else:
            raise ValueError("Нужно указать target_locator или offset для перетаскивания.")

    def is_element_displayed(self, locator, timeout=None):
        try:
            element = self.find_element_with_wait(locator, timeout)
            return element.is_displayed()
        except TimeoutException:
            return False

    def navigate_to(self, url):
        self.driver.get(url)

    def wait_until_condition(self, condition, timeout=30):
        WebDriverWait(self.driver, timeout).until(condition)

    def find_and_wait_until_text_changes(self, locator, initial_text, timeout=30):
        self.wait_until_condition(
            lambda drv: self.get_text_from_element(locator, timeout) != initial_text,
            timeout
        )
        return self.find_element_with_wait(locator, timeout)

    def find_and_format_locator(self, locator, dynamic_value, timeout=None):
        formatted_locator = self.format_locator(locator, dynamic_value)
        return self.find_element_with_wait(formatted_locator, timeout)

    def get_element_attribute(self, locator, attribute_name, timeout=None):
        element = self.find_element_with_wait(locator, timeout)
        return element.get_attribute(attribute_name)