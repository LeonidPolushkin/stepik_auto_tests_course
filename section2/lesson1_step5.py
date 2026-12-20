import math
from selenium import webdriver
from selenium.webdriver.common.by import By
import time

# РАДИОКНОПКИ И ЧЕКБОКСЫ
def calc(x):
  return str(math.log(abs(12*math.sin(int(x)))))

try:
    link = "https://suninjuly.github.io/math.html"
    browser = webdriver.Chrome()
    browser.get(link)

    x = browser.find_element(By.CSS_SELECTOR, ".nowrap#input_value").text
    y = calc(x)
    input_x = browser.find_element(By.ID, "answer")
    input_x.send_keys(y)
    checkbox = browser.find_element(By.ID, "robotCheckbox")
    checkbox.click()
    radio = browser.find_element(By.ID, "robotsRule")
    radio.click()

    time.sleep(2)
    button = browser.find_element(By.XPATH, "//button[text()='Submit']")
    button.click()

finally:
    time.sleep(5)
    browser.quit()