# import openai
from google import genai
from google.genai import types
from typing import Final 
from dotenv import load_dotenv
import os
load_dotenv()

google_api_key = os.getenv("GEMINI_API_KEY")

client: Final = genai.Client(
    api_key=google_api_key
)
model: str = "gemini-2.5-flash"


def ai_advice_for_owned(ticker, purchase_price, current_price, news):
    """
    Generate focused AI advice for a stock already in the user's portfolio.
    """
    
    # 1. Build the Structured Prompt
    prompt = f"""
<INSTRUCTION>
You are a **decisive, high-stakes portfolio manager**. Your goal is to tell the user exactly what to do with their current position based ONLY on the data provided. 

**MANDATE:** Do not be vague. Do not say "it depends." You MUST choose one: **HOLD**, **SELL**, or **BUY MORE**. 
Avoid generic fluff about market volatility.
</INSTRUCTION>

<INPUT_DATA>
**TICKER:** {ticker}
**PURCHASE PRICE:** ${purchase_price:,.2f}
**CURRENT MARKET PRICE:** ${current_price:,.2f}
**PERFORMANCE:** {((current_price - purchase_price) / purchase_price) * 100:+.2f}% since purchase.

**RECENT HEADLINES:**
{chr(10).join(f"- {headline}" for headline in news[:2])}
</INPUT_DATA>

<ANALYSIS_STEPS>
1. **Profit/Loss Assessment:** Compare current price to purchase price. Determine if the user is "up" or "down."
2. **Sentiment Check:** Compare the news headlines to the investment's current performance. Is the news sustaining the gain or accelerating the loss?
3. **Action Choice:** Decide if the user should take profits (**SELL**), double down on a winner or discount (**BUY MORE**), or stay the course (**HOLD**).
</ANALYSIS_STEPS>

<FINAL_OUTPUT_REQUIREMENTS>
1. **START** with the decision in **bold**: [**HOLD** | **SELL** | **BUY MORE**].
2. Provide a **1-2 sentence justification** linking the performance percentage and the headlines.
3. **END** with the required disclaimer: "This is not financial advice."
4. **TOTAL LENGTH:** Strictly 3 sentences maximum.
</FINAL_OUTPUT_REQUIREMENTS>
"""

    # 2. Set the configuration (ensure temperature is high enough for 'thought' but low enough for logic)
    config = types.GenerateContentConfig(
        temperature=0.7,
        # max_output_tokens=200
    )

    try:
        response = client.models.generate_content(
            model=model,
            contents=prompt,
            config=config
        )
        return response.text.strip() if response.text is not None else "⚠️ AI error"
    except Exception as e:
        return f"⚠️ AI error: {str(e)}"

# --- Example Usage ---
ticker = "AAPL"
buy_at = 150.00
now_at = 190.00
headlines = [
    "Apple announces new AI features for upcoming iPhone",
    "Supply chain concerns ease in the Asian market"
]

# print(ai_advice_for_owned(ticker, buy_at, now_at, headlines))