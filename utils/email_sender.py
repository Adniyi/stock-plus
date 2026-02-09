# import sendgrid
# from sendgrid.helpers.mail import Mail
# from sendgrid import SendGridAPIClient

# # Send Grimd Eail function
# def send_email(report, api_key):
#     sg = sendgrid.SendGridAPIClient(api_key)
#     message = Mail(
#         from_email="your_email@gmail.com",
#         to_emails="your_email@gmail.com",
#         subject="📊 Your Weekly Stock Check-in",
#         plain_text_content=report
#     )
#     sg.send(message)






# def send_weekly_report(owned_section, watchlist_section, api_key, to_email, from_email) -> bool:
#     """
#     Send a formatted weekly report via email.
#     """
#     subject = "📊 Your Weekly Stock Pulse – Insights & Watchlist Update"

#     # Plain-text email body
# #     body = f"""
# # Hello,

# # Here’s your weekly stock summary ({get_current_date()}):

# # {'='*50}
# # 💼 OWNED STOCKS
# # {'='*50}
# # {owned_section.strip()}

# # {'='*50}
# # 👀 WATCHLIST ALERTS
# # {'='*50}
# # {watchlist_section.strip()}

# # Stay informed. Stay patient.
# # — Stock Pulse 🤖
# # (Reminder: This is not financial advice.)

# # Happy investing!
# #     """.strip()

# body = f"""
# <!DOCTYPE html>
# <html>
# <head>
#   <meta charset="UTF-8" />
#   <title>Daily Stock Report</title>
# </head>
# <body style="margin:0; padding:0; background:#f5f7fa; font-family: Arial, Helvetica, sans-serif;">
#   <table width="100%" cellpadding="0" cellspacing="0">
#     <tr>
#       <td align="center">
#         <table width="600" cellpadding="0" cellspacing="0" style="background:#ffffff; margin:20px 0; border-radius:8px; overflow:hidden;">
          
#           <!-- Header -->
#           <tr>
#             <td style="padding:24px; background:#111827; color:#ffffff;">
#               <h1 style="margin:0; font-size:22px;">📊 Daily Stock Check-In</h1>
#               <p style="margin:6px 0 0; color:#9ca3af; font-size:14px;">
#                 June 9, 2025
#               </p>
#             </td>
#           </tr>

#           <!-- Owned Stocks -->
#           <tr>
#             <td style="padding:24px;">
#               <h2 style="margin:0 0 12px; font-size:18px;">💼 Owned Stocks</h2>

#               <!-- Stock Row -->
#               <div style="margin-bottom:16px; padding-bottom:16px; border-bottom:1px solid #e5e7eb;">
#                 <strong style="font-size:16px;">$TSLA</strong>
#                 <p style="margin:6px 0; font-size:14px;">
#                   $220.00 → <strong>$213.50</strong> <span style="color:#dc2626;">(-3.0%)</span>
#                 </p>
#                 <p style="margin:0; font-size:14px; color:#374151;">
#                   TSLA dipped slightly amid mixed sentiment on Cybertruck production. No major red flags yet—monitor next earnings.
#                 </p>
#               </div>

#             </td>
#           </tr>

#           <!-- Watchlist -->
#           <tr>
#             <td style="padding:24px; background:#f9fafb;">
#               <h2 style="margin:0 0 12px; font-size:18px;">👀 Watchlist Alerts</h2>

#               <div style="margin-bottom:12px;">
#                 <strong style="font-size:16px;">$NVDA</strong>
#                 <p style="margin:6px 0; font-size:14px;">
#                   Current: <strong>$840.50</strong> | Target: $800
#                 </p>
#                 <p style="margin:0; font-size:14px; color:#374151;">
#                   Trading above your target. Strong AI momentum but valuation looks stretched—waiting for pullback may be wise.
#                 </p>
#               </div>
#             </td>
#           </tr>

#           <!-- Footer -->
#           <tr>
#             <td style="padding:16px; text-align:center; font-size:12px; color:#6b7280;">
#               <p style="margin:0;">— Stock Pulse 🤖</p>
#               <p style="margin:6px 0 0;">
#                 This report is for informational purposes only and is not financial advice.
#               </p>
#             </td>
#           </tr>

#         </table>
#       </td>
#     </tr>
#   </table>
# </body>
# </html>
# """

#     message = Mail(
#         from_email=from_email,
#         to_emails=to_email,
#         subject=subject,
#         plain_text_content=body
#     )

#     try:
#         sg = SendGridAPIClient(api_key)
#         response = sg.send(message)
#         print(f"✅ Email sent! Status: {response.status_code}")
#         return True
#     except Exception as e:
#         print(f"❌ Failed to send email: {str(e)}")
#         return False


