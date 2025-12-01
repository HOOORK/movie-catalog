from django.urls import path
from . import views

# Определяем маршруты (URL patterns)
urlpatterns = [
    # Главная страница со списком фильмов
    # '' - корневой URL (http://127.0.0.1:8000/)
    path('', views.movie_list, name='movie_list'),

    # Страница детальной информации о фильме
    # movie/<int:movie_id>/ - URL с параметром (ID фильма)
    path('movie/<int:movie_id>/', views.movie_detail, name='movie_detail'),

    # Страница с топ-5 фильмами
    # top/ - URL http://127.0.0.1:8000/top/
    path('top/', views.top_movies, name='top_movies'),
    path('profile/', views.profile_view, name='profile'),
]