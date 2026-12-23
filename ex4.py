import smtplib, ssl
from email.mime.multipart import MIMEMultipart


def send_email(message):
    host = 'smtp.gmail.com'
    port = 465

    username = 'alabobic980@gmail.com'
    password = 'qhfl cawq wyxo ztln'

    receiver = 'soringore95@gmail.com'
    context = ssl.create_default_context()

    with smtplib.SMTP_SSL(host, port, context=context) as server:
        server.login(username, password)
        server.sendmail(username, receiver, message)


send_email('Hello World!')