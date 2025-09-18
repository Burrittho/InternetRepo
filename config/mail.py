import os
import mysql.connector
from dotenv import load_dotenv

load_dotenv()

def get_smtp_config():
    conn = mysql.connector.connect(
        host=os.getenv('DB_HOST'),
        port=int(os.getenv('DB_PORT')),
        user=os.getenv('DB_USER'),
        password=os.getenv('DB_PASSWORD'),
        database=os.getenv('DB_DATABASE')
    )
    cursor = conn.cursor(dictionary=True)
    cursor.execute('SELECT host, port FROM smtp_config LIMIT 1')
    config = cursor.fetchone()
    cursor.close()
    conn.close()
    return config

def get_mail_from():
    conn = mysql.connector.connect(
        host=os.getenv('DB_HOST'),
        port=int(os.getenv('DB_PORT')),
        user=os.getenv('DB_USER'),
        password=os.getenv('DB_PASSWORD'),
        database=os.getenv('DB_DATABASE')
    )
    cursor = conn.cursor(dictionary=True)
    cursor.execute('SELECT email FROM mail_from LIMIT 1')
    result = cursor.fetchone()
    cursor.close()
    conn.close()
    return result['email'] if result else None

def get_mail_to():
    conn = mysql.connector.connect(
        host=os.getenv('DB_HOST'),
        port=int(os.getenv('DB_PORT')),
        user=os.getenv('DB_USER'),
        password=os.getenv('DB_PASSWORD'),
        database=os.getenv('DB_DATABASE')
    )
    cursor = conn.cursor(dictionary=True)
    cursor.execute('SELECT email, type FROM mail_to')
    results = cursor.fetchall()
    cursor.close()
    conn.close()
    to = [r['email'] for r in results if r['type'] == 'TO']
    cc = [r['email'] for r in results if r['type'] == 'CC']
    bcc = [r['email'] for r in results if r['type'] == 'BCC']
    return {'to': to, 'cc': cc, 'bcc': bcc}
