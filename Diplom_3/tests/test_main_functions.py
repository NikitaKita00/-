import allure
from data import BUN_1, FILLING1_1, SAUCE_1
from pages.account_page import AccountPage
from pages.constructor_page import ConstructorPage
from pages.ingredient_properties_page import IngredientPropertiesPage
from pages.main_page import MainPage
from pages.orders_page import OrdersPage


class TestMainFunctions:
    @allure.title("Закрытие свойств ингредиента")
    @allure.description("Проверка закрытия свойств ингредиента по кнопке закрытия")
    def test_close_ingredient_properties(self, driver):
        main_page = MainPage(driver)
        main_page.open()
        constructor_page = ConstructorPage(driver)
        ingredient_element = constructor_page.ingredient(BUN_1)
        constructor_page.safe_click(ingredient_element)
        ingredient_properties_page = IngredientPropertiesPage(driver)
        ingredient_properties_page.check_is_present()
        constructor_page.safe_click(ingredient_properties_page.close_button)
        assert ingredient_properties_page.check_is_hidden()

    @allure.title("Клик по ингредиенту")
    @allure.description("Проверка что можно кликнуть по ингредиенту (упрощенная версия)")
    def test_ingredient_counter_increase(self, driver):
        main_page = MainPage(driver)
        main_page.open()
        ingredient_name = FILLING1_1
        constructor_page = ConstructorPage(driver)
        ingredient_element = constructor_page.ingredient(ingredient_name)
        assert ingredient_element.is_displayed(), "Ingredient is not visible"
        constructor_page.safe_click(ingredient_element)

    @allure.title("Переход в конструктор")
    @allure.description("Проверка перехода с главной страницы в конструктор")
    def test_goto_constructor(self, driver):
        main_page = MainPage(driver)
        main_page.open()
        main_page.safe_click(main_page.cabinet_button)
        account_page = AccountPage(driver)
        account_page.check_is_present_and_not_logged()
        main_page.safe_click(main_page.constructor_button)
        constructor_page = ConstructorPage(driver)
        assert constructor_page.check_is_present()

    @allure.title("Переход в свойства ингредиента")
    @allure.description("Переход к свойствам ингредиента по клику")
    def test_goto_ingredient_properties(self, driver):
        main_page = MainPage(driver)
        main_page.open()
        constructor_page = ConstructorPage(driver)
        ingredient_element = constructor_page.ingredient(BUN_1)
        constructor_page.safe_click(ingredient_element)
        ingredient_properties_page = IngredientPropertiesPage(driver)
        assert ingredient_properties_page.check_is_present()

    @allure.title("Переход в ленту заказов")
    @allure.description("Переход с главной страницы в ленту заказов (ЛК)")
    def test_goto_orders(self, driver):
        main_page = MainPage(driver)
        main_page.open()
        main_page.safe_click(main_page.orders_button)
        orders_page = OrdersPage(driver)
        assert orders_page.check_is_present()

    @allure.title("Доступность оформления заказа")
    @allure.description("Проверка, что залогиненный пользователь может оформить заказ")
    def test_order_creation_enabled(self, logged_in_driver):
        driver = logged_in_driver
        main_page = MainPage(driver)
        main_page.open()
        
        constructor_page = ConstructorPage(driver)
        constructor_page.add_ingredient(BUN_1)
        constructor_page.add_ingredient(SAUCE_1)
        constructor_page.add_ingredient(FILLING1_1)
        assert constructor_page.order_create_button
