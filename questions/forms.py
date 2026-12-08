from django import forms


class QuestionsForms(forms.Form):
    name = forms.CharField(label='name')
