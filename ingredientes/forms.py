from django import forms
from .models import Ingrediente


class IngredienteForm(forms.ModelForm):
    class Meta:
        model = Ingrediente
        fields = ['nome', 'alergeno', 'disponivel']
        widgets = {
            'nome': forms.TextInput(attrs={'class': 'form-control'}),
            'alergeno': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
            'disponivel': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
        }
