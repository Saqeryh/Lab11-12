from django.urls import path
from apps.about import views

urlpatterns = [
    path('', views.aboutt, name='aboutt'),
    path('books/simple/query', views.simple_query, name='simple_query'),
    path('books/complex/query', views.lookup_query, name='complex_query'),
    path('books/lab8/task1', views.task1, name='task1'),
    path('lab8/task2', views.task2, name='task2'),
    path('lab8/task3', views.task3, name='task3'),
    path('lab8/task4', views.task4, name='task4'),
    path('lab8/task5', views.task5, name='task5'),
    path('lab8/task6', views.task6, name='task6'),
    path('lab8/task7', views.task7, name='task7'),
    path('lab9_part1/listbooks', views.list_books, name='list_books'),
    path('lab9_part1/addbook', views.add_book, name='add_book'),
    path('lab9_part1/editbook/<int:id>', views.edit_book, name='edit_book'),
    path('lab9_part1/deletebook/<int:id>', views.delete_book, name='delete_book'),
   
]