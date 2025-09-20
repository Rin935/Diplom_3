from selenium.webdriver.common.by import By

class OrderFeedPageLocators:
    PLACE_AN_ORDER = (
By.XPATH,
"//button[contains(@class,'button_button') and contains(@class,'button_button_type_primary') and normalize-space() = 'Оформить заказ']"
)
ORDER_FEED_BUTTON = (By.XPATH, "//p[contains(text(),'Лента заказов')]")
CONSTRUCTOR_BUTTON = (By.XPATH, "//p[contains(text(),'Конструктор')]")
ORDER_HISTORY_BUTTON = (
By.XPATH,
"//a[contains(@class,'Account_link') and contains(@class,'text_type_main-medium') and contains(@class,'text_color_inactive') and normalize-space(text())='История заказов']"
)
ACCOUNT_BUTTON = (By.XPATH, "//p[contains(text(),'Личный кабинет')]")
LAST_ORDER = (
By.XPATH,
"//div[contains(@class,'OrderFeed_orderFeed') or contains(@class,'order-feed')]/div[contains(@class,'OrderFeed_contentBox') or contains(@class,'content-box')]//ul[contains(@class,'orderfeed_list') or contains(@class,'OrderFeed_orderList')]/li[1]"
)
ORDER_DETAILS_CONTENT = (By.XPATH, "//p[contains(@class,'text_type_main-medium') and contains(@class,'mb-8')]")
TOTAL_ORDERS_COUNTER = (By.XPATH, "//div[contains(@class,'mb-15')]//p[contains(@class,'OrderFeed_number') and normalize-space(text())]")
TODAY_COMPLETED_COUNTER = (By.XPATH, "//p[contains(@class,'OrderFeed_number__2MbrQ') and contains(@class,'text_type_digits_large')]")
CLOSE_ORDER_DETAILS_BUTTON = (By.XPATH, "//button[@type='button' and .//svg]")
ORDER_ID = (By.XPATH, "//h2[contains(@class,'Modal_modal__title') and normalize-space(text())]")
ORDER_ID_IN_FEED = (By.XPATH, "//*[contains(normalize-space(.), '{0}')]")
ORDER_IN_PROGRESS_LOCATOR = (By.XPATH, "//ul[contains(@class, 'OrderFeed_orderList')]/li[1]")
FEED_TITLE = (By.XPATH, "//h1[contains(@class,'text_type_main-large')]")
LOGIN_AFTER_LOGOUT_BURGER = (
By.XPATH,
"//h1[contains(@class,'text_type_main-large') and contains(@class,'mb-5') and contains(@class,'mt-10')]"
)