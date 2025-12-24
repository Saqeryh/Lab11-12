
from django.contrib import admin
from django.urls import path, include

from apps.bookmodule import views

urlpatterns = [
    path('', views.bookmodule, name='bookmodule'),
    path('lab9/task1/', views.task1, name='task1'),
    path('lab9/task2', views.task2, name='task2'),
    path('lab9/task3', views.task3, name='task3'),
    path('lab9/task4', views.task4, name='task4'),
    path('lab9/task5', views.task5, name='task5'),
    path('lab9/task6', views.task6, name='task6'),
]
