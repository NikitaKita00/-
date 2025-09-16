import allure
from selenium.webdriver.common.by import By
from .base_page import BasePage


class AccountPage(BasePage):
    _ORDERS_LINK_LOCATOR = (By.LINK_TEXT, "История заказов")
    _LOGOUT_BUTTON_LOCATOR = (By.XPATH, "//button[contains(text(), 'Выход')]")
    _ORDERS_BOX_LOCATOR = (By.CSS_SELECTOR, "[class*='OrderHistory_orderHistory']")
    _ENTER_BUTTON_LOCATOR = (By.XPATH, "//button[contains(text(), 'Войти')]")
    _PASSWORD_RECOVER_LINK_LOCATOR = (By.LINK_TEXT, "Восстановить пароль")

    @allure.step("Проверяем, что пользователь авторизован")
    def check_is_present_and_logged(self):
        logout_locators = [
            (By.XPATH, "//button[contains(text(), 'Выход')]"),
            (By.XPATH, "//button[text()='Выход']"),
            (By.XPATH, "//*[contains(text(), 'Выход')]"),
            (By.XPATH, "//button[contains(@class, 'logout')]"),
            (By.XPATH, "//a[contains(text(), 'Выход')]")
        ]
        
        for locator in logout_locators:
            try:
                element = self.find_element_safe(*locator, timeout=1)
                if element and element.is_displayed():
                    return True
            except:
                continue
        
        return False

    @allure.step("Проверяем, что пользователь не авторизован")
    def check_is_present_and_not_logged(self):
        enter_locators = [
            (By.XPATH, "//button[contains(text(), 'Войти')]"),
            (By.XPATH, "//button[text()='Войти']"),
            (By.XPATH, "//*[contains(text(), 'Войти')]"),
            (By.XPATH, "//a[contains(text(), 'Войти')]"),
            (By.XPATH, "//button[contains(@class, 'login')]")
        ]
        
        for locator in enter_locators:
            try:
                element = self.find_element_safe(*locator, timeout=1)
                if element and element.is_displayed():
                    return True
            except:
                continue
        
        return False

    @allure.step("Кликаем по ссылке 'История заказов'")
    def click_orders_link(self):
        orders_locators = [
            (By.LINK_TEXT, "История заказов"),
            (By.PARTIAL_LINK_TEXT, "История заказов"),
            (By.XPATH, "//*[contains(text(), 'История заказов')]"),
            (By.XPATH, "//a[contains(text(), 'История')]"),
            (By.XPATH, "//*[contains(@class, 'orders') or contains(@class, 'history')]")
        ]
        
        for locator in orders_locators:
            try:
                element = self.find_element_safe(*locator, timeout=1)
                if element and element.is_displayed():
                    self.safe_click(element)
                    return
            except:
                continue
        self.safe_click(self.get_element(*self._ORDERS_LINK_LOCATOR))

    @allure.step("Кликаем по кнопке 'Выход'")
    def click_logout_button(self):
        logout_locators = [
            (By.XPATH, "//button[contains(text(), 'Выход')]"),
            (By.XPATH, "//button[text()='Выход']"),
            (By.XPATH, "//*[contains(text(), 'Выход')]"),
            (By.XPATH, "//button[contains(@class, 'logout')]"),
            (By.XPATH, "//a[contains(text(), 'Выход')]")
        ]
        
        for locator in logout_locators:
            try:
                element = self.find_element_safe(*locator, timeout=1)
                if element and element.is_displayed():
                    self.safe_click(element)
                    return
            except:
                continue
        self.safe_click(self.get_element(*self._LOGOUT_BUTTON_LOCATOR))

    @allure.step("Проверяем отображение блока истории заказов")
    def is_orders_box_displayed(self):
        orders_box_locators = [
            (By.CSS_SELECTOR, "[class*='OrderHistory_orderHistory']"),
            (By.CSS_SELECTOR, "[class*='orderHistory']"),
            (By.CSS_SELECTOR, "[class*='order-history']"),
            (By.XPATH, "//*[contains(@class, 'order') and contains(@class, 'history')]"),
            (By.XPATH, "//*[contains(@class, 'OrderHistory')]")
        ]
        
        for locator in orders_box_locators:
            try:
                element = self.find_element_safe(*locator, timeout=1)
                if element and element.is_displayed():
                    return True
            except:
                continue
        
        return False

    @allure.step("Переходим к восстановлению пароля")
    def go_to_password_recover(self):
        self.safe_click(self.get_element(*self._PASSWORD_RECOVER_LINK_LOCATOR))
