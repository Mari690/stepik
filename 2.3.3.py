from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import re
import time

# Запуск браузера
driver = webdriver.Chrome()

try:
    # 1. Открыть страницу
    driver.get("http://sunjuly.github.io/redirect_accept.html")

    # 2. Нажать на кнопку
    button = driver.find_element(By.CSS_SELECTOR, "button")
    button.click()

    # 3. Переключиться на новую вкладку
    # Получаем список всех открытых вкладок
    all_tabs = driver.window_handles
    # Переключаемся на последнюю вкладку (новую)
    driver.switch_to.window(all_tabs[-1])

    # Небольшая пауза для загрузки новой страницы
    time.sleep(1)

    # 4. Решить капчу
    # Находим текст капчи
    captcha_element = WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.ID, "captcha"))
    )
    captcha_text = captcha_element.text

    # Извлекаем числа из выражения
    numbers = re.findall(r'\d+', captcha_text)
    num1 = int(numbers[0])
    num2 = int(numbers[1])

    # Вычисляем результат (скорее всего сумма, но может быть и другое действие)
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
    result_element = WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.ID, "result"))
    )
    answer = result_element.text

    print(f"Полученное число: {answer}")

finally:
    # Закрываем браузер
    driver.quit()