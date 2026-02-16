import smtplib
import os
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.mime.base import MIMEBase
from email import encoders

from config import SMTP_HOST, SMTP_PORT


def send_email(
    to_email: str,
    subject: str,
    body: str,
    attachment_path: str,
    from_email: str,
    password: str,
) -> dict:
    """
    Send an email via Gmail SMTP with a PDF resume attached.

    Returns: {"success": True/False, "message": "..."}
    """
    try:
        # Clean email addresses
        to_email = to_email.strip()
        from_email = from_email.strip()
        password = password.strip()

        # Create the email message
        msg = MIMEMultipart()
        msg["From"] = from_email
        msg["To"] = to_email
        msg["Subject"] = subject

        # Attach the email body
        msg.attach(MIMEText(body, "plain"))

        # Attach the resume PDF
        if attachment_path and os.path.exists(attachment_path):
            with open(attachment_path, "rb") as attachment:
                part = MIMEBase("application", "octet-stream")
                part.set_payload(attachment.read())

            encoders.encode_base64(part)
            filename = os.path.basename(attachment_path)
            part.add_header(
                "Content-Disposition",
                f"attachment; filename= {filename}",
            )
            msg.attach(part)
        else:
            return {
                "success": False,
                "message": f"Resume file not found at: {attachment_path}",
            }

        # Connect to SMTP server and send
        # local_hostname='localhost' fixes UnicodeError on systems with long hostnames
        with smtplib.SMTP(SMTP_HOST, SMTP_PORT, local_hostname="localhost") as server:
            server.starttls()
            server.login(from_email, password)
            server.sendmail(from_email, to_email, msg.as_string())

        return {
            "success": True,
            "message": f"Email sent successfully to {to_email}",
        }

    except smtplib.SMTPAuthenticationError:
        return {
            "success": False,
            "message": "SMTP authentication failed. Check your email and app password.",
        }
    except smtplib.SMTPException as e:
        return {
            "success": False,
            "message": f"SMTP error: {str(e)}",
        }
    except Exception as e:
        return {
            "success": False,
            "message": f"Unexpected error: {str(e)}",
        }
