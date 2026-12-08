from django import forms

from . import models


class QuestionsForms(forms.ModelForm):
    class Meta:
        model = models.Products
        fields = ['company_name', 'product_name', 'product_price']
