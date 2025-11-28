import requests

def get_stock_price(ticker, api_key):
    url = f"https://www.alphavantage.co/query"
    params = {
        "function": "GLOBAL_QUOTE",
        "symbol": ticker,
        "apikey": api_key
    }
    response = requests.get(url, params=params).json()
    return response["Global Quote"]["05. price"]