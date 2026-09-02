import os
import re

# Dictionary of replacements per model/folder
replacements_per_folder = {
    'personel': {
        'Mouvements Personnel': 'Incidents',
        '<th>Conducteur</th>': '<th>Signalé par</th>',
        '<th>Véhicule</th>': '<th>Type</th>',
        '<th>Action</th>': '<th>Statut</th>',
        '{{ t.driver }}': '{{ t.reported_by.name }}',
        '{{ t.vehicle }}': '{{ t.get_type_display }}',
        "{% if t.action == 'out' %}": "{% if t.status == 'resolved' %}",
        '<span class="status warning">Sortie</span>': '<span class="status active">Résolu</span>',
        '<span class="status active">Entrée</span>': '<span class="status warning">En cours</span>',
        '{{ t.action }}': '{{ t.status }}',
        't.driver.name': 't.reported_by.name',
        't.vehicle.plate_number': 't.location'
    },
    'service': {
        'Mouvements Service': 'Interventions',
        '<th>Conducteur</th>': '<th>Unité</th>',
        '<th>Véhicule</th>': '<th>Incident</th>',
        '<th>Action</th>': '<th>Statut</th>',
        '{{ t.driver }}': '{{ t.unit.callsign }}',
        '{{ t.vehicle }}': '{{ t.incident.code }}',
        "{% if t.action == 'out' %}": "{% if t.status == 'cleared' %}",
        '<span class="status warning">Sortie</span>': '<span class="status active">Terminée</span>',
        '<span class="status active">Entrée</span>': '<span class="status warning">En cours</span>',
        't.driver.name': 't.unit.callsign',
        't.vehicle.plate_number': 't.incident.code'
    },
    'fournisseur': {
        'Mouvements Fournisseur': 'Arrestations',
        '<th>Fournisseur</th>': '<th>Suspect</th>',
        '<th>Véhicule</th>': '<th>Cellule</th>',
        '<th>Destination</th>': '<th>Motif</th>',
        '<th>Action</th>': '<th>Incident</th>',
        '{{ t.fournisseur }}': '{{ t.suspect.name }}',
        '{{ t.vehicle }}': '{{ t.cell_number }}',
        '{{ t.destination }}': '{{ t.reason }}',
        "{% if t.action == 'out' %}": "{% if t.incident %}",
        '<span class="status warning">Sortie</span>': '<span class="status active">{{ t.incident.code }}</span>',
        '<span class="status active">Entrée</span>': '<span class="status active">{{ t.incident.code }}</span>',
        't.fournisseur.name': 't.suspect.name',
        't.vehicle.plate_number': 't.cell_number',
        '{{ t.action }}': '{{ t.incident.code }}'
    },
    'visite': {
        'Visites': 'Pièces à Conviction',
        '<th>Visiteur</th>': '<th>Description</th>',
        '<th>Hôte (Visité)</th>': '<th>Lieu de stockage</th>',
        '<th>Motif</th>': '<th>Incident</th>',
        '<th>Véhicule</th>': '<th>Code Pièce</th>',
        '{{ t.visitor }}': '{{ t.description }}',
        '{{ t.host }}': '{{ t.storage_location }}',
        '{{ t.motif }}': '{{ t.incident.code }}',
        '{{ t.vehicle|default:"-" }}': '{{ t.code }}',
        't.visitor.name': 't.description',
        't.host.name': 't.storage_location'
    },
    'bl': {
        'Liste Noire': 'Avis de Recherche',
        '<th>Personne / Plaque</th>': '<th>Nom du Suspect</th>',
        '<th>Type</th>': '<th>NIN</th>',
        '<th>Motif</th>': '<th>Niveau de Danger</th>',
        '<th>Status</th>': '<th>Détails Mandat</th>',
        '{{ t.entity_value }}': '{{ t.name }}',
        '{{ t.entity_type }}': '{{ t.nin }}',
        '{{ t.motif }}': '{{ t.danger_level }}',
        '{{ t.status }}': '{{ t.warrant_details }}',
        "{% if t.status == 'actif' %}": "{% if t.danger_level == 'Elevé' %}",
        '<span class="status warning">Actif</span>': '<span class="status warning">Elevé</span>',
        '<span class="status active">Résolu</span>': '<span class="status active">Standard</span>'
    }
}

base_path = 'c:/Users/PC/Documents/project/post/main/templates'

for folder, reps in replacements_per_folder.items():
    folder_path = os.path.join(base_path, folder)
    if os.path.exists(folder_path):
        for file in os.listdir(folder_path):
            if file.endswith('.html'):
                filepath = os.path.join(folder_path, file)
                with open(filepath, 'r', encoding='utf-8') as f:
                    content = f.read()
                
                for k, v in reps.items():
                    content = content.replace(k, v)
                
                with open(filepath, 'w', encoding='utf-8') as f:
                    f.write(content)
print('Templates adapted for C2 models.')
