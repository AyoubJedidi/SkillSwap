from django.urls import path
from . import views

urlpatterns = [
    path('register/', views.register, name='register'),
    path('profile/<str:username>/', views.profile_view, name='profile'),
    path('profile-edit/', views.profile_edit, name='profile_edit'),
    path('browse/', views.browse_users, name='browse_users'),
]