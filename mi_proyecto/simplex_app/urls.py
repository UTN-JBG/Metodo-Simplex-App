from django.urls import path

from . import views

urlpatterns = [
    path('', views.simplex_solver, name="simplex_home"),
]
