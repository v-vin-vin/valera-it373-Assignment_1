from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),  # Sample home URL; remove if not needed
    path('about/', views.about, name='about'),
]