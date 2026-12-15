# Agora 2027 - site statique GitHub Pages

## Mise à jour de ton dépôt existant
1. Remplace `index.html` et `data.json` à la racine de la branche `main`.
2. Ajoute `monitor.py`, `monitoring.json` et `.github/workflows/veille.yml` en conservant le chemin exact.
3. Dans **Settings > Pages**, garde `Deploy from a branch`, `main`, `/(root)`.
4. Dans **Settings > Actions > General**, autorise les workflows et les droits d'écriture si nécessaire.
5. Dans **Actions**, lance **Veille quotidienne des sources publiques** avec **Run workflow**.
6. Vérifie le site public après déploiement. La veille peut échouer si Vie-publique modifie son HTML ; GitHub Actions affichera alors l'erreur et les anciennes données seront conservées.

## Éditorial et impartialité
- `data.json` contient les profils et orientations historiques. Plusieurs profils et responsables restent à vérifier. Le fichier n'est **pas** une liste officielle des candidats.
- Une synthèse ne doit être publiée qu'avec source primaire, date, contexte, statut et distinction entre programme ancien et programme 2027. La structure actuelle est une maquette éditoriale à enrichir de références mesure par mesure avant publication comme base de référence.
- La veille **automatique** ne met à jour que `monitoring.json`. Les programmes ne se mettent **pas** à jour automatiquement : une validation humaine est nécessaire pour éviter les erreurs et la propagande involontaire.
- Pour une couverture réellement exhaustive, ajouter plusieurs sources institutionnelles et les documents officiels de chaque formation, une base de propositions sourcées et un contrôle de doublons/contradictions.
- Ne jamais confondre responsable de parti et candidat officiellement validé. La liste officielle est attendue le 26 mars 2027.

## Tests
`python -m json.tool data.json` puis `python -m http.server 8000` et ouvrir http://localhost:8000/.
