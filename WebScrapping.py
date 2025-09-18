from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.chrome.options import Options
import time

# Configurar opções do Chrome
chrome_options = Options()
chrome_options.add_argument("--no-sandbox")
chrome_options.add_argument("--disable-dev-shm-usage")
chrome_options.add_argument("--disable-gpu")
chrome_options.add_argument("--remote-debugging-port=9222")

# Inicializar navegador Chrome
driver = webdriver.Chrome(options=chrome_options)

try:
    # Acessar site de login
    driver.get("https://the-internet.herokuapp.com/login")
    time.sleep(2)

    # Inserir credenciais
    driver.find_element(By.ID, "username").send_keys("tomsmith")
    driver.find_element(By.ID, "password").send_keys("SuperSecretPassword!" + Keys.RETURN)

    time.sleep(2)

    # Obter resposta do sistema
    message = driver.find_element(By.ID, "flash").text.strip()

    # Registrar resultado
    with open("login.log", "a", encoding="utf-8") as log_file:
        log_file.write(message + "\n")

    print("Mensagem capturada e salva no log:", message)

finally:
    driver.quit()
    