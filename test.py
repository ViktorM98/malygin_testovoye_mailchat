from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.common.action_chains import ActionChains
from webdriver_manager.chrome import ChromeDriverManager
from selenium.common.exceptions import NoSuchElementException
import time


service = ChromeService(executable_path="chromedriver.exe")
driver = webdriver.Chrome(service=service)
driver.maximize_window()
action = ActionChains(driver)


# 1. Переход на страницу авторизации
driver.get("https://auth.lenzaos.com")

# Ожидание загрузки страницы
WebDriverWait(driver, 10).until(
    EC.visibility_of_element_located((By.CSS_SELECTOR, ".wrapper-web"))
)
print("Страница авторизации успешно загружена")


language_button = driver.find_element(By.CSS_SELECTOR, "button")
language_button.click()
WebDriverWait(driver, 10).until(
    EC.visibility_of_element_located((By.CSS_SELECTOR, '.context-menu.context-menu--modal.deep-0.a-b'))
)

dropdownlist = driver.find_elements(
    By.CSS_SELECTOR, '.context-menu__list .context-menu__option.list-item.list-item--sm.no-select')

action.move_to_element(language_button).click().perform()

for language in range(len(dropdownlist)):
    # Нажимаем на кнопку выбора языков
    action.move_to_element(language_button).click().perform()

    element = driver.find_element(
    By.CSS_SELECTOR, f'.context-menu__option:nth-of-type({language + 1})')
    action.move_to_element(element).click().perform()
    element = WebDriverWait(driver, 10).until(
    EC.element_to_be_clickable((By.CSS_SELECTOR, "button"))
    )
    

# Возвращаем исходный язык
action.move_to_element(language_button).click().perform()
element = driver.find_element(
    By.CSS_SELECTOR, f'.context-menu__option:nth-of-type(1)')
element.click()

# 2.Валидация поля
print("\nВалидация поля")
driver.find_element(By.CSS_SELECTOR, ".button-ui").click()

test_cases = [
    (".", "Пустое поле"),
    ("abc.com", "Отсутствует @"),
    ("abc@", "Отсутствие . в домене"),
    ("abs@test.com", "Корректный ввод")
    
]

for email, description in test_cases:
    WebDriverWait(driver, 5).until(
            EC.presence_of_element_located((By.CSS_SELECTOR, ".btn"))
    )
    email_field = driver.find_element(By.CSS_SELECTOR, "#email-input")
    submit_btn = driver.find_element(By.CSS_SELECTOR, '.btn')
    email_field.clear()

    # Вводим email
    print(f"Вставка {email}")
    email_field.send_keys(email)  

    submit_btn.click()
    if description != "Корректный ввод":
        try:
            error = WebDriverWait(driver, 2).until(
                EC.presence_of_element_located((By.CSS_SELECTOR, ".form-field__error"))
            )
            if error.is_displayed():
                print(f"тест {description} пройден")
            else:
                print("Ошибка не отобразилась")
        except NoSuchElementException:
            print("Ошибка не найдена")



# Проверка функционала возврата на предыдущий этап.

WebDriverWait(driver, 2).until(
                EC.presence_of_element_located((By.CSS_SELECTOR, ".btn_back"))
            )
btn_back = driver.find_element(By.CSS_SELECTOR, ".btn_back")
action.move_to_element(btn_back).click().perform()
email_field = driver.find_element(By.CSS_SELECTOR, "#email-input")
submit_btn = driver.find_element(By.CSS_SELECTOR, '.btn')

email_field.send_keys("abs@test.com")
submit_btn.click()


code_input = driver.find_elements(By.CSS_SELECTOR, "code-input")

# 3.Проверка ввода кода
test_case_input_code = [
([5,5,5,6,6,6], "Неверный код"),
([6,6,6,5,5,5], "Верный код")
]

for code, description in test_case_input_code:

    label_input = driver.find_elements(By.CSS_SELECTOR, ".code-input__field")

    for index, input in enumerate(label_input):
        input.send_keys(str(code[index]))
    if description != "Верный код":
        try:
            error = WebDriverWait(driver, 2).until(
                EC.presence_of_element_located((By.CSS_SELECTOR, ".cd_code__error"))
            )
            if error.is_displayed():
                print(f"Тест {description} пройден")
            else:
                print("Ошибка не отобразилась")
        except NoSuchElementException:
            print("Ошибка не найдена")

# 4. Проверка перехода на этап создания нового пространства
WebDriverWait(driver, 5).until(
                EC.presence_of_element_located((By.CSS_SELECTOR, ".list-item__icon-main-wrapper"))
            )
create_a_new_space = driver.find_element(By.CSS_SELECTOR, "ns_create_new_ws.ns_create_new_ws_web.list-item no-select, .list-item__icon-main-wrapper")
action.move_to_element(create_a_new_space).click().perform()
time.sleep(10)




