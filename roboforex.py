import requests
import time

# === Конфигурация ===
API_KEY = "ВАШ_API_КЛЮЧ"
BASE_URL = "https://api.roboforex.com"
SYMBOL = "EURUSD"  # Валютная пара для отслеживания

def get_quote(symbol):
    """Получить актуальные котировки по выбранному инструменту"""
    headers = {"Authorization": f"Bearer {API_KEY}"}
    endpoint = f"{BASE_URL}/marketdata/{symbol}"
    response = requests.get(endpoint, headers=headers)
    if response.status_code == 200:
        data = response.json()
        return {
            "bid": data.get("bid"),
            "ask": data.get("ask"),
            "time": data.get("timestamp")
        }
    else:
        print("Ошибка запроса:", response.status_code, response.text)
        return None

def main():
    print(f"Подключение к API Roboforex для пары {SYMBOL}...\n")
    while True:
        quote = get_quote(SYMBOL)
        if quote:
            print(f"[{quote['time']}] BID: {quote['bid']} | ASK: {quote['ask']}")
        time.sleep(5)  # Обновление каждые 5 секунд

if __name__ == "__main__":
    main()