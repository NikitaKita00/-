import allure
from selenium.webdriver.common.by import By
from .base_page import BasePage
import re


class OrderNewPage(BasePage):
    _ORDER_ID_LOCATOR = (By.CSS_SELECTOR, "[class*='Modal_modal__title']")
    _CLOSE_BUTTON_LOCATOR = (By.CSS_SELECTOR, "[class*='Modal_modal__close']")

    @allure.step("Получаем ID созданного заказа")
    def get_order_id(self):
        locators = [
            (By.CSS_SELECTOR, "[class*='Modal_modal__title']"),
            (By.XPATH, "//*[contains(text(), '#')]"),
            (By.XPATH, "//h2[contains(@class, 'text')]"),
            (By.XPATH, "//*[contains(@class, 'Modal') and contains(text(), '#')]")
        ]
        
        for locator in locators:
            try:
                element = self.get_element(*locator)
                text = element.text
                numbers = re.findall(r'\d+', text)
                if numbers:
                    return int(numbers[0])
            except:
                continue
        return 0

    @property
    def order_id(self):
        """Свойство для обратной совместимости"""
        return self.get_order_id()

    @allure.step("Получаем кнопку закрытия модального окна заказа")
    def get_close_button(self):
        close_locators = [
            (By.CSS_SELECTOR, "[class*='Modal_modal__close']"),
            (By.CSS_SELECTOR, "[class*='modal__close']"),
            (By.CSS_SELECTOR, "[class*='close']"),
            (By.XPATH, "//button[contains(@class, 'close')]"),
            (By.XPATH, "//div[contains(@class, 'close')]"),
            (By.XPATH, "//*[@aria-label='close' or @aria-label='закрыть']"),
            (By.XPATH, "//button[contains(text(), '×') or contains(text(), 'x')]")
        ]
        
        for locator in close_locators:
            try:
                element = self.find_element_safe(*locator, timeout=3)
                if element:
                    return element
            except:
                continue
        return self.get_element(*self._CLOSE_BUTTON_LOCATOR)

    @property
    def close_button(self):
        """Свойство для обратной совместимости"""
        return self.get_close_button()

    @allure.step("Закрываем модальное окно нового заказа")
    def close_modal(self):
        close_btn = self.get_close_button()
        self.safe_click(close_btn)

    @allure.step("Безопасно закрываем модальное окно нового заказа")
    def close_modal_safely(self):
        """Закрывает модальное окно с несколькими fallback методами"""
        try:
            self.close_modal()
        except Exception as e:
            try:
                from selenium.webdriver.common.keys import Keys
                from selenium.webdriver.common.by import By
                body = self.find_element_safe(By.TAG_NAME, "body", timeout=2)
                if body:
                    body.send_keys(Keys.ESCAPE)
            except:
                try:
                    overlay = self.find_element_safe(By.CSS_SELECTOR, "[class*='overlay']", timeout=2)
                    if overlay:
                        self.safe_click(overlay)
                except:
                    pass

    @allure.step("Ждем появления модального окна с заказом")
    def wait_for_modal(self, timeout=8):
        """Ожидает появления модального окна с заказом"""
        try:
            from selenium.webdriver.support.ui import WebDriverWait
            WebDriverWait(self._driver, timeout).until(
                lambda d: self.check_modal_is_present()
            )
        except:
            pass

    @allure.step("Проверяем, что модальное окно с заказом отображается")
    def check_modal_is_present(self):
        modal_locators = [
            (By.XPATH, "//*[contains(@class, 'Modal') and contains(@class, 'title')]"),
            (By.XPATH, "//*[contains(@class, 'Modal')]//h2"),
            (By.XPATH, "//*[contains(@class, 'modal') and contains(text(), '#')]"),
            (By.CSS_SELECTOR, "[class*='Modal_modal__title']"),
            (By.CSS_SELECTOR, "[class*='modal__title']"),
            (By.CSS_SELECTOR, "[class*='Modal_modal']:not([style*='display: none'])"),
            (By.XPATH, "//div[contains(@class, 'Modal') and not(contains(@style, 'display: none'))]")
        ]
        
        for locator in modal_locators:
            try:
                element = self.find_element_safe(*locator, timeout=2)
                if element and element.is_displayed():
                    text = element.text
                    if '#' in text or 'заказ' in text.lower() or any(char.isdigit() for char in text):
                        return True
            except:
                continue
        try:
            visible_modals = self.find_elements(By.XPATH, "//*[contains(@class, 'Modal') or contains(@class, 'modal')]")
            for modal in visible_modals:
                if modal.is_displayed() and modal.size['height'] > 0:
                    return True
        except:
            pass
        
        return False
