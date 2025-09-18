import json
import os

def load_json(path):
    if not os.path.exists(path):
        return None
    with open(path, 'r', encoding='utf-8') as f:
        return json.load(f)

def save_json(path, data):
    with open(path, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2, default=str)

def compare_data(current, previous):
    if previous is None:
        # Todas son nuevas incidencias
        cambios_count = len(current)
        return {'status': 'initial', 'changes': current, 'cambios_count': cambios_count}
    
    # Contar solo las sucursales con "Nueva Incidencia"
    cambios_count = 0
    for row in current:
        if row.get('tag') == 'Nueva Incidencia':
            cambios_count += 1
    
    if cambios_count == 0:
        return {'status': 'no_changes', 'changes': [], 'cambios_count': 0}
    else:
        return {'status': 'changes', 'changes': current, 'cambios_count': cambios_count}
