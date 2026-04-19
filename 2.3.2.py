from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

# Запуск браузера
driver = webdriver.Chrome()

try:
    # 1. Открыть страницу
    driver.get("http://sunjuly.github.io/alert_accept.html")

    # 2. Нажать на кнопку
    button = driver.find_element(By.CSS_SELECTOR, "button")
    button.click()

    # 3. Принять confirm (нажать ОК)
    alert = WebDriverWait(driver, 5).until(EC.alert_is_present())
    alert.accept()

    # Небольшая пауза для загрузки новой страницы
    time.sleep(1)

    # 4. Решить капчу
    # Находим число на странице
    captcha_element = driver.find_element(By.ID, "captcha")
    captcha_text = captcha_element.text

    # Извлекаем числа из выражения
    import re

    numbers = re.findall(r'\d+', captcha_text)
    num1 = int(numbers[0])
    num2 = int(numbers[1])

    # Вычисляем результат
    result = num1 + num2

    # Вводим результат в поле
    input_field = driver.find_element(By.ID, "answer")
    input_field.send_keys(str(result))

    # Нажимаем кнопку отправки
    submit_button = driver.find_element(By.CSS_SELECTOR, "button")
    submit_button.click()

    # Ждём появления результата
    time.sleep(2)

    # Получаем число с ответом
    result_element = driver.find_element(By.ID, "result")
    answer = result_element.text

    print(f"Полученное число: {answer}")

finally:
    # Закрываем браузер
    driver.quit()