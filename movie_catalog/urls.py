# movie_catalog/urls.py

from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    # Маршрут для админ-панели
    path('admin/', admin.site.urls),

    # Подключаем URL-ы из приложения movies
    # Все URL-ы из movies/urls.py будут доступны по корневому пути
    path('', include('movies.urls')),
]

# В режиме разработки добавляем маршруты для медиа-файлов
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)