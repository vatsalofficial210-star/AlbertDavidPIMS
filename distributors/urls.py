from django.urls import path

from . import views

app_name = 'distributors'

urlpatterns = [
    path('', views.distributor_portal, name='index'),
]
