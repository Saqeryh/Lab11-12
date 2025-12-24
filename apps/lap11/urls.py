from django.urls import path
from . import views

urlpatterns = [
    # Task 1
    path('students/', views.student_list, name='student_list'),
    path('students/add/', views.student_create, name='student_create'),
    path('students/<int:pk>/edit/', views.student_update, name='student_update'),
    path('students/<int:pk>/delete/', views.student_delete, name='student_delete'),

    # Task 2
    path('students2/', views.student2_list, name='student2_list'),
    path('students2/add/', views.student2_create, name='student2_create'),

    # Task 3
    path('profiles/', views.profile_list, name='profile_list'),
    path('profiles/add/', views.profile_create, name='profile_create'),

    # Lab 12 URLs
    path('users/register/', views.register_view, name='register_view'),
    path('users/login/', views.login_view, name='login_view'),
    path('users/logout/', views.logout_view, name='logout_view'),
]