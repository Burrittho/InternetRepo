import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from config.mail import get_smtp_config, get_mail_from, get_mail_to

def send_mail(subject, html_body):
    smtp = get_smtp_config()
    mail_from = get_mail_from()
    mail_to = get_mail_to()
    msg = MIMEMultipart()
    msg['From'] = mail_from
    msg['To'] = ', '.join(mail_to['to'])
    msg['Cc'] = ', '.join(mail_to['cc'])
    msg['Subject'] = subject
    msg.attach(MIMEText(html_body, 'html'))
    with smtplib.SMTP(smtp['host'], smtp['port']) as server:
        server.sendmail(mail_from, mail_to['to'] + mail_to['cc'] + mail_to['bcc'], msg.as_string())
