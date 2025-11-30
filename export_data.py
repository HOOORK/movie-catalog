# export_data.py
import os
import django
import json

# Настройка Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'movie_catalog.settings')
django.setup()

from movies.models import Movie, Actor, MovieActor
from django.contrib.auth.models import User
from django.core import serializers


# Экспорт данных с правильной кодировкой
def export_data():
    print("Экспортируем данные movies...")

    # Экспорт фильмов
    movies_data = serializers.serialize('json', Movie.objects.all(), indent=2, ensure_ascii=False)
    with open('movies_data_fixed.json', 'w', encoding='utf-8') as f:
        f.write(movies_data)

    # Экспорт актеров
    actors_data = serializers.serialize('json', Actor.objects.all(), indent=2, ensure_ascii=False)
    with open('actors_data_fixed.json', 'w', encoding='utf-8') as f:
        f.write(actors_data)

    # Экспорт пользователей
    users_data = serializers.serialize('json', User.objects.all(), indent=2, ensure_ascii=False)
    with open('users_data_fixed.json', 'w', encoding='utf-8') as f:
        f.write(users_data)

    print("✅ Данные экспортированы в файлы:")
    print("   - movies_data_fixed.json")
    print("   - actors_data_fixed.json")
    print("   - users_data_fixed.json")


if __name__ == '__main__':
    export_data()