import tweepy
from openai import OpenAI

client = OpenAI()

def handle_tweet(text):
    # 1. Topic detection
    topic = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": f"Classify the topic of: {text}"}]
    ).choices[0].message['content']
    
    if "crypto" in topic.lower():
        
        # 2. Sentiment analysis
        sentiment = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[{"role": "user", "content": f"Sentiment of: {text}"}]
        ).choices[0].message['content']

        # 3. Impact report
        report = client.chat.completions.create(
            model="gpt-4o",
            messages=[{
                "role": "user",
                "content": f"Analyze this tweet in detail:\n{text}\nInclude meaning, impact, risks."
            }]
        ).choices[0].message['content']
        
        send_notification(report)
