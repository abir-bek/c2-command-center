import os
filepath = 'c:/Users/PC/Documents/project/post/main/templates/dashborad.html'
with open(filepath, 'r', encoding='utf-8') as f:
    content = f.read()

reps = {
    '{{personel}}': '{{incident_count}}',
    '{{service}}': '{{intervention_count}}',
    '{{fournisseur}}': '{{arrest_count}}',
    '{{visite}}': '{{evidence_count}}',
    '{{interdit_number}}': '{{wanted_count}}',
    '{{personel_today}}': '{{incident_today}}',
    '{{service_today}}': '{{intervention_today}}',
    '{{fournisseur_today}}': '{{arrest_today}}',
    '{{visite_today}}': '{{evidence_today}}',
    "labels: ['Personnel', 'Visiteurs', 'Service', 'Fournisseurs']": "labels: ['Incidents', 'Pièces', 'Unités', 'Suspects']",
    'En courss du Jour': 'Enregistrements du Jour',
    "En courss Aujourd'hui": "Enregistrements Aujourd'hui"
}

for k, v in reps.items():
    content = content.replace(k, v)

with open(filepath, 'w', encoding='utf-8') as f:
    f.write(content)
print('Dashboard charts and variables updated.')
