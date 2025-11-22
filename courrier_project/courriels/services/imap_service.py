import imaplib
import email

def fetch_emails(mail_server, mail_user, mail_password):
    mail = imaplib.IMAP4_SSL(mail_server)
    mail.login(mail_user, mail_password)
    mail.select("inbox")

    status, messages = mail.search(None, "ALL")
    mail_ids = messages[0].split()

    courriers = []

    for num in mail_ids[-20:]:  # derniers 20 emails
        status, data = mail.fetch(num, "(RFC822)")
        raw_mail = data[0][1]
        msg = email.message_from_bytes(raw_mail)

        from_ = msg["From"]
        subject = msg["Subject"]

        courriers.append({
            "expediteur": from_,
            "objet": subject,
        })

    return courriers
