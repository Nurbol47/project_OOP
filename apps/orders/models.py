from django.db import models
from django.conf import settings
from django.contrib.auth import get_user_model
from apps.books.models import *


class Order(models.Model):
    CHOICES_DELIVERY = (
        ('delivery', 'доставка'),
        ('pickup', 'самовызов'),
    )

    PAYMENT_CHOICES = (
        ('cash', 'наличный'),
        ('card', 'карта'),
    )

    STATUS_CHOICES = (
        ('new', 'новый'),
        ('processed', 'обработан'),
        ('sent', 'отправлен'),
        ('delivered', 'доставлен'),
        ('canceled', 'отменен'),
    )

    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, verbose_name="Пользователь")
    order_number = models.IntegerField("Уникальный номер", unique=True)
    first_name = models.CharField("Имя", max_length=100)
    last_name = models.CharField("Фамилия", max_length=100, null=True, blank=True)
    email = models.EmailField("Почта", null=True, blank=True)
    phone = models.CharField("Телефон", max_length=14)
    address = models.CharField("Адрес", max_length=150)
    city = models.CharField("Город", max_length=150, null=True, blank=True)
    postal_code = models.CharField("Почтовый индекс", max_length=150)
    delivery_method = models.CharField("Метод доставки", max_length=8, choices=CHOICES_DELIVERY, default='pickup')
    payment_method = models.CharField("Способ оплаты", max_length=4, choices=PAYMENT_CHOICES, default='card')
    status = models.CharField("Статус", max_length=9, choices=STATUS_CHOICES, default='new')
    total_price = models.DecimalField("Общая сумма", max_digits=10, decimal_places=2)
    create_at = models.DateTimeField("Дата создания", auto_now_add=True)
    update_at = models.DateTimeField("Последнее обновление", auto_now=True)
    notes = models.TextField("Примечание", null=True, blank=True)

    def __str__(self):
        return f"Заказ №{self.order_number} ({self.status})"

    class Meta:
        verbose_name = "Заказ"
        verbose_name_plural = "Заказы"


class OrderItem(models.Model):

    order = models.ForeignKey(Order, on_delete=models.CASCADE, verbose_name="Заказ")
    book = models.ForeignKey(Book, on_delete=models.CASCADE, verbose_name="Книга")
    quantity = models.IntegerField("Кол-во")
    price = models.DecimalField("Цена на момент заказа", max_digits=10, decimal_places=2)

    def __str__(self):
        return f"Заказ №{self.order.order_number} | {self.book.title} x {self.quantity}"

    class Meta:
        verbose_name = "Позиция заказа"
        verbose_name_plural = "Позиции заказов"