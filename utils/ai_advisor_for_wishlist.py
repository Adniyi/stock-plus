# import openai
from google import genai
from google.genai import types
from dotenv import load_dotenv
import os
load_dotenv()

google_api_key = os.getenv("GEMINI_API_KEY")

client = genai.Client(
    api_key=google_api_key
)
model = "gemini-2.5-flash"

config = types.GenerateContentConfig(
    # max_output_tokens=1024,
    temperature=0.7
)

def prompt():
    """
    You are a careful investment advisor.
I'm watching {ticker} because: "{reason}".
Current price: ${current_price}
Target buy price: ${target_buy_price} (if provided)

Recent headlines:
- {headline_1}
- {headline_2}

Should I consider buying now, wait for a dip, or avoid it? 
Keep it under 3 sentences. Be cautious. Not financial advice.
    """




# def ai_advice_for_watchlist(stock, current_price, news_headlines):
#     """
#     Generate AI advice for a stock on your watchlist.
    
#     Args:
#         stock (dict): e.g., {"ticker": "NVDA", "reason": "AI growth", "target_buy_price": 800}
#         current_price (float): Current market price
#         news_headlines (list): Top 2–3 recent headlines
    
#     Returns:
#         str: AI-generated advice (e.g., "Consider waiting for a dip...")
#     """
#     ticker = stock["ticker"]
#     reason = stock.get("reason", "No reason given")
#     target_price = stock.get("target_buy_price")

#     # Build dynamic prompt
#     prompt = f"""
# You are a calm, experienced financial advisor.
# I'm watching {ticker} because: "{reason}".
# Current price: ${current_price:,.2f}

# Recent headlines:
# """
#     for headline in news_headlines[:2]:
#         prompt += f"- {headline}\n"

#     if target_price:
#         prompt += f"\nMy target buy price is ${float(target_price):,.2f}. "
#         prompt += "Am I near a good entry point?"
#     else:
#         prompt += "\nShould I consider buying now, wait for a dip, or avoid it?"

#     prompt += """
# Give a short answer in 2–3 sentences.
# Just give me the advice and don't worry about things like the current market and don't bore me with other details.
# Be cautious and remind me this isn't financial advice.
# """

#     try:
#         response = client.models.generate_content(
#         model=model,
#         contents=prompt,
#         config=config # Pass the configuration object here
#      )
#         # print(response)
#         return response.text
#         # response = openai.ChatCompletion.create(
#         #     model="gpt-3.5-turbo",
#         #     messages=[
#         #         {"role": "user", "content": prompt}
#         #     ],
#         #     max_tokens=150,
#         #     temperature=0.7
#         # )
#         # return response.choices[0].message.content.strip()
#     except Exception as e:
#         return f"⚠️ AI error: {str(e)}"
    

def ai_advice_for_watchlist(stock, current_price, news_headlines):
    ticker = stock["ticker"]
    reason = stock.get("reason", "No reason given")
    target_price = stock.get("target_buy_price")
    
    # 1. Start with the strong, mandated role and constraints
    prompt = f"""
<INSTRUCTION>
You are a **highly focused, cautious, experienced, and decisive quantitative analyst**. Your sole goal is to synthesize the provided data and give the user an **unambiguous recommendation** in the final summary. You must focus ONLY on the numbers and news provided.

**MANDATE:** Do not give generic risk warnings until the very last sentence. Do not mention that market timing is hard. Do not deflect the decision. You must choose one of the three options: **BUY NOW**, **WAIT FOR DIP**, or **AVOID**.
</INSTRUCTION>

<INPUT_DATA>
**TICKER:** {ticker}
**INVESTMENT THESIS (Reason for watching):** "{reason}"
**CURRENT MARKET PRICE:** ${current_price:,.2f}
"""

    if target_price:
        prompt += f"**TARGET BUY PRICE:** ${float(target_price):,.2f}\n"
    
    prompt += "\n**RECENT HEADLINES (Context):**\n"
    for headline in news_headlines[:2]:
        prompt += f"- {headline}\n"

    # 2. Add the Chain-of-Thought (CoT) step
    prompt += """
</INPUT_DATA>

<ANALYSIS_STEPS>
1. **Analyze Price vs. Target:** Compare the Current Price to the Target Buy Price (if provided). If no Target is provided, skip this step.
2. **Analyze Sentiment:** Determine the current sentiment implied by the "Reason for watching" and the "Recent headlines" (Is the news positive, negative, or neutral?).
3. **Formulate Recommendation:** Synthesize Step 1 and Step 2 to decide which is the most logical action based *only* on the provided data points.

</ANALYSIS_STEPS>

<FINAL_OUTPUT_REQUIREMENTS>
1. **START** the final output with a **bolded decision:** [**BUY NOW** | **WAIT FOR DIP** | **AVOID**].
2. Provide **brief justification** (1-2 sentences) linking the decision directly to the provided data (e.g., "The strong headlines and core thesis support immediate action," or "The current price is significantly above your target, suggesting patience.").
3. **END** the response with the required disclaimer: "Remember, this is not financial advice."
4. **TOTAL LENGTH:** Strictly 3 sentences maximum.
</FINAL_OUTPUT_REQUIREMENTS>
"""
    # The rest of your try/except block remains the same
    try:
        response = client.models.generate_content(
            model=model,
            contents=prompt,
            config=config # Pass the configuration object here
        )
        return response.text
    except Exception as e:
        return f"⚠️ AI error: {str(e)}"

