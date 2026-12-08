"""Devuelve el último cierre disponible con ticker, divisa y fecha."""
import re
from utils.consultas import extraer_empresa

COMPANY_TICKERS = {
    "microsoft": "MSFT", "microsoft corp": "MSFT", "apple": "AAPL",
    "apple inc": "AAPL", "google": "GOOGL", "alphabet": "GOOGL",
    "amazon": "AMZN", "tesla": "TSLA", "tesla motors": "TSLA",
    "meta": "META", "facebook": "META", "netflix": "NFLX", "nvidia": "NVDA",
}

def resolver_ticker(consulta):
    empresa = extraer_empresa(consulta)
    return COMPANY_TICKERS.get(empresa) or (empresa.upper() if re.fullmatch(r"[a-z0-9^][a-z0-9.^=-]{0,19}", empresa) else None)

def obtener_precio_accion(driver, user_input):
    ticker = resolver_ticker(user_input)
    if not ticker:
        return "Indica una empresa conocida o su ticker. Ejemplo: precio de Microsoft o acción WALMEX.MX."
    try:
        import yfinance as yf
        stock = yf.Ticker(ticker)
        datos = stock.history(period="5d", auto_adjust=False, raise_errors=True, timeout=15)
        if datos.empty or datos["Close"].dropna().empty:
            return f"No hay cotizaciones disponibles para {ticker}. Comprueba el ticker."
        cierres = datos["Close"].dropna()
        precio = float(cierres.iloc[-1])
        moneda = stock.history_metadata.get("currency") or stock.fast_info["currency"]
        if not moneda:
            return f"No se pudo confirmar la divisa de {ticker}."
        fecha = cierres.index[-1].strftime("%Y-%m-%d")
        return f"{ticker}: {precio:,.2f} {moneda}. Último cierre disponible: {fecha}. Fuente: Yahoo Finance (yfinance)."
    except ImportError:
        return "Falta instalar yfinance: python -m pip install -r requirements.txt"
    except Exception:
        return f"No se pudo consultar {ticker}. Revisa el símbolo, conexión o disponibilidad de Yahoo Finance."
