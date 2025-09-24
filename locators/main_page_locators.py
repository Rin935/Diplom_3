from selenium.webdriver.common.by import By

class MainPageLocators:
    CONSTRUCTOR_BUTTON = (By.XPATH, "//p[contains(text(),'Конструктор')]")
BURGER_CONSTRUCTOR_SECTION = (By.XPATH, "//section[contains(@class,'BurgerIngredients_ingredients')]")
ORDER_FEED_BUTTON = (By.XPATH, "//p[contains(text(),'Лента заказов')]")
COMPLETED_ORDERS = (By.XPATH, "//p[contains(text(),'Готовы:')]")
COMPLETED_ORDERS_COUNTER = (By.XPATH, "//p[normalize-space(text())='153072']")
INGREDIENT_R2D3_BUN = (By.XPATH, "//img[@alt='Флюоресцентная булка R2-D3']")
INGREDIENT_DETAILS_TITLE = (
By.XPATH,
"//h2[contains(@class,'Modal_modal__title') and contains(@class,'text') and normalize-space(text())='Детали ингредиента']"
)
CLOSE_INGREDIENT_DETAILS_BUTTON = (
By.XPATH,
"//section[contains(@class,'Modal_modal') and contains(@class,'Modal_modal_opened')]//button[@type='button' and (contains(@class,'Button') or contains(@class,'close') or normalize-space(.)='Закрыть')]"
)
ORDER_TARGET_TOP = (By.XPATH, "//img[@alt='Перетяните булку сюда (верх)']")
INGREDIENT_COUNTER = (By.XPATH, "//p[contains(@class,'counter_counter__num')]")
PLACE_AN_ORDER = (
By.XPATH,
"//button[contains(@class,'button_button') and contains(@class,'button_button_type_primary') and normalize-space() = 'Оформить заказ']"
)
ORDER_SUCCESS_MESSAGE = (By.XPATH, "//p[contains(@class,'text_type_main-small') and contains(@class,'mb-2')]")
ORDER_IN_PROGRESS_LOCATOR = (
By.XPATH,
"//ul[contains(@class,'OrderFeed_orderList')]/li[1]//*[contains(normalize-space(.), '{0}')]"
)