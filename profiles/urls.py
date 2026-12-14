from django.urls import path

from . import views

app_name = "profiles"

urlpatterns = [
    path("", views.index, name="index"),
    path("profile/", views.refresh_profile, name="refresh"),
    path("users/", views.adult_users, name="users"),
]
