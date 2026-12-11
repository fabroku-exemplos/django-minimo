from django.contrib import admin
from django.urls import path

from core.views import inicio, saude

urlpatterns = [
    path('', inicio),
    path('saude/', saude),
    path('admin/', admin.site.urls),
]
