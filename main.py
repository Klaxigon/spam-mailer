import smtplib
import ssl
from email.message import EmailMessage
import time

sender_email = "vxjybudvshhybdjybusuhy@gmail.com"
receiver_email = "annecke@bbs1-md.de"
password = "aloyvvgejzmvysxx"

context = ssl.create_default_context()

for i in range(100):
    msg = EmailMessage()
    msg["Subject"] = "Systemmeldung"
    msg["From"] = sender_email
    msg["To"] = receiver_email

    msg.set_content(
"""Microsoft Windows

Eine unerwartete Ausnahme ist in der Anwendung aufgetreten.

Exception code: 0xc0000005

Automatisch per E-Mail versendet.
"""
    )

    with smtplib.SMTP_SSL("smtp.gmail.com", 465, context=context) as server:
        server.login(sender_email, password)
        server.send_message(msg)

    print(f"Mail {i+1} gesendet")
    time.sleep(0)  # Pause zwischen den Mails (kannst du auch auf 0 setzen)