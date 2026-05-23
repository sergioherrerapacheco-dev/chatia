from django.urls import path
from .views import home, help_view, profile_view, settings_view

urlpatterns = [
    path("", home, name="home"),
    path("help/", help_view, name="help"),
    path("profile/", profile_view, name="profile"),
    path("settings/", settings_view, name="settings"), 
]
