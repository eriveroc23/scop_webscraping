import csv
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
#from selenium.webdriver.common.keys import Keys
from webdriver_manager.chrome import ChromeDriverManager

def get_driver():
    #Set options to make browsing easier
    options = webdriver.ChromeOptions()
    options.add_argument("--disable-infobars")
    options.add_argument("--start-maximized")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--no-sandbox")
    options.add_experimental_option("excludeSwitches", ["enable-automation"])
    options.add_argument("disable-blink-features=AutomationControlled")

    # Usa webdriver-manager para gestionar el chromedriver
    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service, options=options)
    return driver

def login():
    driver = get_driver()
    driver.get("https://nl.scopweb.mx/")

    username_field = driver.find_element(By.ID, "email")
    password_field = driver.find_element(By.ID, "password")

    username_field.send_keys("luisolivares")
    password_field.send_keys("olivares")

    login_button = driver.find_element(By.XPATH, '//*[@id="content"]/div[1]/div/div/div[2]/form/table/tbody/tr[3]/td[2]/button')
    login_button.click()

    driver.get("https://nl.scopweb.mx/panelPro/458")
    element = driver.find_element(By.CSS_SELECTOR, ".col-xs-4.fondoGris01.celda04")
    value = element.text

    # Guardar el valor en un archivo CSV
    with open('output.csv', mode='w', newline='', encoding='utf-8') as file:
        writer = csv.writer(file)
        writer.writerow(['Value'])
        writer.writerow([value])

    print(value)
    driver.quit()

login()