import pandas as pd
import matplotlib.pyplot as plt

# 1. Chargement des données chemin = r'C:\Users\HP ELITEBOOK\Desktop\freelance\sales_2.csv'
df = pd.read_csv(r"C:\Users\HP ELITEBOOK\Desktop\freelance\sales_2.csv")

# Groupement par client (CompanyName) et somme des achats
#   On trie du plus grand au plus pétit et on prend les 5 prémiers
top_5_clients= df.groupby('CompanyName')['TotalPrice'].sum().sort_values(ascending=False).head(5)


# 3. Création d'un graphique de barres horizontales (barh)
plt.figure(figsize=(10,6))
top_5_clients.sort_values().plot(kind='barh', color= '#F39C12')



# 5. Personnalisation pour faire "pro"
plt.title('Top 5 des Meilleurs Clients (par Chiffre d\'Affaires)', fontsize= 14)
plt.xlabel('Total des achats (€)', fontsize= 12)
plt.ylabel('Nom de l\'Entreprise', fontsize= 12 )
plt.grid(axis='x', linestyle='--', alpha= 0.6)

# 5. Sauvegarde  et Affichage
plt.tight_layout()
plt.savefig('top_clients.png')
#  Sauvegarde l'image pour le portfolio
print("Analyse terminée ! le top 5 est prêt et enregistré sous 'top_clients.png' .")
plt.show()