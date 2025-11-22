import smtplib
from email.mime.text import MIMEText

def send_email(mail_server, mail_user, mail_password, to, subject, body):
    msg = MIMEText(body)
    msg["Subject"] = subject
    msg["From"] = mail_user
    msg["To"] = to

    with smtplib.SMTP_SSL(mail_server, 465) as server:
        server.login(mail_user, mail_password)
        server.sendmail(mail_user, to, msg.as_string())

    return True
