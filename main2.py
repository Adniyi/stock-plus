# main.py
from utils.stock_data import get_stock_price,get_stock_price2
from utils.news_fetcher import get_news
from utils.ai_advisor import ai_advice_for_owned
from utils.ai_advisor_for_wishlist import ai_advice_for_watchlist
from utils.email_sender import send_weekly_report
import json
import os
from dotenv import load_dotenv

load_dotenv()

with open("stocks.json", "r") as f:
    data = json.load(f)

# Collect report sections
owned_lines = []
watchlist_lines = []

# --- Process Owned ---
for stock in data.get("owned", []):
    try:
        # price = get_stock_price(stock["ticker"], os.getenv("ALPHA_VANTAGE_API_KEY"))
        price = get_stock_price2(stock["ticker"], os.getenv("FINNHUB_API_KEY"))
        purchase_price = stock["purchase_price"]
        news = get_news(stock["ticker"], os.getenv("NEWSAPI_API_KEY"))
        advice = ai_advice_for_owned(stock, purchase_price, price, news)
        owned_lines.append(f"📈 {stock['ticker']}\n   ${stock['purchase_price']} → ${price}\n   💡 {advice}\n")
    except Exception as e:
        print(f"Error processing {stock['ticker']}: {e}")
        owned_lines.append(f"📉 {stock['ticker']} – Error: {str(e)}\n")

# --- Process Watchlist ---
for stock in data.get("watchlist", []):
    try:
        # price = get_stock_price(stock["ticker"], os.getenv("ALPHA_VANTAGE_API_KEY"))
        price = get_stock_price2(stock["ticker"], os.getenv("FINNHUB_API_KEY"))
        news = get_news(stock["ticker"], os.getenv("NEWSAPI_API_KEY"))
        advice = ai_advice_for_watchlist(stock, price, news)
        
        line = f"🔍 {stock['ticker']} (${price})"
        if "target_buy_price" in stock:
            target = float(stock["target_buy_price"])
            if price <= target * 1.05:
                line += " [🔔 Near Target!]"
        line += f"\n   💡 {advice}\n"
        watchlist_lines.append(line)
    except Exception as e:
        print(f"Error processing {stock['ticker']}: {e}")
        watchlist_lines.append(f"🔍 {stock['ticker']} – Error: {str(e)}\n")

# Join into sections
owned_text = "\n".join(owned_lines) if owned_lines else "No owned stocks."
watchlist_text = "\n".join(watchlist_lines) if watchlist_lines else "No stocks in watchlist."

# Send email
send_weekly_report(
    owned_section=owned_text,
    watchlist_section=watchlist_text,
    api_key=os.getenv("API_KEY"),  
    to_email=os.getenv("TO_EMAIL"),
    from_email=os.getenv("FROM_EMAIL")
)

# Write to Output file
with open("output/weekly_report.txt", "w", encoding="utf-8") as f:
    f.write(owned_text + "\n\n" + watchlist_text)