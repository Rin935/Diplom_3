from pages.base_page import BasePage
from locators.order_feed_page_locators import OrderFeedPageLocators
from data.data import FEED_URL

class OrderFeedPage(BasePage):

    def click_last_order(self):
        self.click_to_element(OrderFeedPageLocators.LAST_ORDER)

    def get_order_details_content(self):
        return self.get_text_from_element(OrderFeedPageLocators.ORDER_DETAILS_CONTENT)

    def get_total_orders_counter(self):
        text = self.get_text_from_element(OrderFeedPageLocators.TOTAL_ORDERS_COUNTER)
        return int(''.join(filter(str.isdigit, text)) or 0)

    def get_today_completed_counter(self):
        element = self.find_element_with_wait(OrderFeedPageLocators.TODAY_COMPLETED_COUNTER)
        return int(''.join(filter(str.isdigit, element.text)) or 0)

    def open_feed_page(self):
        self.navigate_to(FEED_URL)
        self.wait_for_element_visible(OrderFeedPageLocators.FEED_TITLE)

    def click_constructor(self):
        self.click_to_element(OrderFeedPageLocators.CONSTRUCTOR_BUTTON)

    def click_feed(self):
        # подождать заголовок страницы фида, затем нажать кнопку "Лента заказов"
        self.wait_for_element_visible(OrderFeedPageLocators.FEED_TITLE)
        self.click_when_clickable(OrderFeedPageLocators.ORDER_FEED_BUTTON)

    def click_place_an_order(self):
        self.click_to_element(OrderFeedPageLocators.PLACE_AN_ORDER)

    def click_account_button(self):
        self.click_when_clickable(OrderFeedPageLocators.ACCOUNT_BUTTON)

    def click_order_history_button(self):
        self.click_to_element(OrderFeedPageLocators.ORDER_HISTORY_BUTTON)

    def click_close_order_details(self):
        self.click_when_clickable(OrderFeedPageLocators.CLOSE_ORDER_DETAILS_BUTTON)

    def get_order_id_from_details(self):
        # ждём, пока текст заголовка заказа появится/изменится, затем возвращаем его
        el = self.find_and_wait_until_text_changes(OrderFeedPageLocators.ORDER_ID, initial_text="")
        return el.text.strip()

    def is_order_id_in_feed(self, order_id):
        # форматируем ID как в фиде (если нужно — 7 цифр с ведущими нулями)
        formatted_id = f"{int(order_id):d}"
        # ORDER_ID_IN_FEED локатор содержит шаблон с {0}
        template = OrderFeedPageLocators.ORDER_ID_IN_FEED
        locator = (template[0], template[1].format(formatted_id))
        try:
            self.find_element_with_wait(locator)
            return True
        except Exception:
            return False

    def is_order_number_in_progress(self, order_id):
        formatted_id = f"{int(order_id):d}"
        template = OrderFeedPageLocators.ORDER_IN_PROGRESS_LOCATOR
        locator = (template[0], template[1].format(formatted_id))
        try:
            self.find_element_with_wait(locator)
            return True
        except Exception:
            return False