import sendgrid
from sendgrid.helpers.mail import Mail
from sendgrid import SendGridAPIClient

def send_email(report, api_key):
    sg = sendgrid.SendGridAPIClient(api_key)
    message = Mail(
        from_email="your_email@gmail.com",
        to_emails="your_email@gmail.com",
        subject="📊 Your Weekly Stock Check-in",
        plain_text_content=report
    )
    sg.send(message)






def send_weekly_report(owned_section, watchlist_section, api_key, to_email, from_email):
    """
    Send a formatted weekly report via email.
    """
    subject = "📊 Your Weekly Stock Pulse – Insights & Watchlist Update"

    # Plain-text email body
    body = f"""
Hello,

Here’s your weekly stock summary ({get_current_date()}):

{'='*50}
💼 OWNED STOCKS
{'='*50}
{owned_section.strip()}

{'='*50}
👀 WATCHLIST ALERTS
{'='*50}
{watchlist_section.strip()}

Stay informed. Stay patient.
— Stock Pulse 🤖
(Reminder: This is not financial advice.)

Happy investing!
    """.strip()

    message = Mail(
        from_email=from_email,
        to_emails=to_email,
        subject=subject,
        plain_text_content=body
    )

    try:
        sg = SendGridAPIClient(api_key)
        response = sg.send(message)
        print(f"✅ Email sent! Status: {response.status_code}")
        return True
    except Exception as e:
        print(f"❌ Failed to send email: {str(e)}")
        return False

# Helper
def get_current_date():
    from datetime import datetime
    return datetime.now().strftime("%B %d, %Y")