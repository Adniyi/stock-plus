# import openai
from google import genai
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
    prompt = f"""
    You are a calm, experienced financial advisor.
    I bought {ticker} at ${purchase_price}. Today it's ${current_price}.
    Recent headlines:
    {chr(10).join(f"- {headline}" for headline in news[:2])}

    Should I HOLD, SELL, or BUY MORE? Keep it under 3 sentences.
    Be cautious and remind me this isn't financial advice.
    """
    
    response = client.models.generate_content(
        model= model,
        contents = prompt
    )
    return response.text
    # response = openai.ChatCompletion.create(
    #     model="gpt-3.5-turbo",
    #     messages=[{"role": "user", "content": prompt}]
    # )
    # return response.choices[0].message.content


def prompt_instruction() -> None:
    """
    You are a calm, experienced financial advisor.
I bought {ticker} at ${purchase_price}. Today it's ${current_price}.
Recent headlines:
- {headline_1}
- {headline_2}

Should I HOLD, SELL, or BUY MORE? Keep it under 3 sentences.
Be cautious and remind me this isn't financial advice.
    """



