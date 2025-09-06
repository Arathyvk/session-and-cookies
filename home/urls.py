from django.urls import path
from . import views

urlpatterns = [
    
    path('login/', views.login, name='login'),
    path('welcome/', views.welcome, name='welcome'),
    path('logout/', views.logout, name='logout'),
    path('counter/', views.visit_counter, name='visit_counter'),
]
