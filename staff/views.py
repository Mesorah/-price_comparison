from django.contrib import messages
from django.shortcuts import redirect, render

from . import forms


def create_form_product(request):
    if request.method == 'POST':
        form = forms.ProductForm(request.POST)

        if form.is_valid():
            form.save()

            messages.success(request, "Produto criado com sucesso!")

            return redirect('staff:create_form')

    else:
        form = forms.ProductForm()

    return render(request, 'create_form.html', context={
        'title': 'Admin', 'form': form
    })
