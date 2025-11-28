import requests

def get_news(ticker, api_key):
    url = "https://newsapi.org/v2/everything"
    params = {
        "q": ticker,
        "sortBy": "publishedAt",
        "language": "en",
        "pageSize": 3,
        "apiKey": api_key
    }
    response = requests.get(url, params=params).json()
    return [article["title"] for article in response.get("articles", [])]