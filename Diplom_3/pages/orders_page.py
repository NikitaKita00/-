import allure
from selenium.webdriver.common.by import By
from .base_page import BasePage


class OrdersPage(BasePage):
    _ORDER_LAST_LOCATOR = (By.CSS_SELECTOR, "[class*='OrderHistory_link']:first-child")
    _ORDERS_TODAY_LOCATOR = (By.XPATH, "//p[text()='Выполнено за сегодня:']/following-sibling::p")
    _ORDERS_TOTAL_LOCATOR = (By.XPATH, "//p[text()='Выполнено за все время:']/following-sibling::p")
    _TITLE_LOCATOR = (By.XPATH, "//h1[text()='Лента заказов']")

    @allure.step("Получаем заказ по ID {order_id}")
    def order_by_id(self, order_id):
        locators = [
            (By.PARTIAL_LINK_TEXT, f"#{order_id}"),
            (By.XPATH, f"//*[contains(text(), '#{order_id}')]"),
            (By.XPATH, f"//a[contains(text(), '{order_id}')]")
        ]
        
        for locator in locators:
            try:
                element = self.find_element_safe(*locator, timeout=0.5)
                if element:
                    return element
            except:
                continue
        return self.get_element(*locators[0])

    @allure.step("Получаем заказ {order_id} из списка в работе")
    def order_in_progress_list(self, order_id):
        locators = [
            (By.XPATH, f"//ul[contains(@class, 'orderListReady')]/li[text()='{order_id}']"),
            (By.XPATH, f"//*[contains(@class, 'progress') or contains(@class, 'ready')]//*[text()='{order_id}']")
        ]
        
        for locator in locators:
            try:
                element = self.find_element_safe(*locator, timeout=0.5)
                if element:
                    return element
            except:
                continue
        return self.get_element(*locators[0])

    @property
    def order_last(self):
        return self.get_element(*self._ORDER_LAST_LOCATOR)

    def _extract_number_from_element(self, locator):
        """Вспомогательный метод для извлечения числа из элемента"""
        try:
            element = self.get_element(*locator)
            text = element.text.strip()
            import re
            numbers = re.findall(r'\d+', text)
            if numbers:
                return int(numbers[0])
        except:
            pass
        return 0

    @property
    def orders_today(self):
        return self._extract_number_from_element(self._ORDERS_TODAY_LOCATOR)

    @property
    def orders_total(self):
        return self._extract_number_from_element(self._ORDERS_TOTAL_LOCATOR)

    @allure.step("Проверяем, что страница ленты заказов загружена")
    def check_is_present(self):
        return self.get_element(*self._TITLE_LOCATOR).is_displayed()
