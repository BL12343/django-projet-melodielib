from datetime import date, timedelta

from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse

from .models import Artiste, Genre, Musique


class MelodyLibTests(TestCase):
    def setUp(self):
        self.artist = Artiste.objects.create(nom_artiste="Nora Atlas", nationalite="Maroc")
        self.genre_pop = Genre.objects.create(nom_genre="Pop")
        self.genre_jazz = Genre.objects.create(nom_genre="Jazz")
        self.track = Musique.objects.create(
            titre="Casablanca Lights",
            artiste=self.artist,
            genre=self.genre_pop,
            duree=timedelta(minutes=3, seconds=42),
            date_sortie=date(2025, 4, 12),
        )
        Musique.objects.create(
            titre="Blue Medina",
            artiste=self.artist,
            genre=self.genre_jazz,
            duree=timedelta(minutes=6, seconds=24),
            date_sortie=date(2022, 2, 4),
        )

    def test_duration_display(self):
        self.assertEqual(self.track.duree_affichee, "3:42")

    def test_music_list_search_and_filter(self):
        response = self.client.get(
            reverse("music:musique_list"),
            {"q": "casa", "genre": self.genre_pop.pk},
        )
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Casablanca Lights")
        self.assertNotContains(response, "Blue Medina")

    def test_selected_playlist_stats(self):
        response = self.client.get(
            reverse("music:musique_list"),
            {"selected": [self.track.pk]},
        )
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "1 titre")
        self.assertContains(response, "3:42")

    def test_staff_can_open_create_form(self):
        user = get_user_model().objects.create_user(
            username="curator",
            password="test-pass-123",
            is_staff=True,
        )
        self.client.force_login(user)
        response = self.client.get(reverse("music:musique_create"))
        self.assertEqual(response.status_code, 200)

    def test_anonymous_cannot_open_create_form(self):
        response = self.client.get(reverse("music:musique_create"))
        self.assertEqual(response.status_code, 302)

    def test_artist_detail_shows_artist_tracks(self):
        response = self.client.get(reverse("music:artiste_detail", args=[self.artist.pk]))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Nora Atlas")
        self.assertContains(response, "Casablanca Lights")
        self.assertContains(response, "Blue Medina")

    def test_genre_detail_shows_genre_tracks(self):
        response = self.client.get(reverse("music:genre_detail", args=[self.genre_pop.pk]))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Pop")
        self.assertContains(response, "Casablanca Lights")
        self.assertNotContains(response, "Blue Medina")

    def test_staff_can_open_all_crud_create_forms(self):
        user = get_user_model().objects.create_user(
            username="admin2",
            password="test-pass-123",
            is_staff=True,
        )
        self.client.force_login(user)
        for route in ["musique_create", "artiste_create", "genre_create"]:
            response = self.client.get(reverse(f"music:{route}"))
            self.assertEqual(response.status_code, 200)

# Create your tests here.
