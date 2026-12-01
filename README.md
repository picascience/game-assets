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
| `icones-jeu` | Icônes de jeu noires/blanches (réglages, son, flèches, trophée…) |
| `icones-jeu-plus` | Extension des icônes (manettes, clavier, souris, rotation…) |
| `viseurs` | 200 viseurs (3 styles) |
| `sons-scifi` | Bruitages sci-fi (lasers, bonus, téléportation…) |
| `sons-rpg` | Bruitages RPG (pièces, portes, pas, objets) |
| `vegetation` | Arbres, buissons, herbes (style plat) |
| `vegetation-sprites` | Plantes et feuillages en sprites |
| `iso-blocs` | Blocs isométriques (voxels, plateformes, abstraits) |
| `iso-paysage` | Tuiles isométriques de paysage |
| `iso-eau` | Tuiles isométriques d'eau |
| `iso-vehicules` | Véhicules isométriques (8 directions) |
| `iso-batiments` | Bâtiments isométriques |
| `iso-ville` | Ville isométrique (routes, immeubles, détails) |
| `hexa-tuiles` | Tuiles hexagonales (terrain) |
| `hexa-batiments` | Bâtiments sur tuiles hexagonales |
| `hexa-pack` | Grand pack hexagonal (terrains, objets, médiéval, sci-fi) |
| `routes` | Textures de routes vue de dessus |
| `routes-nova` | Tuiles de routes (carrefours, virages) |
| `voitures-pixel` | Voitures et camions pixel art + accessoires |
| `course` | Jeu de course vue de dessus : voitures, circuits, objets |
| `chars-vue-dessus` | Chars, tuiles de terrain, obus, barrières |
| `physique` | Blocs bois/pierre/métal/verre, explosifs, débris (jeu physique) |
| `sokoban` | Caisses, murs, sols (puzzle sokoban) |
| `puzzle-2` | Tuiles colorées, balles, tuyaux, pièces, particules |
| `decors-fond` | Éléments de décor (nuages, montagnes, arbres, châteaux) |
| `textures-prototype` | Textures de grille pour prototypes |
| `polices` | Polices Kenney (.ttf) |
| `lettres` | Tuiles de lettres et chiffres |
| `space-shooter-plus` | Extension space shooter : vaisseaux, stations, fusées, missiles |
| `objets` | 160 objets génériques (outils, nourriture, électronique…) |
| `cartographie` | Symboles de carte au trait (châteaux, montagnes, chemins) |
| `carte` | Tuiles de carte (îles, terrains, chemins) |
| `avion` | Jeu « Tappy Plane » : avions, sols, rochers, lettres |
| `plateforme` | Plateformer : tuiles, sols, objets, fonds, particules |
| `grades` | Insignes de grade et rubans |

## Règles

- Licence : tout le contenu de `kenney/` est **CC0** (domaine public), par [Kenney](https://kenney.nl). Crédit non obligatoire mais apprécié.
- Rien qui représente un être doté d'une âme (personnages, soldats, animaux, visages) : ces sprites ont été retirés des packs (ainsi que les églises, croix, crânes et pierres tombales).
- Pas de musique : seulement des effets sonores.
