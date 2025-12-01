from django.contrib import admin
from .models import Actor, Movie, MovieActor

class MovieActorInline(admin.TabularInline):
    """Встроенное отображение актеров в форме редактирования фильма"""
    model = MovieActor
    extra = 1  # Количество пустых форм для добавления новых актеров

@admin.register(Actor)
class ActorAdmin(admin.ModelAdmin):
    """Настройка отображения актеров в админ-панели"""
    list_display = ['name']  # Поля которые отображаются в списке
    search_fields = ['name']  # Поля по которым можно искать

@admin.register(Movie)
class MovieAdmin(admin.ModelAdmin):
    """Настройка отображения фильмов в админ-панели"""
    list_display = ['title', 'year', 'director', 'is_top']  # Поля в списке
    list_filter = ['year', 'is_top']  # Фильтры справа
    search_fields = ['title', 'director']  # Поля для поиска
    inlines = [MovieActorInline]  # Встроенные формы для актеров

@admin.register(MovieActor)
class MovieActorAdmin(admin.ModelAdmin):
    """Настройка отображения связи фильм-актер в админ-панели"""
    list_display = ['movie', 'actor']  # Поля в списке