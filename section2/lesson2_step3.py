from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
import time

link = "https://suninjuly.github.io/selects1.html"

# ВЫБРАТЬ ЭЛЕМЕНТ СПИСКА С ПОМОЩЬЮ select
try:
    browser = webdriver.Chrome()
    browser.get(link)

    x = browser.find_element(By.CSS_SELECTOR, "h2 > span:nth-child(2)").text
    y = browser.find_element(By.CSS_SELECTOR, "h2 > span:nth-child(4)").text
    result = int(x) + int(y)

    select = Select(browser.find_element(By.TAG_NAME, "select"))
    select.select_by_value(str(result))

    time.sleep(1)
    button = browser.find_element(By.XPATH, "//button[text()='Submit']")
    button.click()

finally:
    time.sleep(5)
    browser.quit()