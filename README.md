# game-assets

Bibliothèque d'assets gratuits pour les jeux de Karim (MK Apps, Godot…).
Navigateur visuel : https://picascience.github.io/game-assets/

## Utiliser un asset dans un jeu

Par URL (GitHub Pages) :

```
https://picascience.github.io/game-assets/kenney/<pack>/<chemin>
```

Exemple : `https://picascience.github.io/game-assets/kenney/space-shooter/PNG/Lasers/laserBlue01.png`

## Pour Claude (économie de tokens)

- Choisir les assets en lisant `kenney/catalogue.json` (chemin, pack, nom, type, taille, tags).
  Le catalogue est gros : le filtrer (grep / python) sur les mots-clés, ne pas le lire en entier.
- Ne pas ouvrir les images une par une. Au besoin, regarder seulement le `preview.png` du pack.
- Après ajout d'un pack : `python indexer_assets.py kenney`

## Packs

| Pack | Contenu |
|---|---|
| `ui` | Boutons, panneaux, barres, cases à cocher (5 couleurs) |
| `ui-space` | Interface style sci-fi + polices |
| `ui-pixel` | Interface pixel art (9-slice) |
| `icones` | Icônes de jeu (pause, son, réglages, trophée, étoile, flèches…) |
| `controles-tactiles` | Joysticks et boutons tactiles pour mobile |
| `particules` | Étincelles, flammes, étoiles, cercles, lumières, traînées |
| `fumee` | Fumée, explosions, nuages de poussière |
| `space-shooter` | Vaisseaux, météores, lasers, bonus, fonds d'espace |
| `puzzle` | Blocs, balles, raquettes (casse-briques, match-3) |
| `tower-defense` | Tuiles de terrain, tourelles, missiles, avions, chars |
| `medailles` | Médailles et rubans |
| `sons-interface` | Clics, ouverture/fermeture, confirmations |
| `sons-impact` | Chocs (métal, bois, verre, cloche…) |
| `sons-ui` | Sons d'interface courts |

## Règles

- Licence : tout le contenu de `kenney/` est **CC0** (domaine public), par [Kenney](https://kenney.nl). Crédit non obligatoire mais apprécié.
- Rien qui représente un être doté d'une âme (personnages, soldats, animaux, visages) : ces sprites ont été retirés des packs.
- Pas de musique : seulement des effets sonores.
