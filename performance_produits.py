import pandas as pd
import matplotlib.pyplot as plt

# 1. Chargement des données chemin = r'C:\Users\HP ELITEBOOK\Desktop\freelance\sales_2.csv'
df = pd.read_csv(r"C:\Users\HP ELITEBOOK\Desktop\freelance\sales_2.csv")


# 2. Calcul du total des ventes par produit (ProductName)
prod_performance= df.groupby('ProductName')['TotalPrice'].sum().sort_values(ascending=False)

# 4. Creation  d'une figure avec 2 sous-graphiques (1 ligne, 2 colonnes)
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(15, 6))

# Top 5 Produits (Les succès)
prod_performance.head(5).plot(kind='bar', ax=ax1 , color='#27AE60')
ax1.set_title('Top 5 : Les plus vendus')
ax1.set_ylabel('CA Total (€)')


# Bottom 5 des Produits (Les moins vendus)
prod_performance.tail(5).plot(kind='bar', ax=ax2 , color='#E74C3C')
ax2.set_title('Bottom 5 : A surveiller')
ax2.set_ylabel('CA Total (€)')


# 5. Sauvegarde  et Affichage
plt.tight_layout()
plt.savefig('performance_produits.png')
#  Sauvegarde l'image pour le portfolio
print("Analyse  Top/Bottom produits terminée ! le graphique à été enregistré sous le nom 'performance_produits.png' .")
plt.show()