from appium.webdriver.common.appiumby import AppiumBy
from pages.base_page import BasePage
import allure

class LoginPage(BasePage):
    username_field = (AppiumBy.XPATH, "//android.widget.EditText[@content-desc='test-Username']")
    password_field = (AppiumBy.XPATH, "//android.widget.EditText[@content-desc='test-Password']")
    login_button = (AppiumBy.XPATH, "//android.view.ViewGroup[@content-desc='test-LOGIN']")
    products_title = (AppiumBy.XPATH, "//android.widget.TextView[@text='PRODUCTS']")
    error_title = (AppiumBy.XPATH, "//android.widget.TextView[@text='Username and password do not match any user in this service.']")


    @allure.step("Ingresar usuario: {username}")
    def enter_username(self, username):
        self.send_keys(self.username_field, username)

    @allure.step("Ingresar contraseña")
    def enter_password(self, password):
        self.send_keys(self.password_field, password)

    @allure.step("Hacer clic en LOGIN")
    def click_login(self):
        self.click(self.login_button)

    @allure.step("Verificar pantalla de productos")
    def verify_products_screen(self):
        element = self.find_element(self.products_title)
        assert element.is_displayed(), "❌ El login no fue exitoso"
    
    @allure.step("Verificar pantalla de error de login")
    def verify_login_error(self):
        element =self.find_element(self.error_title)
        assert element.is_displayed() 
