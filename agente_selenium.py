"""Versión con navegador en segundo plano y cierre garantizado."""
from main import chatbot

def crear_driver(headless=True):
    from selenium import webdriver
    from selenium.webdriver.chrome.options import Options
    options = Options()
    if headless:
        options.add_argument("--headless")
    options.add_argument("--window-size=1366,768")
    driver = webdriver.Chrome(options=options)
    driver.set_page_load_timeout(30)
    return driver

if __name__ == "__main__":
    navegador = crear_driver()
    try:
        chatbot(navegador)
    finally:
        navegador.quit()
