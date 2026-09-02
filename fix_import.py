import os
filepath = 'c:/Users/PC/Documents/project/post/poste/views.py'
with open(filepath, 'r', encoding='utf-8') as f:
    content = f.read()

content = content.replace("df = df[['Nom', 'Prénom', 'Entreprise']]", "df = df[['Nom du Suspect', 'NIN', 'Niveau de Danger', 'Détails Mandat']]")
content = content.replace("'last_name': row['Nom']", "'name': row['Nom du Suspect']")
content = content.replace("'first_name': row['Prénom']", "'nin': str(row['NIN'])")
content = content.replace("'entreprise': row['Entreprise']", "'danger_level': row['Niveau de Danger'], 'warrant_details': row['Détails Mandat']")

with open(filepath, 'w', encoding='utf-8') as f:
    f.write(content)
print('views.py import updated.')
