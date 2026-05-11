from django.urls import path

from . import views

app_name = "music"

urlpatterns = [
    path("", views.dashboard, name="dashboard"),
    path("musiques/", views.musique_list, name="musique_list"),
    path("musiques/ajouter/", views.MusiqueCreateView.as_view(), name="musique_create"),
    path("musiques/<int:pk>/", views.MusiqueDetailView.as_view(), name="musique_detail"),
    path("musiques/<int:pk>/modifier/", views.MusiqueUpdateView.as_view(), name="musique_update"),
    path("musiques/<int:pk>/supprimer/", views.MusiqueDeleteView.as_view(), name="musique_delete"),
    path("artistes/", views.ArtisteListView.as_view(), name="artiste_list"),
    path("artistes/ajouter/", views.ArtisteCreateView.as_view(), name="artiste_create"),
    path("artistes/<int:pk>/", views.ArtisteDetailView.as_view(), name="artiste_detail"),
    path("artistes/<int:pk>/modifier/", views.ArtisteUpdateView.as_view(), name="artiste_update"),
    path("artistes/<int:pk>/supprimer/", views.ArtisteDeleteView.as_view(), name="artiste_delete"),
    path("genres/", views.GenreListView.as_view(), name="genre_list"),
    path("genres/ajouter/", views.GenreCreateView.as_view(), name="genre_create"),
    path("genres/<int:pk>/", views.GenreDetailView.as_view(), name="genre_detail"),
    path("genres/<int:pk>/modifier/", views.GenreUpdateView.as_view(), name="genre_update"),
    path("genres/<int:pk>/supprimer/", views.GenreDeleteView.as_view(), name="genre_delete"),
]
