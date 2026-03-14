from django.urls import path
from . import views

urlpatterns = [
    path('', views.zakat_calculator, name='zakat_calculator'),
]