from django.urls import path
from . import views

urlpatterns = [
    path('', views.post_list, name='post_list'),
    path('author/new/', views.add_author, name='add_author'),
    path('posts/', views.post_list, name='post_list'),
    path('post/new/', views.add_post, name='add_post'),
    path('posts/<int:id>/edit/', views.edit_post, name='edit_post'),
    path('posts/<int:id>/delete/', views.delete_post, name='delete_post'),
]