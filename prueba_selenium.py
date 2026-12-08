"""Navegación visible para observar Selenium en funcionamiento."""
from time import sleep
from agente_selenium import crear_driver

if __name__ == '__main__':
    driver = crear_driver(headless=False)
    try:
        for url in ('https://www.google.com', 'https://hybridge.education', 'https://openai.com'):
            driver.get(url)
            print('Página visitada:', driver.current_url)
            sleep(2)
    finally:
        driver.quit()
