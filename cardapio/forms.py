from django import forms
from django.apps import apps

from .models import Categoria, Produto


class CategoriaForm(forms.ModelForm):
    class Meta:
        model = Categoria
        fields = ["nome", "descricao"]
        labels = {
            "nome": "Nome",
            "descricao": "Descrição",
        }
        widgets = {
            "nome": forms.TextInput(attrs={"class": "form-control"}),
            "descricao": forms.Textarea(
                attrs={"class": "form-control", "rows": 4}
            ),
        }


class ProdutoForm(forms.ModelForm):
    class Meta:
        model = Produto
        fields = [
            "nome",
            "descricao",
            "preco",
            "quantidade_pecas",
            "foto",
            "disponivel",
            "categoria",
        ]
        labels = {
            "nome": "Nome",
            "descricao": "Descrição",
            "preco": "Preço",
            "quantidade_pecas": "Quantidade de peças",
            "foto": "Foto",
            "disponivel": "Disponível",
            "categoria": "Categoria",
        }
        widgets = {
            "nome": forms.TextInput(attrs={"class": "form-control"}),
            "descricao": forms.Textarea(
                attrs={"class": "form-control", "rows": 4}
            ),
            "preco": forms.NumberInput(
                attrs={"class": "form-control", "step": "0.01"}
            ),
            "quantidade_pecas": forms.NumberInput(
                attrs={"class": "form-control", "min": "0"}
            ),
            "foto": forms.ClearableFileInput(
                attrs={"class": "form-control", "accept": "image/*"}
            ),
            "disponivel": forms.CheckboxInput(
                attrs={"class": "form-check-input"}
            ),
            "categoria": forms.Select(attrs={"class": "form-select"}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        ingrediente_model = apps.get_model("ingredientes", "Ingrediente")
        self.fields["ingredientes"] = forms.ModelMultipleChoiceField(
            queryset=ingrediente_model.objects.all(),
            required=False,
            widget=forms.SelectMultiple(attrs={"class": "form-select"}),
        )

    def save(self, commit=True):
        produto = super().save(commit=commit)
        if commit:
            produto.ingredientes.set(self.cleaned_data["ingredientes"])
        return produto
