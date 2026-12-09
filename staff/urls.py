from django.urls import path

from . import views

app_name = 'staff'

urlpatterns = [
    path('', views.list_all_sessions, name='list_all_sessions'),
    path(
        'create/', views.create_session_question,
        name='create_session_question'
    ),
    path('form/', views.create_form_product, name='create_form'),
    path('session/<int:id>/', views.view_session, name='view_session'),
]
