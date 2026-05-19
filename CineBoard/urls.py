from django.urls import path
from . import views

urlpatterns = [
    path('', views.MovieListView.as_view(), name='movie_list'),
    path('movie/<int:pk>/', views.MovieDetailView.as_view(), name='movie_detail'),

    path('movie/add/', views.MovieCreateView.as_view(), name='movie_add'),
    path('movie/<int:pk>/edit/', views.MovieUpdateView.as_view(), name='movie_edit'),
    path('movie/<int:pk>/delete/', views.MovieDeleteView.as_view(), name='movie_delete'),

    path('genre/<int:pk>/', views.GenreListView.as_view(), name='genre_list'),

    path('movie/<int:pk>/comment/', views.CommentCreateView.as_view(), name='comment_create'),

    path('movie/<int:pk>/vip/', views.VIPSeatsCreateView.as_view(), name='vip_create'),
]