import requests


# def send_weekly_report(
#     owned_section,
#     watchlist_section,
#     api_key,
#     to_email,
#     from_email
# ) -> bool:
#     subject = "📊 Your Daily Stock Pulse – Insights & Watchlist Update"

#     html_content = f"""
# <!DOCTYPE html>
# <html>
# <head>
#   <meta charset="UTF-8" />
#   <title>Daily Stock Report</title>
# </head>
# <body style="margin:0; padding:0; background:#f5f7fa; font-family: Arial, Helvetica, sans-serif;">
#   <table width="100%" cellpadding="0" cellspacing="0">
#     <!-- same HTML you already have -->
#     <tr>
#       <td align="center">
#         <table width="600" cellpadding="0" cellspacing="0" style="background:#ffffff;">
#           <tr>
#             <td style="padding:24px; background:#111827; color:#ffffff;">
#               <h1>📊 Daily Stock Check-In</h1>
#             </td>
#           </tr>

#           <tr>
#             <td style="padding:24px;">
#               <h2>💼 Owned Stocks</h2>
#               {owned_section}
#             </td>
#           </tr>

#           <tr>
#             <td style="padding:24px; background:#f9fafb;">
#               <h2>👀 Watchlist Alerts</h2>
#               {watchlist_section}
#             </td>
#           </tr>
#         </table>
#       </td>
#     </tr>
#   </table>
# </body>
# </html>
# """

#     payload = {
#         "sender": {
#             "email": from_email,
#             "name": "Stock Pulse"
#         },
#         "to": [
#             {"email": to_email}
#         ],
#         "subject": subject,
#         "htmlContent": html_content
#     }

#     headers = {
#         "accept": "application/json",
#         "api-key": api_key,
#         "content-type": "application/json"
#     }

#     try:
#         response = requests.post(
#             "https://api.brevo.com/v3/smtp/email",
#             json=payload,
#             headers=headers,
#             timeout=10
#         )

#         if response.status_code == 201:
#             print("✅ Email sent via Brevo API!")
#             return True
#         else:
#             print("❌ Brevo error:", response.status_code, response.text)
#             return False

#     except Exception as e:
#         print(f"❌ Failed to send email: {e}")
#         return False



import smtplib
from email.message import EmailMessage


def send_weekly_report(
    owned_section,
    watchlist_section,
    api_key,      # reused as SMTP password (or app password)
    to_email,
    from_email
) -> bool:
    subject = "📊 Your Daily Stock Pulse – Insights & Watchlist Update"

    html_content = f"""
<!DOCTYPE html>
<html>
<head>
  <meta charset="UTF-8" />
  <title>Daily Stock Report</title>
</head>
<body style="margin:0; padding:0; background:#f5f7fa; font-family: Arial, Helvetica, sans-serif;">
  <table width="100%" cellpadding="0" cellspacing="0">
    <tr>
      <td align="center">
        <table width="600" cellpadding="0" cellspacing="0" style="background:#ffffff;">
          <tr>
            <td style="padding:24px; background:#111827; color:#ffffff;">
              <h1>📊 Daily Stock Check-In</h1>
            </td>
          </tr>

          <tr>
            <td style="padding:24px;">
              <h2>💼 Owned Stocks</h2>
              {owned_section}
            </td>
          </tr>

          <tr>
            <td style="padding:24px; background:#f9fafb;">
              <h2>👀 Watchlist Alerts</h2>
              {watchlist_section}
            </td>
          </tr>
        </table>
      </td>
    </tr>
  </table>
</body>
</html>
"""

    try:
        msg = EmailMessage()
        msg["Subject"] = subject
        msg["From"] = from_email
        msg["To"] = to_email

        msg.set_content(
            "Your email client does not support HTML emails. "
            "Please view this report in an HTML-compatible client."
        )
        msg.add_alternative(html_content, subtype="html")

        # 🔧 SMTP CONFIG — adjust for your provider
        SMTP_HOST = "smtp.gmail.com"
        SMTP_PORT = 587
        SMTP_USERNAME = from_email
        SMTP_PASSWORD = api_key  # app password recommended

        with smtplib.SMTP(SMTP_HOST, SMTP_PORT) as server:
            server.starttls()
            server.login(SMTP_USERNAME, SMTP_PASSWORD)
            server.send_message(msg)

        print("✅ Email sent via SMTP!")
        return True

    except Exception as e:
        print(f"❌ Failed to send email: {e}")
        return False



# Helper
def get_current_date():
    from datetime import datetime
    return datetime.now().strftime("%B %d, %Y")