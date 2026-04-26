from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('register/', views.register, name='register'),
    path('create/', views.create_record, name='create'),
    path('view/<int:pk>', views.view_record, name='view'),
    path('update/<int:pk>', views.update_record, name='update'),
    path('login', views.my_login, name='login'),
    path('logout', views.my_logout, name='logout'),
    path('delete/<int:pk>', views.delete_record, name='delete'),
]
