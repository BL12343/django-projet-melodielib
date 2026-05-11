from collections import defaultdict
from datetime import timedelta

from django.contrib import messages
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.db.models import Count, Q
from django.db.models.deletion import ProtectedError
from django.shortcuts import redirect, render
from django.urls import reverse_lazy
from django.views.generic import (
    CreateView,
    DeleteView,
    DetailView,
    ListView,
    UpdateView,
)

from .forms import ArtisteForm, GenreForm, MusiqueForm
from .models import Artiste, Genre, Musique


SORT_OPTIONS = {
    "recent": ("-date_sortie", "titre"),
    "oldest": ("date_sortie", "titre"),
    "title": ("titre",),
    "artist": ("artiste__nom_artiste", "titre"),
}


class StaffRequiredMixin(LoginRequiredMixin, UserPassesTestMixin):
    def test_func(self):
        return self.request.user.is_staff


def _music_queryset(request):
    queryset = Musique.objects.select_related("artiste", "genre")
    query = request.GET.get("q", "").strip()
    genre_id = request.GET.get("genre", "").strip()
    sort = request.GET.get("sort", "recent")

    if query:
        queryset = queryset.filter(
            Q(titre__icontains=query) | Q(artiste__nom_artiste__icontains=query)
        )

    if genre_id:
        queryset = queryset.filter(genre_id=genre_id)

    queryset = queryset.order_by(*SORT_OPTIONS.get(sort, SORT_OPTIONS["recent"]))
    return queryset, query, genre_id, sort


def _prepare_tracks(tracks):
    tracks = list(tracks)
    max_seconds = max((int(track.duree.total_seconds()) for track in tracks), default=1)
    for track in tracks:
        seconds = int(track.duree.total_seconds())
        track.duration_percent = max(4, round((seconds / max_seconds) * 100))
    return tracks


def _summarize(tracks):
    total_duration = sum((track.duree for track in tracks), timedelta())
    artists = defaultdict(lambda: {"label": "", "count": 0, "duration": timedelta()})
    years = defaultdict(lambda: {"label": "", "count": 0, "duration": timedelta()})

    for track in tracks:
        artist_key = track.artiste_id
        artists[artist_key]["label"] = track.artiste.nom_artiste
        artists[artist_key]["count"] += 1
        artists[artist_key]["duration"] += track.duree

        year_key = track.date_sortie.year
        years[year_key]["label"] = str(year_key)
        years[year_key]["count"] += 1
        years[year_key]["duration"] += track.duree

    return {
        "total_duration": total_duration,
        "track_count": len(tracks),
        "by_artist": sorted(artists.values(), key=lambda item: item["label"]),
        "by_year": sorted(years.values(), key=lambda item: item["label"], reverse=True),
    }


def dashboard(request):
    musiques = Musique.objects.select_related("artiste", "genre").order_by("-date_sortie")
    latest = _prepare_tracks(musiques[:6])
    all_tracks = list(musiques)
    stats = _summarize(all_tracks)
    genre_stats = Genre.objects.annotate(track_count=Count("musiques")).order_by("nom_genre")
    artist_count = Artiste.objects.count()
    return render(
        request,
        "music/dashboard.html",
        {
            "latest": latest,
            "stats": stats,
            "genre_stats": genre_stats,
            "artist_count": artist_count,
        },
    )


def musique_list(request):
    queryset, query, genre_id, sort = _music_queryset(request)
    tracks = _prepare_tracks(queryset)
    selected_ids = set(request.GET.getlist("selected"))
    selected_tracks = [
        track for track in tracks if str(track.pk) in selected_ids
    ] if selected_ids else tracks

    return render(
        request,
        "music/musique_list.html",
        {
            "musiques": tracks,
            "genres": Genre.objects.all(),
            "query": query,
            "selected_genre": genre_id,
            "selected_ids": selected_ids,
            "sort": sort,
            "stats": _summarize(selected_tracks),
        },
    )


class MusiqueDetailView(DetailView):
    model = Musique
    template_name = "music/musique_detail.html"
    context_object_name = "musique"


