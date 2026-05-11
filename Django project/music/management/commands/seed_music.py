from datetime import date, timedelta

from django.core.management.base import BaseCommand

from music.models import Artiste, Genre, Musique


class Command(BaseCommand):
    help = "Ajoute un jeu de donnees de demonstration pour MelodyLib."

    def handle(self, *args, **options):
        genres = {
            name: Genre.objects.get_or_create(nom_genre=name)[0]
            for name in ["Pop", "Rock", "Jazz", "Classique", "Hip-Hop", "Electro"]
        }
        artists = {
            name: Artiste.objects.get_or_create(
                nom_artiste=name,
                defaults={"nationalite": nationality, "biographie": bio},
            )[0]
            for name, nationality, bio in [
                ("Nora Atlas", "Maroc", "Voix pop moderne et arrangements lumineux."),
                ("The Midnight Keys", "Royaume-Uni", "Groupe rock aux guitares propres."),
                ("Yasmine Quartet", "Maroc", "Formation jazz acoustique."),
                ("Aurelien Marchand", "France", "Compositeur classique contemporain."),
                ("DJ Atlas Wave", "Maroc", "Producteur electro et beats urbains."),
            ]
        }
        tracks = [
            ("Casablanca Lights", "Nora Atlas", "Pop", "00:03:42", date(2025, 4, 12)),
            ("Summer Signal", "Nora Atlas", "Pop", "00:04:05", date(2024, 7, 1)),
            ("Late Train", "The Midnight Keys", "Rock", "00:05:11", date(2023, 11, 18)),
            ("Blue Medina", "Yasmine Quartet", "Jazz", "00:06:24", date(2022, 2, 4)),
            ("Nocturne 8", "Aurelien Marchand", "Classique", "00:07:30", date(2021, 9, 28)),
            ("Rabat Pulse", "DJ Atlas Wave", "Electro", "00:03:18", date(2025, 1, 9)),
            ("Street Verse", "DJ Atlas Wave", "Hip-Hop", "00:02:58", date(2024, 3, 22)),
        ]
        created = 0
        for title, artist, genre, duration_text, release_date in tracks:
            h, m, s = [int(part) for part in duration_text.split(":")]
            _, was_created = Musique.objects.get_or_create(
                titre=title,
                artiste=artists[artist],
                defaults={
                    "genre": genres[genre],
                    "duree": timedelta(hours=h, minutes=m, seconds=s),
                    "date_sortie": release_date,
                    "description": "Titre ajoute pour tester la bibliotheque MelodyLib.",
                },
            )
            created += int(was_created)
        self.stdout.write(self.style.SUCCESS(f"Seed termine: {created} nouveau(x) titre(s)."))
