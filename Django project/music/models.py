from datetime import timedelta

from django.core.exceptions import ValidationError
from django.db import models


def positive_duration(value):
    if value <= timedelta(0):
        raise ValidationError("La duree doit etre positive.")


def format_duration(value):
    total_seconds = int(value.total_seconds())
    minutes, seconds = divmod(total_seconds, 60)
    hours, minutes = divmod(minutes, 60)
    if hours:
        return f"{hours}:{minutes:02d}:{seconds:02d}"
    return f"{minutes}:{seconds:02d}"


class Artiste(models.Model):
    nom_artiste = models.CharField(max_length=120, unique=True)
    biographie = models.TextField(blank=True)
    nationalite = models.CharField(max_length=80, blank=True)

    class Meta:
        ordering = ["nom_artiste"]
        verbose_name = "Artiste"
        verbose_name_plural = "Artistes"

    def __str__(self):
        return self.nom_artiste


class Genre(models.Model):
    nom_genre = models.CharField(max_length=80, unique=True)

    class Meta:
        ordering = ["nom_genre"]
        verbose_name = "Genre"
        verbose_name_plural = "Genres"

    def __str__(self):
        return self.nom_genre


class Musique(models.Model):
    titre = models.CharField(max_length=160)
    artiste = models.ForeignKey(
        Artiste,
        on_delete=models.CASCADE,
        related_name="musiques",
    )
    genre = models.ForeignKey(
        Genre,
        on_delete=models.PROTECT,
        related_name="musiques",
    )
    duree = models.DurationField(validators=[positive_duration])
    date_sortie = models.DateField()
    description = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-date_sortie", "titre"]
        verbose_name = "Musique"
        verbose_name_plural = "Musiques"
        constraints = [
            models.UniqueConstraint(
                fields=["titre", "artiste"],
                name="unique_music_title_by_artist",
            )
        ]

    def __str__(self):
        return f"{self.titre} - {self.artiste}"

    @property
    def duree_affichee(self):
        return format_duration(self.duree)

# Create your models here.
