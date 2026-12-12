from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('gallery/', views.gallery, name='gallery'),
    path('gallery/<int:pk>/', views.game_detail, name='game_detail'),
    path('taskboard/', views.taskboard, name='taskboard'),
    path('api/games/', views.api_games, name='api_games'),
    path('api/tasks/', views.tasks_collection, name='api_tasks'),
    path('api/tasks/<int:pk>/', views.task_detail, name='api_task_detail'),
]