class MusiqueCreateView(StaffRequiredMixin, CreateView):
    model = Musique
    form_class = MusiqueForm
    template_name = "music/musique_form.html"
    success_url = reverse_lazy("music:musique_list")

    def form_valid(self, form):
        messages.success(self.request, "Musique ajoutee avec succes.")
        return super().form_valid(form)


class MusiqueUpdateView(StaffRequiredMixin, UpdateView):
    model = Musique
    form_class = MusiqueForm
    template_name = "music/musique_form.html"
    success_url = reverse_lazy("music:musique_list")

    def form_valid(self, form):
        messages.success(self.request, "Musique modifiee avec succes.")
        return super().form_valid(form)


class MusiqueDeleteView(StaffRequiredMixin, DeleteView):
    model = Musique
    template_name = "music/confirm_delete.html"
    success_url = reverse_lazy("music:musique_list")

    def form_valid(self, form):
        messages.success(self.request, "Musique supprimee avec succes.")
        return super().form_valid(form)


class ArtisteListView(ListView):
    model = Artiste
    template_name = "music/artiste_list.html"
    context_object_name = "artistes"

    def get_queryset(self):
        return Artiste.objects.annotate(track_count=Count("musiques")).order_by("nom_artiste")


class ArtisteDetailView(DetailView):
    model = Artiste
    template_name = "music/artiste_detail.html"
    context_object_name = "artiste"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        musiques = self.object.musiques.select_related("genre", "artiste").order_by("-date_sortie")
        context["musiques"] = _prepare_tracks(musiques)
        context["stats"] = _summarize(context["musiques"])
        return context


class ArtisteCreateView(StaffRequiredMixin, CreateView):
    model = Artiste
    form_class = ArtisteForm
    template_name = "music/artiste_form.html"
    success_url = reverse_lazy("music:artiste_list")

    def form_valid(self, form):
        messages.success(self.request, "Artiste ajoute avec succes.")
        return super().form_valid(form)


class ArtisteUpdateView(StaffRequiredMixin, UpdateView):
    model = Artiste
    form_class = ArtisteForm
    template_name = "music/artiste_form.html"
    success_url = reverse_lazy("music:artiste_list")

    def form_valid(self, form):
        messages.success(self.request, "Artiste modifie avec succes.")
        return super().form_valid(form)


class ArtisteDeleteView(StaffRequiredMixin, DeleteView):
    model = Artiste
    template_name = "music/confirm_delete.html"
    success_url = reverse_lazy("music:artiste_list")

    def form_valid(self, form):
        messages.success(self.request, "Artiste supprime avec succes.")
        return super().form_valid(form)


class GenreListView(ListView):
    model = Genre
    template_name = "music/genre_list.html"
    context_object_name = "genres"

    def get_queryset(self):
        return Genre.objects.annotate(track_count=Count("musiques")).order_by("nom_genre")


class GenreDetailView(DetailView):
    model = Genre
    template_name = "music/genre_detail.html"
    context_object_name = "genre"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        musiques = self.object.musiques.select_related("artiste", "genre").order_by("-date_sortie")
        context["musiques"] = _prepare_tracks(musiques)
        context["stats"] = _summarize(context["musiques"])
        return context


class GenreCreateView(StaffRequiredMixin, CreateView):
    model = Genre
    form_class = GenreForm
    template_name = "music/genre_form.html"
    success_url = reverse_lazy("music:genre_list")

    def form_valid(self, form):
        messages.success(self.request, "Genre ajoute avec succes.")
        return super().form_valid(form)


class GenreUpdateView(StaffRequiredMixin, UpdateView):
    model = Genre
    form_class = GenreForm
    template_name = "music/genre_form.html"
    success_url = reverse_lazy("music:genre_list")

    def form_valid(self, form):
        messages.success(self.request, "Genre modifie avec succes.")
        return super().form_valid(form)


class GenreDeleteView(StaffRequiredMixin, DeleteView):
    model = Genre
    template_name = "music/confirm_delete.html"
    success_url = reverse_lazy("music:genre_list")

    def form_valid(self, form):
        try:
            response = super().form_valid(form)
        except ProtectedError:
            messages.error(
                self.request,
                "Impossible de supprimer ce genre: il est utilise par une ou plusieurs musiques.",
            )
            return redirect(self.get_success_url())
        messages.success(self.request, "Genre supprime avec succes.")
        return response

# Create your views here.
