from django.urls import path
from . import views

urlpatterns = [
    path('my-skills/', views.my_skills, name='my_skills'),
    path('add-skill-teach/', views.add_skill_can_teach, name='add_skill_can_teach'),
    path('add-skill-learn/', views.add_skill_want_to_learn, name='add_skill_want_to_learn'),
    path('delete-skill-teach/<int:pk>/', views.delete_skill_can_teach, name='delete_skill_can_teach'),
    path('delete-skill-learn/<int:pk>/', views.delete_skill_want_to_learn, name='delete_skill_want_to_learn'),
    path('search/', views.skill_search, name='skill_search'),
    path('browse/', views.skill_search, name='browse_skills'),  # Alias for backward compatibility
]