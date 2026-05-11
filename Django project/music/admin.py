from django.contrib import admin

from .models import Artiste, Genre, Musique


@admin.register(Artiste)
class ArtisteAdmin(admin.ModelAdmin):
    list_display = ("nom_artiste", "nationalite", "nombre_musiques")
    search_fields = ("nom_artiste", "nationalite")

    @admin.display(description="Titres")
    def nombre_musiques(self, obj):
        return obj.musiques.count()


@admin.register(Genre)
class GenreAdmin(admin.ModelAdmin):
    list_display = ("nom_genre", "nombre_musiques")
    search_fields = ("nom_genre",)

    @admin.display(description="Titres")
    def nombre_musiques(self, obj):
        return obj.musiques.count()


@admin.register(Musique)
class MusiqueAdmin(admin.ModelAdmin):
    list_display = ("titre", "artiste", "genre", "duree_affichee", "date_sortie")
    list_filter = ("genre", "date_sortie")
    search_fields = ("titre", "artiste__nom_artiste")
    autocomplete_fields = ("artiste", "genre")
    date_hierarchy = "date_sortie"
    ordering = ("-date_sortie", "titre")

# Register your models here.
