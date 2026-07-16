# pages/urls.py
from django.urls import path

from .views import home_page_view, AboutPAgeView

urlpatterns = [
    path("about/", AboutPAgeView.as_view(), name="about"),
    path("", home_page_view, name="home")
]
