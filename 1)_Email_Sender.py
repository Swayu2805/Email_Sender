from dotenv import load_dotenv
import os
from email.message import EmailMessage
import ssl
import smtplib

# ✅ Load .env file
load_dotenv()

# ✅ Sender details
email_sender = 'swayampc2805@gmail.com'
email_password = os.getenv("EMAIL_PASS")  # Read from .env
email_receiver = 'swayamcmule2805@gmail.com'

# ✅ Email content
subject = "I Am Swayam Chandrashekhar Mule"
body = """I am In MIET Bhandara BTech Computer Engineering"""

# ✅ Create email
em = EmailMessage()
em['From'] = email_sender
em['To'] = email_receiver
em['Subject'] = subject
em.set_content(body)

# ✅ Secure connection
context = ssl.create_default_context()

with smtplib.SMTP_SSL('smtp.gmail.com', 465, context=context) as smtp:
    smtp.login(email_sender, email_password)
    smtp.sendmail(email_sender, email_receiver, em.as_string())
