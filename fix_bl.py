import os
bl_path = 'c:/Users/PC/Documents/project/post/main/templates/bl'

reps = {
    "Liste d'interdit": 'Avis de Recherche',
    '<th>Nom</th>': '<th>Nom du Suspect</th>',
    '<th>Prénom</th>': '<th>NIN</th>',
    '<th>Entreprise</th>': '<th>Niveau de Danger</th>',
    '{{ t.last_name }}': '{{ t.name }}',
    '{{ t.first_name }}': '{{ t.nin }}',
    '{{ t.entreprise }}': '{{ t.danger_level }}',
    '{{ b.last_name }}': '{{ b.name }}',
    '{{ b.first_name }}': '{{ b.nin }}',
    '{{ b.entreprise }}': '{{ b.danger_level }}',
    "Détail de l'interdit": "Détails de l'Avis de Recherche",
    'Ajouter Personne': 'Nouveau Mandat',
    "Détails du Mouvement": "Détails du Mandat",
    "Télécharger le modèle Excel": "Modèle Avis de Recherche"
}

for root, _, files in os.walk(bl_path):
    for file in files:
        if file.endswith('.html'):
            filepath = os.path.join(root, file)
            with open(filepath, 'r', encoding='utf-8') as f:
                content = f.read()
            
            for k, v in reps.items():
                content = content.replace(k, v)
            
            with open(filepath, 'w', encoding='utf-8') as f:
                f.write(content)
print('BL (Avis de Recherche) fixed.')
