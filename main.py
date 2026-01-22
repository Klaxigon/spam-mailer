import smtplib
import ssl
from email.message import EmailMessage
import time

sender_email = ""
receiver_email = ""
password = ""

context = ssl.create_default_context()

for i in range(100):
    msg = EmailMessage()
    msg["Subject"] = "Lorem ipsum"
    msg["From"] = sender_email
    msg["To"] = receiver_email

    msg.set_content(
"""
Lorem ipsum dolor sit amet, consectetur adipiscing elit  …

"""
    )

    with smtplib.SMTP_SSL("smtp.gmail.com", 465, context=context) as server:
        server.login(sender_email, password)
        server.send_message(msg)

    print(f"Mail {i+1} gesendet")
    time.sleep(0)
