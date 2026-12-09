import smtplib
from email.message import EmailMessage
import os
from dotenv import load_dotenv

load_dotenv()

def sendEmail(email_to:str,subject:str, body:str ):
    try:
        email_from=os.getenv("MAIL_USER")
        host=os.getenv("MAIL_HOST")
        port=int(os.getenv("MAIL_PORT", "587"))
        password_email=os.getenv("MAIL_PASSWORD")

        message = EmailMessage()
        message["From"] = email_from
        message["To"] = email_to
        message["Subject"] = subject
        message.set_content(body)
        
        with smtplib.SMTP(host, port) as server:
            server.starttls()
            server.login(email_from,password_email)
            server.send_message(message)
    except (smtplib.SMTPException, OSError ) as error:
        print(error)
        return False
    
    return True
        