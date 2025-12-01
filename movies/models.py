from django.db import models


class Actor(models.Model):
    """Модель для хранения информации об актерах"""
    name = models.CharField(max_length=100, verbose_name="Имя актера")

    def __str__(self):
        """Строковое представление объекта для админ-панели"""
        return self.name

    class Meta:
        """Метаданные модели"""
        verbose_name = "Актер"  # Человеко-читаемое имя в единственном числе
        verbose_name_plural = "Актеры"  # Человеко-читаемое имя во множественном числе


class Movie(models.Model):
    """Основная модель для хранения информации о фильмах"""

    # Поле для названия фильма (максимальная длина - 200 символов)
    title = models.CharField(max_length=200, verbose_name="Название фильма")

    # Поле для постера (изображение будет сохраняться в папку posters/)
    poster = models.ImageField(
        upload_to='posters/',
        verbose_name="Постер",
        blank=True,
        null=True  # Разрешаем пустое значение
    )

    # Поле для года выхода фильма
    year = models.IntegerField(verbose_name="Год выхода")

    # Поле для имени режиссера
    director = models.CharField(max_length=100, verbose_name="Режиссер")

    # Поле для описания фильма (текст без ограничения длины)
    description = models.TextField(verbose_name="Описание")

    # Булево поле - отмечаем, входит ли фильм в топ-5
    is_top = models.BooleanField(default=False, verbose_name="Входит в топ-5")

    # Связь многие-ко-многим с актерами через промежуточную модель MovieActor
    actors = models.ManyToManyField(
        Actor,
        through='MovieActor',
        verbose_name="Актеры"
    )

    def __str__(self):
        """Строковое представление: 'Название (Год)'"""
        return f"{self.title} ({self.year})"

    class Meta:
        """Метаданные модели"""
        verbose_name = "Фильм"
        verbose_name_plural = "Фильмы"


class MovieActor(models.Model):
    """Промежуточная модель для связи фильмов и актеров"""

    # Связь с фильмом: при удалении фильма удалятся все связанные записи
    movie = models.ForeignKey(Movie, on_delete=models.CASCADE)

    # Связь с актером: при удалении актера удалятся все связанные записи
    actor = models.ForeignKey(Actor, on_delete=models.CASCADE)

    class Meta:
        """Метаданные модели"""
        verbose_name = "Актер в фильме"
        verbose_name_plural = "Актеры в фильмах"