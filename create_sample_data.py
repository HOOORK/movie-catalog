# create_sample_data.py
import os
import django

# Настройка Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'movie_catalog.settings')
django.setup()

from movies.models import Movie, Actor, MovieActor


def create_sample_data():
    # Очистка старых данных
    MovieActor.objects.all().delete()
    Movie.objects.all().delete()
    Actor.objects.all().delete()

    # Актеры
    actors = [
        "Том Хэнкс",
        "Леонардо ДиКаприо",
        "Мэрил Стрип",
        "Роберт Де Ниро",
        "Морган Фриман",
        "Тим Роббинс"
    ]

    actor_objects = {}
    for name in actors:
        actor = Actor.objects.create(name=name)
        actor_objects[name] = actor
        print(f"Создан актер: {name}")

    # Фильмы
    movies_data = [
        {
            'title': 'Форрест Гамп',
            'year': 1994,
            'director': 'Роберт Земекис',
            'description': 'История человека с низким IQ, который стал свидетелем ключевых событий американской истории.',
            'is_top': True,
            'actors': ['Том Хэнкс', 'Мэрил Стрип']
        },
        {
            'title': 'Титаник',
            'year': 1997,
            'director': 'Джеймс Кэмерон',
            'description': 'Молодые влюбленные оказываются на борту обреченного лайнера.',
            'is_top': True,
            'actors': ['Леонардо ДиКаприо']
        },
        {
            'title': 'Крестный отец',
            'year': 1972,
            'director': 'Фрэнсис Форд Коппола',
            'description': 'Эпическая история сицилийской мафиозной семьи Корлеоне.',
            'is_top': True,
            'actors': ['Роберт Де Ниро']
        },
        {
            'title': 'Побег из Шоушенка',
            'year': 1994,
            'director': 'Фрэнк Дарабонт',
            'description': 'Два заключенных заводят дружбу, находя утешение и искупление через сострадание.',
            'is_top': False,
            'actors': ['Морган Фриман', 'Тим Роббинс']
        }
    ]

    for movie_info in movies_data:
        movie = Movie.objects.create(
            title=movie_info['title'],
            year=movie_info['year'],
            director=movie_info['director'],
            description=movie_info['description'],
            is_top=movie_info['is_top']
        )
        print(f"Создан фильм: {movie.title}")

        # Связываем с актерами
        for actor_name in movie_info['actors']:
            MovieActor.objects.create(
                movie=movie,
                actor=actor_objects[actor_name]
            )
            print(f"  - связан с: {actor_name}")

    print(f"\n✅ Создано:")
    print(f"   Фильмы: {Movie.objects.count()}")
    print(f"   Актеры: {Actor.objects.count()}")
    print(f"   Связи: {MovieActor.objects.count()}")


if __name__ == '__main__':
    create_sample_data()