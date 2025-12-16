from django.urls import path
from .views import OrderView, OrderItemView


urlpatterns = [
    path('order/', OrderView.as_view()),
    path('orderitem/', OrderItemView.as_view()),
]