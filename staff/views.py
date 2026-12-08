from django.shortcuts import render

from . import forms


def create_form_product(request):
    if request.method == 'POST':
        form = forms.ProductForm(request.POST)

        if form.is_valid():
            form.save()

    else:
        form = forms.ProductForm()

    return render(request, 'create_form.html', context={
        'title': 'Admin', 'form': form
    })
