
from django.contrib import admin
from django.urls import path, include

from apps.bookmodule import views

urlpatterns = [
    path('', views.bookmodule, name='bookmodule'),
]
