from django import forms

from questions import models


class ProductForm(forms.ModelForm):
    class Meta:
        model = models.Product
        fields = ['product_name']
        widgets = {
            'product_name': forms.TextInput(attrs={
                'placeholder': 'Adicione o nome do produto aqui...',
            }),
        }
