# Comparateur présidentielle 2027

## Publication
1. Créer un dépôt public GitHub, puis y envoyer tous les fichiers de ce dossier, y compris `.github/workflows/veille.yml`.
2. Dans Settings > Pages, choisir Deploy from a branch, `main`, dossier `/ (root)`.
3. Dans Settings > Actions > General, autoriser les workflows à écrire dans le dépôt (Read and write permissions), si nécessaire.
4. Dans Actions, lancer une première fois « Veille quotidienne des publications officielles » via `Run workflow`.
5. Le site sera accessible à `https://UTILISATEUR.github.io/NOM_DU_DEPOT/`.

## Mise à jour
- La veille des liens officiels est automatique chaque jour à 06:20 UTC, sous réserve des limites et de la disponibilité de GitHub Actions et du site source.
- Les **mesures programmatiques ne sont jamais réécrites automatiquement** : une actualité peut être une citation, une analyse ou un ancien programme. Vérifier chaque proposition puis modifier `data.json` avec sa source et la date d'édition.
- Ajouter une formation dans `groups`, avec exactement cinq entrées `measures` (une par thème). Utiliser `null` pour les thèmes non documentés.
- Les fichiers doivent être servis via HTTP(S) : l'ouverture directe de `index.html` en `file://` ne permet pas toujours de charger `data.json`.
- Aucun backend, compte utilisateur ou clé API requis. Ne pas supprimer les fichiers JSON.

## Limites
La liste officielle des candidats ne sera connue qu'en mars 2027. Les profils présents sont des formations/courants à suivre, pas une liste officielle ni exhaustive des candidatures individuelles. Les positions historiques ne valent pas engagement pour 2027. Les liens des programmes peuvent changer et doivent être revérifiés. L'automate collecte des liens sur vie-publique.fr ; il ne transforme pas des nouvelles en propositions politiques.
