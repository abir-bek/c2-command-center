import os
base_path = 'c:/Users/PC/Documents/project/post/main/templates'

common_reps = {
    'POSTE DE POLICE': 'C2 - COMMAND CENTER',
    'Registre Électronique des Mouvements': 'Registre des Opérations C2',
    'Total Mouvements': 'Total Enregistrements',
    "Aucun mouvement enregistré durant cette session aujourd'hui.": 'Aucun enregistrement durant cette session.',
    '<th>Conducteur</th>': '<th>Signalé par / Unité</th>',
    '<th>Véhicule</th>': '<th>Type / Incident</th>',
    '<th>Matricule</th>': '<th>Détails / Lieu</th>',
    '{{ m.vehicle.model_name }}': '{{ m.get_type_display|default:m.incident.code }}',
    '{{ m.vehicle.plate_number }}': '{{ m.location|default:m.cell_number }}',
    '{{ m.driver }}': '{{ m.reported_by.name|default:m.unit.callsign }}',
    'Total En courss': 'Total En Cours',
    'badge-enter">En cours': 'badge-enter">Actif',
    'badge-out">Terminé': 'badge-out">Clôturé'
}

# Fix specific variables
specific = {
    'personel': {
        '{{ m.driver }}': '{{ m.reported_by.name }}',
        '{{ m.vehicle.model_name }}': '{{ m.get_type_display }}',
        '{{ m.vehicle.plate_number }}': '{{ m.location }}'
    },
    'service': {
        '{{ m.driver }}': '{{ m.unit.callsign }}',
        '{{ m.vehicle.model_name }}': '{{ m.incident.code }}',
        '{{ m.vehicle.plate_number }}': '{{ m.incident.location }}'
    },
    'fournisseur': {
        '<th>Conducteur</th>': '<th>Suspect</th>',
        '<th>Véhicule</th>': '<th>Incident</th>',
        '<th>Matricule</th>': '<th>Cellule</th>',
        '{{ m.driver }}': '{{ m.suspect.name }}',
        '{{ m.vehicle.model_name }}': '{{ m.incident.code }}',
        '{{ m.vehicle.plate_number }}': '{{ m.cell_number }}'
    },
    'visite': {
        '<th>Conducteur</th>': '<th>Description</th>',
        '<th>Véhicule</th>': '<th>Incident</th>',
        '<th>Matricule</th>': '<th>Stockage</th>',
        '{{ m.driver }}': '{{ m.description }}',
        '{{ m.vehicle.model_name }}': '{{ m.incident.code }}',
        '{{ m.vehicle.plate_number }}': '{{ m.storage_location }}'
    }
}

for folder, spe in specific.items():
    filepath = os.path.join(base_path, folder, 'session_report.html')
    if os.path.exists(filepath):
        with open(filepath, 'r', encoding='utf-8') as f:
            content = f.read()
        
        for k, v in common_reps.items():
            content = content.replace(k, v)
            
        for k, v in spe.items():
            content = content.replace(k, v)
            
        # Fix the <b> tags and loop vars that might be missed
        content = content.replace('<b>{{ m.driver }}</b>', f'<b>{spe.get("{{ m.driver }}", "{{ m.driver }}")}</b>')
        
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(content)

print('Session reports updated to C2 layout.')
