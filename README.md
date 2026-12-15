# Agora 2027 - navigation multipage

Cette mise à jour conserve le `data.json` déjà présent dans ton dépôt. Ajoute ou remplace seulement : `index.html`, `partis.html`, `actualites.html` et `methode.html`.

- `index.html` devient la page **Comparer** et s’affiche en premier.
- `partis.html` contient les fiches avec couleurs et logos issus des sites officiels.
- `actualites.html` lit `monitoring.json`.
- `methode.html` explique la méthode.

Ne supprime pas `data.json`, `monitoring.json`, `monitor.py` ni `.github/workflows/veille.yml` de la version précédente. Les logos sont chargés en ligne via le service de favicon de Google ; si ce service est bloqué, le site reste fonctionnel mais les logos ne s’affichent pas.
