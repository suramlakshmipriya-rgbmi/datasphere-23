
from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),

    path('module1/', views.module1, name='module1'),
    path('module2/', views.module2, name='module2'),

    path('register/', views.register, name='register'),
    path('login/', views.user_login, name='login'),
    path('logout/', views.user_logout, name='logout'),
    path('dashboard/', views.dashboard, name='dashboard'),
]
