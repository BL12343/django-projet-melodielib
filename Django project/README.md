# MelodyLib

MelodyLib est une application web Django pour gerer une bibliotheque musicale:
musiques, artistes, genres, recherche, filtres et statistiques de playlist.

## Fonctionnalites

- Catalogue des musiques trie par date de sortie.
- Recherche par titre ou artiste.
- Filtrage par genre.
- Selection de titres avec calcul de duree totale.
- Regroupement statistique par artiste et par annee de sortie.
- CRUD staff pour musiques, artistes et genres.
- Interface `/admin` configuree avec recherche, filtres et autocompletion.
- Design responsive avec Bootstrap, icones audio et barres de duree.
- Donnees de demonstration via une commande Django.

## Installation

```powershell
python -m venv .venv
.\.venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py seed_music
python manage.py createsuperuser
python manage.py runserver
```

Ouvrir ensuite:

- Site: http://127.0.0.1:8000/
- Admin: http://127.0.0.1:8000/admin/

La base SQLite fournie localement contient un compte demo:

- Utilisateur: `admin`
- Mot de passe: `admin12345`

## Structure

```text
melodylib/          Configuration Django
music/              Application principale
music/models.py     Modeles Artiste, Genre, Musique
music/views.py      Dashboard, catalogue, CRUD et statistiques
music/templates/    Pages Bootstrap
music/static/       Styles CSS
docs/               Rapport et presentation
```

## Tests

```powershell
python manage.py test
```

Les tests couvrent l'affichage de la duree, la recherche, le filtrage, les
statistiques de selection et l'acces staff aux formulaires de gestion.
