import requests

def get_stock_price(ticker, api_key):
    url = f"https://www.alphavantage.co/query"
    params = {
        "function": "GLOBAL_QUOTE",
        "symbol": ticker,
        "apikey": api_key
    }
    response = requests.get(url, params=params).json()
    if "Global Quote" not in response:
        raise ValueError(f"No Global Quote in response: {response}")
    
    quote = response["Global Quote"]

    if "05. price" not in quote:
        raise ValueError(f"No price field in quote: {quote}")

    try:
        return float(quote["05. price"])
    except ValueError:
        raise ValueError(f"Invalid price value: {quote['05. price']}")
    # return response["Global Quote"]["05. price"]

def get_stock_price2(ticker, api_key):
    url = "https://finnhub.io/api/v1/quote"
    params = {
        "symbol": ticker,
        "token": api_key
    }
    response = requests.get(url, params=params).json()
    return response['c']
