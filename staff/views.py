from django.contrib import messages
from django.shortcuts import redirect, render

from questions.models import Product

from . import forms
from .models import SessionQuestion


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


def create_session_question(request):
    products = Product.objects.all()

    if request.method == 'POST':
        product_ids = request.POST.getlist('selected_products')
        session_question_name = request.POST.get('session_name')

        session_question, _ = SessionQuestion.objects.get_or_create(
            name=session_question_name
        )

        session_question.products.add(*product_ids)

    return render(request, 'session_question.html', context={
        'title': 'Admin', 'products': products
    })
