from django import forms

from .models import Artiste, Genre, Musique


class BootstrapModelForm(forms.ModelForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            css_class = field.widget.attrs.get("class", "")
            field.widget.attrs["class"] = f"{css_class} form-control".strip()


class ArtisteForm(BootstrapModelForm):
    class Meta:
        model = Artiste
        fields = ["nom_artiste", "nationalite", "biographie"]
        widgets = {
            "biographie": forms.Textarea(attrs={"rows": 4}),
        }


class GenreForm(BootstrapModelForm):
    class Meta:
        model = Genre
        fields = ["nom_genre"]


class MusiqueForm(BootstrapModelForm):
    class Meta:
        model = Musique
        fields = ["titre", "artiste", "genre", "duree", "date_sortie", "description"]
        widgets = {
            "date_sortie": forms.DateInput(attrs={"type": "date"}),
            "duree": forms.TextInput(attrs={"placeholder": "00:03:45"}),
            "description": forms.Textarea(attrs={"rows": 4}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field_name in ["artiste", "genre"]:
            self.fields[field_name].widget.attrs["class"] = "form-select"
