from pages.base_page import BasePage
from locators.main_page_locators import MainPageLocators
import allure

class MainPage(BasePage):

    def click_constructor(self):
        with allure.step("Нажать кнопку 'Конструктор'"):
            self.click(MainPageLocators.CONSTRUCTOR_BUTTON)

    def click_place_an_order(self):
        with allure.step("Нажать кнопку 'Оформить заказ'"):
            self.click(MainPageLocators.PLACE_AN_ORDER)

    def is_burger_constructor_visible(self):
        with allure.step("Проверить видимость секции конструктора бургера"):
            return self.is_visible(MainPageLocators.BURGER_CONSTRUCTOR_SECTION)

    def click_order_feed(self):
        with allure.step("Нажать кнопку 'Лента заказов'"):
            self.click(MainPageLocators.ORDER_FEED_BUTTON)

    def is_order_feed_counter_visible(self):
        with allure.step("Проверить видимость счётчика завершённых заказов"):
            return self.is_visible(MainPageLocators.COMPLETED_ORDERS)

    def click_ingredient(self):
        with allure.step("Открыть карточку ингредиента"):
            self.click(MainPageLocators.INGREDIENT_R2D3_BUN)

    def is_ingredient_details_visible(self):
        with allure.step("Проверить видимость модалки деталей ингредиента"):
            return self.is_visible(MainPageLocators.CLOSE_INGREDIENT_DETAILS_BUTTON)

    def close_ingredient_details(self):
        with allure.step("Закрыть модалку деталей ингредиента"):
            self.click(MainPageLocators.CLOSE_INGREDIENT_DETAILS_BUTTON)

    def add_ingredient_to_order(self):
        with allure.step("Добавить ингредиент в заказ"):
            # если локатор ADD_INGREDIENT_BUTTON отсутствует — используйте click_ingredient() или drag_and_drop
            self.click(MainPageLocators.ADD_INGREDIENT_BUTTON)

    def get_ingredient_counter(self):
        with allure.step("Получить счётчик ингредиента"):
            text = self.get_text(MainPageLocators.INGREDIENT_COUNTER)
            return int(''.join(filter(str.isdigit, text)) or 0)

    def drag_and_drop_ingredient(self):
        with allure.step("Перетащить ингредиент в область заказа"):
            ingredient_locator = MainPageLocators.INGREDIENT_R2D3_BUN
            target_locator = MainPageLocators.ORDER_TARGET_TOP
            self.drag_and_drop(ingredient_locator, target_locator)

    def get_order_success_message(self):
        with allure.step("Получить сообщение об успешном заказе"):
            return self.get_text(MainPageLocators.ORDER_SUCCESS_MESSAGE)