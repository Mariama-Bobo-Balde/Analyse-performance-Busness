import pandas as pd
import matplotlib.pyplot as plt

# 1. Chargement des données chemin = r'C:\Users\HP ELITEBOOK\Desktop\freelance\sales_2.csv'
df = pd.read_csv(r"C:\Users\HP ELITEBOOK\Desktop\freelance\sales_2.csv")

# 2. Préparation des dates ( crucial pour l'analyse temporelle)
#   On convertit le texte en vraies dates python
df['OrderDate']=pd.to_datetime(df['OrderDate'])


# 3. Calcul du chiffre d'affaires par jour
# On groupe par date et on additionne les prix totaux
ventes_quotidiennes= df.groupby('OrderDate')['TotalPrice'].sum()

# 4. Creation du graphique
plt.figure(figsize=(12,6))
ventes_quotidiennes.plot(kind='line', marker = 'o', color= '#2E86C1', linewidth=2)

# Personnalisation pour faire "pro"
plt.title('Evolution du Chiffre d\'Affaires Global', fontsize= 14 )
plt.xlabel('Dates des commandes', fontsize= 12)
plt.ylabel('Total des ventes (€)', fontsize= 12 )
plt.grid(True, linestyle='--', alpha= 0.7 )

# 5. Sauvegarde  et Affichage
plt.tight_layout()
plt.savefig('tendance_ventes.png')
#  Sauvegarde l'image pour le portfolio
print("Analyse terminée ! le graphique à été enregistré sous le nom 'tendance_ventes.png' .")
plt.show()