from selenium import webdriver
from selenium.webdriver.common.by import By
import time
import os

# ЗАГРУЗКА ФАЙЛА
try:
    link = "http://suninjuly.github.io/file_input.html"
    browser = webdriver.Chrome()
    browser.get(link)

    inputs = browser.find_elements(By.CSS_SELECTOR, "div > input")
    for i in inputs:
        i.send_keys("Текст")

    current_dir = os.path.abspath(os.path.dirname(__file__)) # путь до директории
    file_path = os.path.join(current_dir, "somefile.txt") # добавляем название файла в путь

    file = browser.find_element(By.ID, "file")
    file.send_keys(file_path)

    button = browser.find_element(By.XPATH, "//button[text()='Submit']")
    button.click()

finally:
    time.sleep(5)
    browser.quit()


