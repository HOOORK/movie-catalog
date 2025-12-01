from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Movie


def movie_list(request):
    """
    Представление для главной страницы со списком всех фильмов
    """
    # Получаем все фильмы из базы данных, сортируем по году (новые first)
    movies = Movie.objects.all().order_by('-year')

    # Рендерим шаблон и передаем в него список фильмов
    return render(request, 'movies/movie_list.html', {'movies': movies})


def movie_detail(request, movie_id):
    """
    Представление для страницы с детальной информацией о фильме
    movie_id - параметр из URL (например, /movie/1/)
    """
    # Получаем фильм по ID или возвращаем 404 если не найден
    movie = get_object_or_404(Movie, id=movie_id)

    # Рендерим шаблон и передаем в него объект фильма
    return render(request, 'movies/movie_detail.html', {'movie': movie})


def top_movies(request):
    """
    Представление для страницы с топ-5 фильмами
    """
    # Получаем 5 случайных фильмов отмеченных как топовые
    top_movies = Movie.objects.filter(is_top=True).order_by('?')[:5]

    # Рендерим шаблон и передаем в него список топ-фильмов
    return render(request, 'movies/top_movies.html', {'top_movies': top_movies})
def profile_view(request):
    """Страница профиля пользователя"""
    return render(request, 'movies/profile.html', {'user': request.user})