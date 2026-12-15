from django.urls import path

from . import views


urlpatterns = [
    path("", views.entry, name="index"),
    path("es/", views.index, {"lang": "es"}, name="home_es"),
    path("en/", views.index, {"lang": "en"}, name="home_en"),
    path("es/proyectos/yellow-airline/", views.case, {"lang": "es"}, name="case_es"),
    path("en/projects/yellow-airline/", views.case, {"lang": "en"}, name="case_en"),
    path("backend/", views.legacy_projects, name="backend_projects"),
    path("websites/", views.legacy_projects, name="websites_projects"),
    path("games/", views.legacy_projects, name="games_projects"),
    path("sitemap.xml", views.sitemap, name="sitemap"),
    path("robots.txt", views.robots, name="robots"),
]
