import allure
from selenium.webdriver import ActionChains
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException

class BasePage:
    def __init__(self, driver, default_timeout: int = 10, base_url: str = None):
        self.driver = driver
        self.default_timeout = default_timeout
        self.base_url = base_url

    # low-level waits
    def wait_visible(self, locator, timeout=None):
        t = timeout or self.default_timeout
        with allure.step(f"Ожидать видимость элемента {locator} (timeout={t})"):
            return WebDriverWait(self.driver, t).until(EC.visibility_of_element_located(locator))

    def wait_clickable(self, locator, timeout=None):
        t = timeout or self.default_timeout
        with allure.step(f"Ожидать элемент кликабельным {locator} (timeout={t})"):
            return WebDriverWait(self.driver, t).until(EC.element_to_be_clickable(locator))

    def wait_presence(self, locator, timeout=None):
        t = timeout or self.default_timeout
        with allure.step(f"Ожидать присутствие элемента в DOM {locator} (timeout={t})"):
            return WebDriverWait(self.driver, t).until(EC.presence_of_element_located(locator))

    def wait_until(self, condition, timeout=None):
        t = timeout or self.default_timeout
        with allure.step(f"Ожидать условие (timeout={t})"):
            return WebDriverWait(self.driver, t).until(condition)

    # element getters/actions
    def find(self, locator, timeout=None):
        with allure.step(f"Найти элемент {locator}"):
            return self.wait_visible(locator, timeout)

    def find_or_none(self, locator, timeout=None):
        with allure.step(f"Попытка найти элемент {locator} (None при таймауте)"):
            try:
                return self.find(locator, timeout)
            except TimeoutException:
                return None

    def click(self, locator, timeout=None):
        with allure.step(f"Клик по элементу {locator}"):
            el = self.wait_clickable(locator, timeout)
            el.click()

    def click_via_actions(self, locator, timeout=None):
        with allure.step(f"Клик через ActionChains по элементу {locator}"):
            el = self.wait_clickable(locator, timeout)
            actions = ActionChains(self.driver)
            actions.move_to_element(el).click().perform()

    def click_js(self, locator, timeout=None):
        with allure.step(f"Клик через JS по элементу {locator}"):
            el = self.wait_presence(locator, timeout)
            self.driver.execute_script("arguments[0].click();", el)

    def send_keys(self, locator, text, timeout=None, clear=True):
        with allure.step(f"Ввести текст в элемент {locator}: '{text}'"):
            el = self.find(locator, timeout)
            if clear:
                el.clear()
            el.send_keys(text)

    def get_text(self, locator, timeout=None):
        with allure.step(f"Получить текст элемента {locator}"):
            return self.find(locator, timeout).text

    def get_attribute(self, locator, attribute, timeout=None):
        with allure.step(f"Получить атрибут '{attribute}' у элемента {locator}"):
            el = self.find(locator, timeout)
            return el.get_attribute(attribute)

    def scroll_into_view(self, locator, timeout=None):
        with allure.step(f"Скролл к элементу {locator}"):
            el = self.find(locator, timeout)
            self.driver.execute_script("arguments[0].scrollIntoView(true);", el)

    def is_visible(self, locator, timeout=3):
        with allure.step(f"Проверить видимость элемента {locator} (timeout={timeout})"):
            try:
                self.wait_visible(locator, timeout)
                return True
            except TimeoutException:
                return False

    # drag & drop
    def drag_and_drop(self, source_locator, target_locator=None, offset: tuple = None, timeout: int = None):
        t = timeout or self.default_timeout
        with allure.step(f"Перетаскивание {source_locator} -> {target_locator or offset} (timeout={t})"):
            source = self.wait_visible(source_locator, t)
            actions = ActionChains(self.driver)
            if target_locator:
                target = self.wait_visible(target_locator, t)
                try:
                    actions.move_to_element(source).click_and_hold(source).move_to_element(target).release().perform()
                except Exception:
                    actions.reset_actions()
                    actions.drag_and_drop(source, target).perform()
            elif offset:
                x_offset, y_offset = offset
                try:
                    actions.move_to_element(source).click_and_hold(source).move_by_offset(x_offset, y_offset).release().perform()
                except Exception:
                    actions.reset_actions()
                    actions.drag_and_drop_by_offset(source, x_offset, y_offset).perform()
            else:
                raise ValueError("Укажите target_locator или offset для перетаскивания.")

    # navigation
    def open_url(self, url_or_path):
        if self.base_url and not url_or_path.startswith("http"):
            url = f"{self.base_url.rstrip('/')}/{url_or_path.lstrip('/')}"
        else:
            url = url_or_path
        with allure.step(f"Открыть URL: {url}"):
            self.driver.get(url)

    # --- Backwards-compatible adapters (старые имена) ---
    def click_to_element(self, locator, timeout=None):
        with allure.step(f"Клик по элементу: {locator}"):
            return self.click(locator, timeout)

    def get_text_from_element(self, locator, timeout=None):
        with allure.step(f"Получить текст из элемента: {locator}"):
            return self.get_text(locator, timeout)

    def find_element_with_wait(self, locator, timeout=None):
        with allure.step(f"Найти элемент с ожиданием: {locator}"):
            return self.find(locator, timeout)

    def click_when_clickable(self, locator, timeout=None):
        with allure.step(f"Кликнуть, когда элемент кликабелен: {locator}"):
            return self.click(locator, timeout)

    def navigate_to(self, url_or_path):
        with allure.step(f"Навигация к: {url_or_path}"):
            return self.open_url(url_or_path)

    def wait_for_element_visible(self, locator, timeout=None):
        with allure.step(f"Ожидание видимости элемента: {locator}"):
            return self.wait_visible(locator, timeout)

    def find_and_wait_until_text_changes(self, locator, initial_text="", timeout=None):
        t = timeout or self.default_timeout
        with allure.step(f"Ждать изменения текста элемента {locator} (timeout={t})"):
            def _cond(driver):
                try:
                    el = self.find(locator, timeout=1)
                    return el if el.text.strip() != initial_text else False
                except TimeoutException:
                    return False
            return self.wait_until(_cond, timeout=t)