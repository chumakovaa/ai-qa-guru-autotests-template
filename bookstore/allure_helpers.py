import allure

from core import browser

def attach_screenshot():
   screenshot = browser.driver.get_screenshot_as_png()
   allure.attach(
       body=screenshot,
       name="screenshot",
       attachment_type=allure.attachment_type.PNG,
   )
