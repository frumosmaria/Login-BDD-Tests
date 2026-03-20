from driver import Driver
from pages.login_page import LoginPage


def before_all(context):
    print("I just started all the tests execution")
    context.browser = Driver()
    context.login_page = LoginPage()


def after_all(context):
    print("I just finished all the tests execution")
    context.browser.close()