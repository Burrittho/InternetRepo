from datetime import datetime

def format_fecha(dt=None):
    if dt is None:
        dt = datetime.now()
    return dt.strftime('%d/%m/%Y')

def format_direccion(row):
    return f"{row['direccion']}, {row['colonia']}, {row['ciudad']}, {row['estado']}"
