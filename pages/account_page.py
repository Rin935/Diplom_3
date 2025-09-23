import allure
from selenium.common.exceptions import TimeoutException
from locators.account_page_locators import AccountPageLocators
from base_page import BasePage

class AccountPage(BasePage):
    URL = "https://stellarburgers.nomoreparties.site/account"

    def __init__(self, driver, default_timeout: int = 10):
        super().__init__(driver, default_timeout=default_timeout)

    # --- navigation ---
    def open(self):
        with allure.step(f"Открыть страницу: {self.URL}"):
            self.open_url(self.URL)
            # если элемент может не появиться сразу — игнорируем таймаут
            try:
                self.wait_visible(AccountPageLocators.ACCOUNT_BUTTON)
            except TimeoutException:
                pass

    # --- actions ---
    def click_account_button(self):
        with allure.step("Нажать кнопку 'Личный кабинет'"):
            self.click(AccountPageLocators.ACCOUNT_BUTTON)

    def login(self, email, password):
        with allure.step(f"Ввести email: {email}"):
            self.send_keys(AccountPageLocators.EMAIL_INPUT, email)
        with allure.step("Ввести пароль"):
            self.send_keys(AccountPageLocators.PASSWORD_INPUT, password)
        with allure.step("Нажать кнопку 'Войти'"):
            self.click(AccountPageLocators.LOGIN_BUTTON)
        with allure.step("Ожидать появления кнопки 'Личный кабинет'"):
            self.wait_visible(AccountPageLocators.ACCOUNT_BUTTON)

    def logout(self):
        with allure.step("Нажать кнопку 'Выйти'"):
            self.click(AccountPageLocators.LOGOUT_BUTTON)
        with allure.step("Ожидать появления элемента после логаута"):
            self.wait_visible(AccountPageLocators.LOGIN_AFTER_LOGOUT)

    def go_to_order_history(self):
        with allure.step("Перейти в историю заказов"):
            self.click(AccountPageLocators.ORDER_HISTORY_BUTTON)
        with allure.step("Ожидать появления завершённого заказа"):
            self.wait_visible(AccountPageLocators.ORDER_COMPLETED)

    # --- checks / getters ---
    def is_logged_in(self):
        with allure.step("Проверить, выполнен ли вход"):
            return self.is_visible(AccountPageLocators.ACCOUNT_BUTTON, timeout=3)

    def is_logged_out(self):
        with allure.step("Проверить, выполнен ли выход"):
            return self.is_visible(AccountPageLocators.LOGIN_AFTER_LOGOUT_BURGER, timeout=3)

    def get_completed_order_element(self):
        with allure.step("Получить элемент завершённого заказа, если он есть"):
            return self.find_or_none(AccountPageLocators.ORDER_COMPLETED)