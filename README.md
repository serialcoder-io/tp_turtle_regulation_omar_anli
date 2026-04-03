## Partie 2 : Régulation en distance

### Tests avec différentes valeurs de Kp_linear

| Kp_linear | Comportement observé |
|-----------|--------------------|
| 0.5       | Déplacement très lent, la tortue s'arrête avant de compléter un cercle |
| 1.0       | Déplacement un peu plus rapide, mais trajectoire encore trop faible pour un cercle complet |
| 1.5       | La tortue effectue des cercles qui se réduisent jusqu'à s'arrêter sur le waypoint (comportement stable) |
| 1.7+      | La tortue accélère de plus en plus, trajectoire instable, dépasse le waypoint et peut percuter les bords |

**Kp_linear choisi pour le TP : 1.5**  
Comportement stable et trajectoire régulière.