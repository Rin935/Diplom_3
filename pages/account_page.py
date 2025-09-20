from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
from locators.account_page_locators import AccountPageLocators

class AccountPage:
    URL = "https://stellarburgers.nomoreparties.site/account"

    def __init__(self, driver, timeout=10):
        self.driver = driver
        self.timeout = timeout

    # --- low-level helpers ---
    def _wait_visible(self, locator, timeout=None):
        t = timeout or self.timeout
        return WebDriverWait(self.driver, t).until(EC.visibility_of_element_located(locator))

    def _wait_clickable(self, locator, timeout=None):
        t = timeout or self.timeout
        return WebDriverWait(self.driver, t).until(EC.element_to_be_clickable(locator))

    def _find(self, locator, timeout=None):
        return self._wait_visible(locator, timeout)

    def _click(self, locator, timeout=None):
        el = self._wait_clickable(locator, timeout)
        el.click()

    def _get_text(self, locator, timeout=None):
        return self._find(locator, timeout).text

    # --- navigation ---
    def open(self):
        self.driver.get(self.URL)
        try:
            self._wait_visible(AccountPageLocators.ACCOUNT_BUTTON)
        except TimeoutException:
            # если страница не сразу показывает элемент — просто продолжить
            pass

    # --- actions ---
    def click_account_button(self):
        self._click(AccountPageLocators.ACCOUNT_BUTTON)

    def login(self, email, password):
        email_el = self._find(AccountPageLocators.EMAIL_INPUT)
        email_el.clear()
        email_el.send_keys(email)

        pwd_el = self._find(AccountPageLocators.PASSWORD_INPUT)
        pwd_el.clear()
        pwd_el.send_keys(password)

        self._click(AccountPageLocators.LOGIN_BUTTON)

        WebDriverWait(self.driver, self.timeout).until(
            EC.visibility_of_element_located(AccountPageLocators.ACCOUNT_BUTTON)
        )

    def logout(self):
        self._click(AccountPageLocators.LOGOUT_BUTTON)
        WebDriverWait(self.driver, self.timeout).until(
            EC.visibility_of_element_located(AccountPageLocators.LOGIN_AFTER_LOGOUT)
        )

    def go_to_order_history(self):
        self._click(AccountPageLocators.ORDER_HISTORY_BUTTON)
        WebDriverWait(self.driver, self.timeout).until(
            EC.visibility_of_element_located(AccountPageLocators.ORDER_COMPLETED)
        )

    # --- checks / getters ---
    def is_logged_in(self):
        try:
            self._wait_visible(AccountPageLocators.ACCOUNT_BUTTON, timeout=3)
            return True
        except TimeoutException:
            return False

    def is_logged_out(self):
        try:
            self._wait_visible(AccountPageLocators.LOGIN_AFTER_LOGOUT_BURGER, timeout=3)
            return True
        except TimeoutException:
            return False

    def get_completed_order_element(self):
        try:
            return self._find(AccountPageLocators.ORDER_COMPLETED)
        except TimeoutException:
            return None



