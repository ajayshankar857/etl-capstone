import smtplib
from email.message import EmailMessage
from pathlib import Path
from typing import Sequence, Optional


def send_email(
    smtp_user: Optional[str],
    smtp_pass: Optional[str],
    to_address: Optional[str],
    subject: str,
    body: str,
    attachments: Sequence[Path] = (),
) -> None:
    if not smtp_user or not smtp_pass or not to_address:
        raise ValueError("SMTP_USER, SMTP_PASS, and TO_ADDRESS must be set to send email.")

    message = EmailMessage()
    message["Subject"] = subject
    message["From"] = smtp_user
    message["To"] = to_address
    message.set_content("This email contains an HTML report.")
    message.add_alternative(body, subtype="html")

    for path in attachments:
        with open(path, "rb") as file:
            data = file.read()
            message.add_attachment(
                data,
                maintype="application",
                subtype="octet-stream",
                filename=path.name,
            )

    with smtplib.SMTP("smtp.gmail.com", 587) as smtp:
        smtp.starttls()
        smtp.login(smtp_user, smtp_pass)
        smtp.send_message(message)
