import os

base_path = 'c:/Users/PC/Documents/project/post/main/templates'

global_reps = {
    'fa-car-side': 'fa-phone-volume',
    'fa-shuttle-van': 'fa-truck-fast',
    'fa-truck-front': 'fa-user-lock',
    'fa-id-card-clip': 'fa-box-archive',
    'Mouvements Personnel': 'Incidents',
    'Mouvements Service': 'Interventions',
    'Mouvements Fournisseur': 'Arrestations',
    'Vehicule Personnel': 'Incidents',
    'Vehicule Service': 'Interventions',
    'Vehicule Entrepreneur': 'Arrestations',
    'Vehicule Visite': 'Pièces à Conviction',
    'Mouvements Visiteurs': 'Pièces à Conviction',
    'Mouvements Visite': 'Pièces à Conviction',
    'Liste Noire': 'Avis de Recherche',
    'Historique des Mouvements': 'Historique des Opérations',
    'Nouveau Mouvement': 'Nouveau Enregistrement',
    'Détails du Mouvement': 'Détails de l\'Opération',
    'Entrée': 'En cours',
    'Sortie': 'Terminé',
    'action=\"out\"': 'status=\"resolved\"',
    'action=\"enter\"': 'status=\"pending\"'
}

for root, _, files in os.walk(base_path):
    for file in files:
        if file.endswith('.html'):
            filepath = os.path.join(root, file)
            with open(filepath, 'r', encoding='utf-8') as f:
                content = f.read()
            
            for k, v in global_reps.items():
                content = content.replace(k, v)
            
            with open(filepath, 'w', encoding='utf-8') as f:
                f.write(content)
print('Global icons and concepts updated.')
