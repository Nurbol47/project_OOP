from django.urls import path
from .views import *


urlpatterns = [
    path('user/', UserView.as_view()),
    path('userprofile/', UserProfileView.as_view()),
    path('address/', AddressView.as_view()),
    path('wishlist/', WishlistView.as_view()),
]