import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

# Configuration du style
plt.style.use('seaborn-v0_8')
plt.rcParams['figure.figsize'] = [12, 6]
plt.rcParams['font.size'] = 12

# Données des tests
data = {
    'Test': [1, 2, 3, 4, 5, 6, 7, 8, 9, 10],
    'GRASP_Cmax': [927.8, 959.99, 1064.6, 1034.6, 941.099, 971.60, 1011.80, 1033.30, 1030.3, 1029.7],
    'GRASP_Time': [0.61, 0.13, 0.31, 0.58, 0.06, 0.08, 0.1, 0.15, 0.05, 0.14],
    'GRASP-PR_Cmax': [927.8, 959.99, 1064.6, 1034.6, 941.09, 971.60, 1011.80, 1033.30, 1030.3, 1029.7],
    'GRASP-PR_Time': [0.21, 0.09, 0.64, 1.24, 0.11, 0.09, 0.11, 0.17, 0.11, 0.44],
    'BRKGA_Cmax': [930.7, 949.4, 944.9, 927.59, 939.9, 949.2, 917.69, 931.2, 938.6, 949.6],
    'BRKGA_Time': [22.39, 9.87, 126.9, 11.95, 4.48, 12.32, 68.64, 72.7, 121.89, 59.16]
}

df = pd.DataFrame(data)

# Configuration des couleurs
couleurs = {
    'GRASP': '#FF8C00',  # Orange foncé
    'GRASP-PR': '#1E90FF',  # Bleu Dodger
    'BRKGA': '#2E8B57'  # Vert mer
}

# 1. Courbes comparatives de Cmax
plt.figure(figsize=(14, 7))
plt.plot(df['Test'], df['GRASP_Cmax'], 'o-', color=couleurs['GRASP'], label='GRASP / GRASP-PR', linewidth=2, markersize=8)
plt.plot(df['Test'], df['BRKGA_Cmax'], 'D-', color=couleurs['BRKGA'], label='BRKGA', linewidth=2, markersize=8)

plt.title('Comparaison des Cmax entre les algorithmes', pad=20)
plt.xlabel('Numéro du Test')
plt.ylabel('Cmax (durée totale)')
plt.xticks(df['Test'])
plt.grid(True, linestyle='--', alpha=0.7)
plt.legend()
plt.tight_layout()
plt.savefig('comparaison_cmax.png', dpi=300)
plt.show()

# 2. Courbes comparatives des temps d'exécution (échelle logarithmique)
plt.figure(figsize=(14, 7))
plt.plot(df['Test'], df['GRASP_Time'], 'o-', color=couleurs['GRASP'], 
         label='GRASP', linewidth=3, markersize=10, markeredgecolor='k')
plt.plot(df['Test'], df['GRASP-PR_Time'], 's-', color=couleurs['GRASP-PR'], 
         label='GRASP-PR', linewidth=3, markersize=10, markeredgecolor='k')
plt.plot(df['Test'], df['BRKGA_Time'], 'D-', color=couleurs['BRKGA'], 
         label='BRKGA', linewidth=3, markersize=10, markeredgecolor='k')

plt.yscale('log')
plt.title('Comparaison des temps d\'exécution (échelle logarithmique)', pad=20, fontweight='bold')
plt.xlabel('Numéro du Test', fontweight='bold')
plt.ylabel('Temps d\'exécution (s) - échelle log', fontweight='bold')
plt.xticks(df['Test'])
plt.grid(True, which="both", linestyle='--', alpha=0.7)
plt.legend(framealpha=1, shadow=True)
plt.tight_layout()
plt.savefig('comparaison_temps_log.png', dpi=300, bbox_inches='tight')
plt.show()

# 3. Diagramme en barres groupées pour Cmax
x = np.arange(len(df['Test']))
width = 0.25

fig, ax = plt.subplots(figsize=(14, 7))
rects1 = ax.bar(x - width, df['GRASP_Cmax'], width, label='GRASP', 
                color=couleurs['GRASP'], edgecolor='k')
rects2 = ax.bar(x, df['GRASP-PR_Cmax'], width, label='GRASP-PR', 
                color=couleurs['GRASP-PR'], edgecolor='k')
rects3 = ax.bar(x + width, df['BRKGA_Cmax'], width, label='BRKGA', 
                color=couleurs['BRKGA'], edgecolor='k')

ax.set_title('Comparaison des Cmax par algorithme', pad=20, fontweight='bold')
ax.set_xlabel('Numéro du Test', fontweight='bold')
ax.set_ylabel('Cmax (durée totale)', fontweight='bold')
ax.set_xticks(x)
ax.set_xticklabels(df['Test'])
ax.legend(framealpha=1, shadow=True)
ax.grid(True, axis='y', linestyle='--', alpha=0.7)

fig.tight_layout()
plt.savefig('barres_cmax.png', dpi=300, bbox_inches='tight')
plt.show()

# 4. Nuage de points Cmax vs Temps
plt.figure(figsize=(14, 7))
plt.scatter(df['GRASP_Time'], df['GRASP_Cmax'], s=200, label='GRASP', 
            color=couleurs['GRASP'], edgecolor='k', alpha=0.8, marker='o')
plt.scatter(df['GRASP-PR_Time'], df['GRASP-PR_Cmax'], s=200, label='GRASP-PR', 
            color=couleurs['GRASP-PR'], edgecolor='k', alpha=0.8, marker='s')
plt.scatter(df['BRKGA_Time'], df['BRKGA_Cmax'], s=200, label='BRKGA', 
            color=couleurs['BRKGA'], edgecolor='k', alpha=0.8, marker='D')

plt.title('Relation entre temps d\'exécution et Cmax', pad=20, fontweight='bold')
plt.xlabel('Temps d\'exécution (s) - échelle log', fontweight='bold')
plt.ylabel('Cmax (durée totale)', fontweight='bold')
plt.xscale('log')
plt.grid(True, which="both", linestyle='--', alpha=0.7)
plt.legend(framealpha=1, shadow=True)
plt.tight_layout()
plt.savefig('scatter_temps_cmax.png', dpi=300, bbox_inches='tight')
plt.show()