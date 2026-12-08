from django.urls import path

from . import views

app_name = 'staff'

urlpatterns = [
    path('', views.create_form_product, name='create_form')
]
