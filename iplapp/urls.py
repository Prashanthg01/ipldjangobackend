# backend/iplapp/urls.py
from django.urls import path
from . import views

urlpatterns = [
    path('matchesperyear/', views.matchesperyear, name='matchesperyear'),
    path('teamwinsbyyear/', views.teamwinsbyyear, name='teamwinsbyyear'),
    path('extrarunsperteam/<int:year>/', views.extrarunsperteam, name='extrarunsperteam'),
    path('topeconomicalbowlers/<int:year>/', views.topeconomicalbowlers, name='topeconomicalbowlers'),
    path('matchesplayedvswon/<int:year>/', views.matchesplayedvswon, name='matchesplayedvswon'),
]