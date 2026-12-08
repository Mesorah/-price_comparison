from django import forms

from questions import models


class ProductForm(forms.ModelForm):
    class Meta:
        model = models.Product
        fields = ['product_name']
