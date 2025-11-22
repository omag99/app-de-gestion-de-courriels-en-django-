from django.contrib import admin
from django.urls import path
from django.contrib.auth import views as auth_views
from courriels import views

urlpatterns = [
    path('admin/', admin.site.urls),

    # Page de login
    path("login/", auth_views.LoginView.as_view(template_name="login.html"), name="login"),

    # Dashboard
    path('', views.dashboard, name="dashboard"),

    # Courriers
    path('courriers/entrants/', views.courriers_entrants, name="courriers_entrants"),
    path('courriers/sortants/', views.courriers_sortants, name="courriers_sortants"),
]
