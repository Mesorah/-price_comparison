from django.shortcuts import render

from . import forms, models


def home(request):
    products = models.Product.objects.all()

    if request.method == 'POST':
        form = forms.QuestionsForms(request.POST)
        print('############################', request.GET)

        if form.is_valid():
            company_name = form.cleaned_data['company_name']
            product_price = form.cleaned_data['product_price']

            company = models.Company.objects.create(
                company_name=company_name, product_price=product_price
            )

            company.product_name.set(products)

            form.save(commit=False)
        else:
            print('invalido', request.GET)

    else:
        form = forms.QuestionsForms()

    return render(
        request, 'form.html', context={
            'title': 'Forms', 'form': form,
            'products': products
        }
    )
