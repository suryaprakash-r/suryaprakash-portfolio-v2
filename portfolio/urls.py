from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("services/", views.services, name="services"),
    path("projects/", views.project_list, name="project_list"),

    path(
        "creative-works/",
        views.creative_works,
        name="creative_works"
    ),

    path(
        "creative-works/<slug:slug>/",
        views.creative_work_detail,
        name="creative_work_detail"
    ),

    path("contact/", views.contact, name="contact"),
]