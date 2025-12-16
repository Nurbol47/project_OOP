from django.shortcuts import render
from rest_framework import generics
from .serializers import *


class UserView(generics.ListAPIView):
    queryset = User.objects.all()
    serializer_class = UserSerializer


class UserProfileView(generics.ListAPIView):
    queryset = UserProfile.objects.all()
    serializer_class = UserProfileSerializer


class AddressView(generics.ListAPIView):
    queryset = Address.objects.all()
    serializer_class = AddressSerializer


class WishlistView(generics.ListAPIView):
    queryset = Wishlist.objects.all()
    serializer_class = WishlistSerializer
