from django import forms

from . import models


class QuestionsForms(forms.ModelForm):
    class Meta:
        model = models.Company
        fields = ['company_name', 'product_price']
