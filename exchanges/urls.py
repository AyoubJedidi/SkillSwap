from django.urls import path
from . import views

urlpatterns = [
    path('create/<str:username>/', views.create_exchange_request, name='create_exchange_request'),
    path('my-exchanges/', views.my_exchanges, name='my_exchanges'),
    path('detail/<int:pk>/', views.exchange_detail, name='exchange_detail'),
    path('accept/<int:pk>/', views.accept_exchange, name='accept_exchange'),
    path('reject/<int:pk>/', views.reject_exchange, name='reject_exchange'),
    path('complete/<int:pk>/', views.complete_exchange, name='complete_exchange'),
    path('review/<int:pk>/', views.leave_review, name='leave_review'),
]