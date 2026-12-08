from django.http import HttpResponse
from django.shortcuts import render

from . import forms


def home(request):
    if request.method == 'POST':
        form = forms.QuestionsForms(request.POST)

        if form.is_valid():
            form.save()
            return HttpResponse('foi')

    else:
        form = forms.QuestionsForms()
        print('oi', form)

    return render(
        request, 'global/base.html', {'title': 'Forms', 'form': form}
    )
