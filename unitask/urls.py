from django.contrib import admin
from django.urls import path
from tareas.views import inicio

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', inicio, name='inicio'),
]