from django import forms


class ProductForm(forms.Form):
    product_name = forms.CharField()
