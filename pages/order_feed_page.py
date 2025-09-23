from pages.base_page import BasePage
from locators.order_feed_page_locators import OrderFeedPageLocators
from data.data import FEED_URL
import allure

class OrderFeedPage(BasePage):

    def click_last_order(self):
        with allure.step("Кликнуть по последнему заказу в ленте"):
            self.click_to_element(OrderFeedPageLocators.LAST_ORDER)

    def get_order_details_content(self):
        with allure.step("Получить содержимое деталей заказа"):
            return self.get_text_from_element(OrderFeedPageLocators.ORDER_DETAILS_CONTENT)

    def get_total_orders_counter(self):
        with allure.step("Получить общий счётчик заказов"):
            text = self.get_text_from_element(OrderFeedPageLocators.TOTAL_ORDERS_COUNTER)
            return int(''.join(filter(str.isdigit, text)) or 0)

    def get_today_completed_counter(self):
        with allure.step("Получить счётчик завершённых сегодня заказов"):
            el = self.find_element_with_wait(OrderFeedPageLocators.TODAY_COMPLETED_COUNTER)
            return int(''.join(filter(str.isdigit, el.text)) or 0)

    def open_feed_page(self):
        with allure.step("Открыть страницу ленты заказов"):
            self.navigate_to(FEED_URL)
            self.wait_for_element_visible(OrderFeedPageLocators.FEED_TITLE)

    def click_constructor(self):
        with allure.step("Кликнуть кнопку 'Конструктор'"):
            self.click_to_element(OrderFeedPageLocators.CONSTRUCTOR_BUTTON)

    def click_feed(self):
        with allure.step("Ожидать заголовок фида и кликнуть 'Лента заказов'"):
            self.wait_for_element_visible(OrderFeedPageLocators.FEED_TITLE)
            self.click_when_clickable(OrderFeedPageLocators.ORDER_FEED_BUTTON)

    def click_place_an_order(self):
        with allure.step("Кликнуть 'Оформить заказ'"):
            self.click_to_element(OrderFeedPageLocators.PLACE_AN_ORDER)

    def click_account_button(self):
        with allure.step("Кликнуть кнопку 'Личный кабинет'"):
            self.click_when_clickable(OrderFeedPageLocators.ACCOUNT_BUTTON)

    def click_order_history_button(self):
        with allure.step("Кликнуть кнопку 'История заказов'"):
            self.click_to_element(OrderFeedPageLocators.ORDER_HISTORY_BUTTON)

    def click_close_order_details(self):
        with allure.step("Закрыть детали заказа"):
            self.click_when_clickable(OrderFeedPageLocators.CLOSE_ORDER_DETAILS_BUTTON)

    def get_order_id_from_details(self):
        with allure.step("Получить ID заказа из деталей"):
            el = self.find_and_wait_until_text_changes(OrderFeedPageLocators.ORDER_ID, initial_text="")
            return el.text.strip()

    def is_order_id_in_feed(self, order_id):
        with allure.step(f"Проверить, что заказ с ID {order_id} присутствует в ленте"):
            formatted_id = f"{int(order_id):d}"
            template = OrderFeedPageLocators.ORDER_ID_IN_FEED
            locator = (template[0], template[1].format(formatted_id))
            return self.is_visible(locator)

    def is_order_number_in_progress(self, order_id):
        with allure.step(f"Проверить, что заказ {order_id} находится в статусе 'В работе'"):
            formatted_id = f"{int(order_id):d}"
            template = OrderFeedPageLocators.ORDER_IN_PROGRESS_LOCATOR
            locator = (template[0], template[1].format(formatted_id))
            return self.is_visible(locator)