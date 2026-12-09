from django.urls import path

from . import views

app_name = 'questions'

urlpatterns = [
    path('s/<uuid:token>/', views.home, name='home'),
    path('thanks/', views.thanks, name='thanks')
]
