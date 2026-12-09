from django.urls import path

from . import views

app_name = 'staff'

urlpatterns = [
    path('', views.create_session_question, name='create_session_question'),
    path('form/', views.create_form_product, name='create_form'),
]
