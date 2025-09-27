from behave import given, when, then
from appium import webdriver
from appium.options.android import UiAutomator2Options
from pages.login_page import LoginPage

@given("la app está abierta")
def open_app(context):
    options = UiAutomator2Options()
    options.platform_name = "Android"
    options.device_name = "emulator-5554"
    options.automation_name = "UiAutomator2"
    options.app_package = "com.swaglabsmobileapp"
    options.app_activity = "com.swaglabsmobileapp.SplashActivity"

    context.driver = webdriver.Remote("http://127.0.0.1:4723", options=options)
    context.login_page = LoginPage(context.driver)

@when('ingreso el usuario "{username}" y la contraseña "{password}"')
def enter_credentials(context, username, password):
    context.login_page.enter_username(username)
    context.login_page.enter_password(password)

@when("hago clic en login")
def click_login(context):
    context.login_page.click_login()

@then("debería ver la pantalla de productos")
def verify_products_screen(context):
    context.login_page.verify_products_screen()
    context.driver.quit()

@then("debería ver un mensaje de error")
def verify_login_error(context):
    context.login_page.verify_login_error()
    context.driver.quit()
