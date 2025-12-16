from django.shortcuts import render
from rest_framework import generics
from .serializers import OrderSerializer, OrderItemSerializer
from .models import Order, OrderItem


class OrderView(generics.ListAPIView):
    queryset = Order.objects.all()
    serializer_class = OrderSerializer


class OrderItemView(generics.ListAPIView):
    queryset = OrderItem.objects.all()
    serializer_class = OrderItemSerializer
