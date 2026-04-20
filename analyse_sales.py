import pandas as pd
#  charger le fichier
# on utilise pd_read_csv car le fichier finit par .csv
df = pd.read_csv(r"C:\Users\HP ELITEBOOK\Desktop\freelance\sales_2.csv")
print(" Fichier ouvert avec succès")

# Afficher le calcul total des ventes par produit
# On utilise 'ProductName' et 'TotalPrice' 
ventes_produits = df.groupby('ProductName')['TotalPrice'].sum().sort_values(ascending=False)

print("---CHIFFRE D'AFFAIRES PAR  PRODUIT---")
print(ventes_produits)

# Compter le nombre de commandes par statut (Delivered, Shipped, etc.)
statut_commandes = df['OrderStatus'].value_counts()

print("\n---REPARTITION DES  STATUTS---")
print(statut_commandes)

import matplotlib.pyplot as plt

# On crée un graphique simple du CA par catégorie
ca_categorie = df.groupby('Category')['TotalPrice'].sum()

ca_categorie.plot(kind='pie', autopct= '%1.1f%%', startangle=140)
plt.title('Répartition du chiffre d\'Affaires')
plt.axis('equal')

# Cette ligne va ouvrir une fenêtre avec mon image !
plt.show()