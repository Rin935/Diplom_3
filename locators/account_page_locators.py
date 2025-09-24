from selenium.webdriver.common.by import By

class AccountPageLocators:
    ACCOUNT_BUTTON = (By.XPATH, "//p[contains(text(),'Личный кабинет')]")
EMAIL_INPUT = (By.XPATH, "//input[@name='name']")
PASSWORD_INPUT = (By.XPATH, "//input[@name='password' or @placeholder='Пароль']")
LOGIN_BUTTON = (By.CSS_SELECTOR, ".button_button__33qZ0")
LOGOUT_BUTTON = (By.XPATH, "//button[contains(text(),'Выход')]")
ORDER_HISTORY_BUTTON = (
By.XPATH,
"//a[contains(@class,'Account_link') and contains(@class,'text_type_main-medium') and contains(@class,'text_color_inactive')]"
)
ORDER_COMPLETED = (
By.XPATH,
"//p[(contains(@class,'OrderHistory_visible') or contains(@class,'order-history')) and contains(@class,'text_type_main-small') and contains(@class,'mb-7')]"
)
LOGIN_AFTER_LOGOUT = (By.XPATH, "//h2[contains(text(),'Вход')]")
LOGIN_AFTER_LOGOUT_BURGER = (
By.XPATH,
"//h1[contains(@class,'text_type_main-large') and contains(@class,'mb-5') and contains(@class,'mt-10')]"
)