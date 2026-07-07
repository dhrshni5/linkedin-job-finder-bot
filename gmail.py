"""Gmail email sending functionality."""

import smtplib
from email.message import EmailMessage


def send_email(
    gmail_email: str,
    gmail_app_password: str,
    subject: str,
    body: str,
) -> None:
    """Send an email using Gmail SMTP."""

    message = EmailMessage()

    message["From"] = gmail_email
    message["To"] = gmail_email
    message["Subject"] = subject

    message.set_content(body)

    with smtplib.SMTP_SSL("smtp.gmail.com", 465) as smtp:
        smtp.login(
            gmail_email,
            gmail_app_password,
        )

        smtp.send_message(message)
