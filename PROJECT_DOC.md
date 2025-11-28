# Stock Pulse – Your Personal Weekly Stock Assistant

> _A simple, private, AI-powered tool that sends you a weekly digest of what to do with your stocks — no finance degree required._

---

## 1. Project Overview

### Goal

Build a **personal-use automation tool** that:

- Checks your stock portfolio weekly
- Gathers recent news and current prices
- Uses AI to generate plain-english advice (Hold/Sell/Buy More?)
- Sends you a clean summary via email
- Suggests new potential stocks based on your budget

This is **not** a trading bot — it’s an intelligent assistant to help you stay informed without spending hours analyzing the market.

---

## 2. Core Features (MVP Scope)

| Feature                      | Description                                                   | Status   |
| ---------------------------- | ------------------------------------------------------------- | -------- |
| ✅ Portfolio Tracking        | Store list of stocks you own (ticker, shares, purchase price) | Planned  |
| ✅ Current Price Fetch       | Get real-time price using a free API                          | Planned  |
| ✅ News Aggregation          | Pull headlines related to your stocks                         | Planned  |
| ✅ AI-Powered Summary        | Generate Hold/Sell/Buy advice using LLM                       | Planned  |
| ✅ Weekly Email Digest       | Send report to your inbox automatically                       | Planned  |
| ⬜ Future: Stock Suggestions | Recommend new stocks based on budget & risk                   | Post-MVP |

---

## 3. Tech Stack (Simple & Personal)

| Component    | Technology                                                                                    |
| ------------ | --------------------------------------------------------------------------------------------- |
| Language     | Python 3                                                                                      |
| APIs         | Alpha Vantage (stock data), NewsAPI.org (headlines), OpenAI (GPT-3.5-turbo), SendGrid (email) |
| Data Storage | `portfolio.json` (file-based) → later SQLite or Google Sheets                                 |
| Automation   | `cron` (local) or GitHub Actions (cloud)                                                      |
| Hosting      | None (personal use only)                                                                      |
| AI Model     | OpenAI GPT-3.5-turbo (cost: ~$0.01 per run)                                                   |

---

## 4. File Structure

```markdown
stock-pulse/
│
├── main.py # Main script that runs weekly
├── config.py # API keys and settings
├── portfolio.json # Your stock list
├── utils/
│ ├── stock_data.py # Get current prices
│ ├── news_fetcher.py # Get headlines
│ ├── ai_advisor.py # Generate advice
│ └── email_sender.py # Send report
│
├── output/
│ └── weekly_report.txt # Generated report (temporary)
│
└── README.md # Project notes
```

---

## 5. Data Inputs

### User Input (`portfolio.json`)

```json
[
  {
    "ticker": "AAPL",
    "shares": 10,
    "purchase_price": 175.0,
    "date_bought": "2025-01-15"
  }
]
```

### Configuration (`config.py`)

```python
ALPHA_VANTAGE_API_KEY = "your_av_key"
NEWSAPI_API_KEY = "your_news_key"
OPENAI_API_KEY = "your_openai_key"
SENDGRID_API_KEY = "your_sendgrid_key"
FROM_EMAIL = "you@gmail.com"
TO_EMAIL = "you@gmail.com"
CURRENT_BUDGET = 500  # Optional for future suggestions
RISK_PROFILE = "moderate"  # conservative / moderate / aggressive
```

---

## 6. Workflow (Weekly)

1. **Read** `portfolio.json`
2. For each stock:
   - ✅ Fetch current price (Alpha Vantage)
   - ✅ Fetch top 2–3 news headlines (NewsAPI)
   - ✅ Send data to AI → get “Hold/Sell?” advice
3. **Compile** all advice into a text report
4. **Send** report via email (SendGrid)
5. **Run** every Sunday at 8:00 AM (automated)

---

## 7. AI Prompt Template

```
You are a calm, experienced financial advisor.
I bought {ticker} at ${purchase_price}. Today it's ${current_price}.
Recent headlines:
- {headline_1}
- {headline_2}

Should I HOLD, SELL, or BUY MORE? Keep it under 3 sentences.
Be cautious and remind me this isn't financial advice.
```

**Example Output:**

> You're up about 8% on AAPL. Recent news highlights strong AI integration plans, though China sales show some pressure. Consider holding unless you need liquidity. This is not financial advice.

---

## 8. Sample Email Output

```
📊 Your Weekly Stock Check-in – June 9, 2025

📈 $AAPL
$175.00 → $189.42 (+8.2%)
💡 You're up about 8% on AAPL. Recent news highlights strong AI integration plans... Consider holding. Not financial advice.

📈 $TSLA
$220.00 → $213.50 (-3.0%)
💡 TSLA dipped slightly amid mixed sentiment on Cybertruck production. No major red flags yet—monitor next earnings. Not financial advice.

🔍 New Ideas for $500 Budget (Moderate Risk):
- $NVDA: Strong momentum in AI chips, still growing.
- $MSFT: Steady performer with cloud strength.

Stay consistent. No panic. Just progress.
— Stock Pulse 🤖
```

