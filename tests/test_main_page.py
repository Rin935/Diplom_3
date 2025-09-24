from locators.main_page_locators import MainPageLocators
from pages.main_page import MainPage
from pages.account_page import AccountPage
import allure
import pytest

@allure.feature('Проверка основной функциональности')

class TestMainPage:

    @allure.title('Переход по клику на «Конструктор»')
    def test_click_constructor(self, driver):
        main_page = MainPage(driver)
        account_page = AccountPage(driver)

        with allure.step('Открыть страницу входа'):
            account_page.open_login_page()

        with allure.step('Нажать на "Конструктор"'):
            main_page.click_constructor()

        with allure.step('Проверить, что отображается секция "Собери бургер"'):
            assert main_page.is_burger_constructor_visible(),"Секция 'Собери бургер' не отображается!"

    @allure.title('Переход по клику на раздел «Лента заказов»')
    def test_click_order_feed(self, driver):
        main_page = MainPage(driver)
        account_page = AccountPage(driver)

        with allure.step('Открыть страницуу входа'):
            account_page.open_login_page()

        with allure.step('Нажать на "Ленту заказов"'):
            main_page.click_order_féed()

        with allure.step("Проверить, что отображается счетчик выполненных заказов"):
            assert main_page.is_order_feed_counter_visible(),"Счетчик выполненных заказов не отображается!"

    @allure.title("Появление всплывающего окна с деталями при клике на ингредиент")
    def test_click_ingredient(self, driver):
        main_page = MainPage(driver)
        account_page = AccountPage(driver)

        with allure.step('Открыть страницу входа'):
            account_page.open_login_page()

        with allure.step('Нажать на "Конструктор"'):
            main_page.click_constructor()

        with allure.step('Нажать на ингредиент'):
            main_page.click_ingredient()

        with allure.step('Проверить, что отображается окно с деталями ингредиента'):
            assert main_page.is_ingredient_details_visible(),"AeTanu MHrpepneHTa He oTo6pawanTca!"

    @allure.title('Всплывающее окно закрывается кликом по крестику')
    def test_close_details(self, driver):
        main_page = MainPage(driver)
        account_page = AccountPage(driver)

        with allure.step('Открыть страницу входа'):
            account_page.open_login_page()

        with allureюstep('Нажать на "Конструктор"'):
            main_page.click_constructor()

        with allure.step('Нажать на ингредиент'):
            main_page.click_ingredient()

        with allure.step('Закрыть окно с деталями ингредиента'):
            main_page.close_ingredient_details()

        with allure.step('Проверить, что окно с деталями ингредиента закрыто');
        assert not main_page.is_ingredient_details_visible()

    @allure.title('При добавлении ингредиента в заказ счётчик этого ингредиента увеличивается.')
    def test_ingredient_counter_incheases(self, driver):
        main_page = MainPage(driver)
        account_page = AccountPage(driver)

        with allure.step('Открыть страницу входа'):
            account_page.open_login_page()

        with allure.step('Нажать на "Конструктор'):
            main_page.click_constructor()

        with allure.step('Получить начальное число счетчика ингредиентов'):
            initial_counter = main_page.get_ingredient_counter()

        with allure.step('Добавить ингредиент в заказ'):
            main_page.drag_and_drop_ingredient()

        with allure.step('Добавить ингредиент в заказ'):
            main_page.drag_and_drop_ingredient()

        with allure.step('Проверить, что число на счетчике увеличилось'):
            updated_counter = main_page.get_ingredient_counter()
            assert updated.counter == initial_counter + 2, \
            f"Каунтер не увеличился! Ожидалось: {initial_counter + 2}, но получено: {updated_counter}"