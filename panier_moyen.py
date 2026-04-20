import pandas as pd
import matplotlib.pyplot as plt

# 1. Chargement des données chemin = r'C:\Users\HP ELITEBOOK\Desktop\freelance\sales_2.csv'
df = pd.read_csv(r"C:\Users\HP ELITEBOOK\Desktop\freelance\sales_2.csv")


# 2. Calcul du panier moyen par entreprise
# On prend la moyenne (mean) au lieu de la somme (sum)
panier_moyen= df.groupby('CompanyName')['TotalPrice'].mean().sort_values(ascending=False)

# 4. Creation du graphique
plt.figure(figsize=(10,6))
panier_moyen.head(10).plot(kind='bar', color= "#16A085")

# Personnalisation pour faire "pro"
plt.title('Top 10 des Paniers Moyens par Client', fontsize= 14 )
plt.xlabel('Entreprises', fontsize= 12)
plt.ylabel('Dépense moyenne par commande (€)', fontsize= 12 )
plt.xticks(rotation=45, ha='right')

# 5. Sauvegarde  et Affichage
plt.tight_layout()
plt.savefig('panier_moyen.png')
#  Sauvegarde l'image pour le portfolio
print("Analyse terminée ! le graphique à été enregistré sous le nom 'panier_moyen.png' .")
plt.show()