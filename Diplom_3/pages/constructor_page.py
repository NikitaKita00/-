import allure
from .base_page import BasePage
from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By


class ConstructorPage(BasePage):
    _BURGER_LOCATOR = (By.CSS_SELECTOR, "[class*='BurgerConstructor_basket']")
    _ORDER_CREATE_BUTTON_LOCATOR = (By.XPATH, "//button[contains(text(), 'Оформить заказ')]")
    _TITLE_LOCATOR = (By.XPATH, "//h1[contains(text(), 'Соберите бургер')]")

    @property
    def burger(self):
        locators = [
            (By.CSS_SELECTOR, "[class*='BurgerConstructor_basket']"),
            (By.CSS_SELECTOR, "[class*='burger-constructor']"),
            (By.CSS_SELECTOR, "[class*='constructor']"),
            (By.XPATH, "//div[contains(@class, 'constructor')]"),
            (By.XPATH, "//section[contains(@class, 'constructor')]")
        ]
        
        for locator in locators:
            try:
                return self.get_element(*locator)
            except:
                continue
        return self.get_element(*self._BURGER_LOCATOR)

    @allure.step("Проверяем, что страница конструктора загружена")
    def check_is_present(self):
        return self.get_element(*self._TITLE_LOCATOR)

    @property
    def order_create_button(self):
        locators = [
            (By.XPATH, "//button[contains(text(), 'Оформить заказ')]"),
            (By.XPATH, "//button[normalize-space()='Оформить заказ']"),
            (By.CSS_SELECTOR, "button[class*='button_button']"),
            (By.XPATH, "//button[@type='button' and contains(., 'заказ')]")
        ]
        
        for locator in locators:
            try:
                return self.get_element(*locator)
            except:
                continue
        return self.get_element(*self._ORDER_CREATE_BUTTON_LOCATOR)

    @allure.step("Добавляем ингредиент {name} в конструктор")
    def add_ingredient(self, name):
        ingredient = self.ingredient(name)
        burger_constructor = self.burger

        self.scroll_to_element(ingredient)
        import time
        for _ in range(3):
            try:
                self.safe_click(ingredient)
                time.sleep(0.5)
            except:
                pass
        try:
            ActionChains(self._driver).drag_and_drop(ingredient, burger_constructor).perform()
            time.sleep(0.5)
        except:
            pass
                
    def _drag_and_drop_method1(self, source, target):
        actions = ActionChains(self._driver)
        actions.click_and_hold(source)
        actions.move_to_element(target)
        actions.release()
        actions.perform()
        
    def _html5_drag_and_drop(self, source, target):
        """Замена HTML5 drag-and-drop на чистый Python через ActionChains"""
        actions = ActionChains(self._driver)
        actions.drag_and_drop(source, target)
        actions.perform()
        
    def _mouse_drag_and_drop(self, source, target):
        actions = ActionChains(self._driver)
        actions.move_to_element(source)
        actions.click_and_hold()
        actions.move_to_element(target)
        actions.release()
        actions.perform()

    @allure.step("Создаем заказ")
    def create_order(self):
        """Создает заказ, используя различные методы поиска кнопки"""
        try:
            self.safe_click(self.order_create_button)
        except Exception as e:
            alternative_locators = [
                (By.XPATH, "//button[contains(text(), 'Оформить')]"),
                (By.XPATH, "//button[contains(text(), 'заказ')]"),
                (By.CSS_SELECTOR, "button[class*='button']")
            ]
            
            for locator in alternative_locators:
                try:
                    btn = self.find_element_safe(*locator, timeout=0.5)
                    if btn and btn.is_enabled():
                        self.safe_click(btn)
                        break
                except:
                    continue

    def ingredient(self, name):
        locators = [
            (By.XPATH, f"//p[text()='{name}']/ancestor::a"),
            (By.XPATH, f"//span[text()='{name}']/ancestor::a"),
            (By.XPATH, f"//p[contains(text(), '{name}')]/ancestor::a"),
            (By.XPATH, f"//span[contains(text(), '{name}')]/ancestor::a"),
            (By.XPATH, f"//*[text()='{name}']/ancestor::a"),
            (By.XPATH, f"//*[contains(text(), '{name}')]/ancestor::a"),
            (By.XPATH, f"//div[contains(@class, 'ingredient')]//p[text()='{name}']/ancestor::a"),
            (By.XPATH, f"//div[contains(@class, 'card')]//p[text()='{name}']/ancestor::a"),
            (By.XPATH, f"//a[contains(., '{name}')]"),
            (By.XPATH, f"//*[@data-cy or @data-testid]//*[text()='{name}']/ancestor::a"),
            (By.XPATH, f"//ul//a[contains(., '{name}')]"),
            (By.XPATH, f"//div[contains(@class, 'grid')]//a[contains(., '{name}')]")
        ]
        
        for locator in locators:
            try:
                element = self.get_element(*locator)
                if element:
                    return element
            except:
                continue
        return self.get_element(By.XPATH, f"//p[text()='{name}']/ancestor::a")

    @allure.step("Проверяем, что ингредиент {name} добавлен в конструктор")
    def check_ingredient_in_constructor(self, name):
        """Проверяем, был ли ингредиент добавлен в конструктор"""
        try:
            element = self.find_element_safe(By.XPATH, f"//*[contains(@class, 'constructor')]//*[contains(text(), '{name}')]", timeout=1)
            return element is not None
        except:
            return False

    @allure.step("Получаем количество ингредиента {name}")
    def ingredient_count(self, name):
        try:
            locators = [
                (By.XPATH, f"//p[text()='{name}']/ancestor::*//span[contains(@class, 'counter')]"),
                (By.XPATH, f"//*[contains(text(), '{name}')]/ancestor::*//span[text()>='0' and text()<='99']")
            ]
            
            for locator in locators:
                try:
                    element = self.find_element_safe(*locator, timeout=0.5)
                    if element:
                        text = element.text.strip()
                        if text.isdigit():
                            return int(text)
                except:
                    continue
            return 0
        except:
            return 0
