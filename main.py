import os
import json
from config.database import get_db_connection
from services.data_service import load_json, save_json, compare_data
from services.report_service import render_report
from services.mail_service import send_mail
from utils.formatters import format_fecha

STORAGE_PATH = os.path.join(os.path.dirname(__file__), 'storage')
CURRENT_PATH = os.path.join(STORAGE_PATH, 'current.json')
PREVIOUS_PATH = os.path.join(STORAGE_PATH, 'previous.json')

# 1. Ejecutar query principal

def fetch_main_data():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    with open(os.path.join('queries', 'check_internet.sql'), 'r', encoding='utf-8') as f:
        query = f.read()
    cursor.execute(query)
    rows = cursor.fetchall()
    # Consultar proveedores para cada ip_id
    for row in rows:
        with open(os.path.join('queries', 'proveedores.sql'), 'r', encoding='utf-8') as f:
            prov_query = f.read()
        # Usar sucursal_id para la consulta de proveedores
        cursor.execute(prov_query, (row['ip_id'],))  # row['ip_id'] es ips.id
        prov = cursor.fetchone()
        if prov:
            row.update(prov)
            from utils.formatters import format_direccion
            row['direccion'] = format_direccion(prov)
    cursor.close()
    conn.close()
    return rows

def clasificar_sucursales(rows, previous_data=None):
    sin_conexion = []
    verificar = []
    
    for r in rows:
        # Agregar tag de persistencia
        r['tag'] = get_persistence_tag(r, previous_data)
        
        # Prioridad 1: Si tiene "Sin Conexion" o "Sin conexion" en cualquier trazado (case-insensitive)
        if (r['trazado1'] and r['trazado1'].lower() == 'sin conexion') or (r['trazado2'] and r['trazado2'].lower() == 'sin conexion'):
            sin_conexion.append(r)
        # Prioridad 2: Si tiene "Verificar" en cualquier trazado (y no está en sin_conexion)
        elif (r['trazado1'] and r['trazado1'].lower() == 'verificar') or (r['trazado2'] and r['trazado2'].lower() == 'verificar'):
            verificar.append(r)
    
    return {'sin_conexion': sin_conexion, 'verificar': verificar}

def get_persistence_tag(current_row, previous_data):
    if previous_data is None:
        return 'Nueva Incidencia'
    
    # Buscar la sucursal en los datos anteriores
    previous_row = None
    for prev in previous_data:
        if prev['ip_id'] == current_row['ip_id']:
            previous_row = prev
            break
    
    # Si no existía antes, es nueva incidencia
    if previous_row is None:
        return 'Nueva Incidencia'
    
    # Comparar estados de trazado (case-insensitive)
    current_trazado1 = current_row['trazado1'].lower() if current_row['trazado1'] else ''
    current_trazado2 = current_row['trazado2'].lower() if current_row['trazado2'] else ''
    previous_trazado1 = previous_row['trazado1'].lower() if previous_row['trazado1'] else ''
    previous_trazado2 = previous_row['trazado2'].lower() if previous_row['trazado2'] else ''
    
    if (current_trazado1 == previous_trazado1 and current_trazado2 == previous_trazado2):
        return 'Persistente'
    else:
        return 'Nueva Incidencia'

def main():
    current = fetch_main_data()
    previous = load_json(PREVIOUS_PATH)
    
    # Clasificar sucursales con tags de persistencia
    data = clasificar_sucursales(current, previous)
    
    # Comparar y contar cambios basado en tags
    resultado = compare_data(current, previous)
    
    # Generar mensaje de cambios basado en el contador real
    if previous is None:
        cambios = 'Sin novedad (consulta inicial)'
    elif resultado['cambios_count'] == 0:
        cambios = 'Sin novedad'
    else:
        cambios = f"{resultado['cambios_count']} Fallos nuevos"
    
    # Generar y enviar reporte
    fecha = format_fecha()
    html = render_report(data, cambios, fecha)
    subject = f"Reporte diario de internet en farmacia {fecha}"
    send_mail(subject, html)
    
    # Guardar datos actuales para próxima comparación
    save_json(CURRENT_PATH, current)
    save_json(PREVIOUS_PATH, current)
    
    # Limpiar current para siguiente ejecución
    save_json(CURRENT_PATH, [])

if __name__ == '__main__':
    main()
