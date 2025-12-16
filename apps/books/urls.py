from django.urls import path
from .views import *


urlpatterns = [
    path('category/', CategoryView.as_view()),
    path('author/', AuthorView.as_view()),
    path('publisher/', PublisherView.as_view()),
    path('book/', BookView.as_view()),
    path('review/', ReviewView.as_view()),
]