"""Clima con Selenium o HTTP. Nunca devuelve datos ficticios."""
import json
from urllib.parse import quote, urlencode
from urllib.request import Request, urlopen
from utils.consultas import extraer_ciudad

def obtener_clima(driver, user_input):
    ciudad = extraer_ciudad(user_input)
    if not ciudad:
        return "Indica una ciudad. Ejemplo: clima en Guadalajara."
    try:
        if driver is not None:
            from selenium.webdriver.common.by import By
            from selenium.webdriver.support.ui import WebDriverWait
            from selenium.webdriver.support import expected_conditions as EC
            driver.get("https://www.google.com/search?" + urlencode({"q": "clima actual en " + ciudad, "hl": "es"}))
            temp = WebDriverWait(driver, 15).until(EC.visibility_of_element_located((By.ID, "wob_tm"))).text
            lugar = driver.find_element(By.ID, "wob_loc").text
            unidad = driver.find_element(By.CSS_SELECTOR, "#wob_tci .wob_t").text
            return f"Clima en {lugar}: {temp}{unidad}. Fuente: Google."
        request = Request("https://wttr.in/" + quote(ciudad, safe="") + "?format=j1&lang=es", headers={"User-Agent": "ChatbotAcademico/1.0"})
        with urlopen(request, timeout=20) as response:
            datos = json.load(response)
        actual = datos["current_condition"][0]
        zona = datos["nearest_area"][0]
        lugar = zona["areaName"][0]["value"]
        pais = zona["country"][0]["value"]
        return f"Clima en {lugar}, {pais}: {actual['temp_C']} °C. Observación: {actual.get('localObsDateTime', 'no disponible')}. Fuente: wttr.in."
    except Exception:
        return f"No se pudo consultar el clima de {ciudad}. Revisa la conexión, ubicación o disponibilidad de la fuente."