---

## 9. Development Roadmap

### Phase 1: MVP (Week 1–2)

- [ ] Set up accounts (APIs)
- [ ] Build `portfolio.json`
- [ ] Implement price + news fetchers
- [ ] Connect to OpenAI
- [ ] Send test email
- [ ] Run full script manually

### Phase 2: Automation (Week 3)

- [ ] Schedule with `cron` or GitHub Actions
- [ ] Add error logging
- [ ] Save reports by date

### Phase 3: Polish (Week 4+)

- [ ] Improve formatting (Markdown or HTML email)
- [ ] Add gain/loss calculator
- [ ] Add basic stock suggestions
- [ ] Optional: Web UI (Flask)

---

## 10. Privacy & Safety

- ✅ No public hosting
- ✅ No brokerage connections (manual input only)
- ✅ All data stays local
- ⚠️ Remind yourself: **AI advice ≠ financial advice**
- 🔐 Store API keys securely (use `.env` later if needed)

---

## 11. Cost Estimate (Monthly)

| Service          | Cost                           |
| ---------------- | ------------------------------ |
| Alpha Vantage    | Free                           |
| NewsAPI          | Free (up to 100 requests/day)  |
| OpenAI (GPT-3.5) | ~$0.50/month (10 runs × $0.05) |
| SendGrid         | Free (100 emails/month)        |
| **Total**        | **~$0.50/month**               |

---

## 12. Resources & Links

| Tool            | URL                                |
| --------------- | ---------------------------------- |
| Alpha Vantage   | https://www.alphavantage.co        |
| NewsAPI         | https://newsapi.org                |
| OpenAI API      | https://platform.openai.com        |
| SendGrid        | https://sendgrid.com               |
| Python Requests | https://requests.readthedocs.io    |
| GitHub Actions  | https://docs.github.com/en/actions |

---

## 13. Next Steps (Your To-Do List)

1. ✅ Sign up for all 4 services and save your API keys
2. ✅ Create the folder structure
3. ✅ Write `portfolio.json` with 1–2 stocks
4. ✅ Write one function at a time (test each!)
5. ✅ Run the full flow manually
6. ✅ Automate with cron or GitHub Actions
7. ✅ Celebrate when you get your first email! 🎉

---

## 14. Support & Help

Whenever you get stuck:

- Paste error messages
- Say which step you’re on
- Ask: _“Can you write this function for me?”_ or _“Help me debug”_

I’ll be here to help you build, fix, and improve.

---

# Final Note

You don’t need to be a trader to build something smart.  
You just need curiosity, code, and consistency.

**Stock Pulse** will grow with you — starting as a simple script, becoming your trusted weekly co-pilot.

Let’s make it real. One line at a time.

— _Your AI Partner in Building_ 💻✨

✅ **Done!** Now save this:

### How to Save:

1. Open a text editor (VS Code, Notepad, TextEdit, etc.)
2. Paste the entire content above
3. Save as: `stock-pulse-project.md`
4. Choose "All Files" if on Windows, and set extension to `.md`

---

### 📄 Step 2: Convert to PDF (Easy Methods)

Here are **three easy ways** to turn the `.md` file into a clean PDF:

---

#### ✅ Option 1: Use **GitHub** (Free & Instant)

1. Go to [https://gist.github.com](https://gist.github.com)
2. Paste your Markdown content
3. Click “Create secret gist” (or public)
4. View it → Print → Save as PDF

> GitHub renders Markdown beautifully.

---

#### ✅ Option 2: Use **Typora** (Free for Basic Use)

- Download Typora: https://typora.io
- Open your `.md` file
- File → Export → PDF

> Super clean formatting, great for docs.

---

#### ✅ Option 3: Use **Google Docs**

1. Copy the Markdown text
2. Paste into a new Google Doc
3. Use **Add-ons → Markdown to Docs** (install add-on first)
4. Format → File → Download → PDF

---

#### ✅ Option 4: Use **Pandoc** (For Coders)

If you have Python/pip:

```bash
pip install pandoc
pandoc stock-pulse-project.md -o stock-pulse-project.pdf
```

---

### 📎 Want Me to Host the Files?

If you'd like, I can:

- Help you upload the Markdown to GitHub
- Or generate a downloadable link using a temporary service

Just let me know!

---

🎉 **You now have:**

- A professional **project plan**
- A ready-to-save **`.md` file**
- Simple steps to create a **PDF**

Now go build **Stock Pulse** — your personal AI stock co-pilot. And whenever you're ready to write the first function or hit a bug, just say:

👉 _“Let’s write the price fetcher.”_  
or  
👉 _“I got an error in the news API.”_

I’ve got your back. 💪🚀

```text
The desired output
""""
**WAIT FOR DIP**
The current market price of $840.50 is above your specified target buy price of $800.00, despite strong Q1 earnings and positive analyst sentiment. Adhere to your target. Remember, this is not financial advice.
""""

```
