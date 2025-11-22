from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),

    # On inclut toutes les URLs de l’application courriels
    path('', include('courriels.urls')),
]
