from django.db import models
from django.conf import settings
from django.contrib.auth.models import AbstractUser
from apps.books.models import *



class User(AbstractUser):
    
    email = models.EmailField("Почта", unique=True, null=True, blank=True)

    USERNAME_FIELD = 'username'
    REQUIRED_FIELDS = ['email']

    def __str__(self):
        return self.username

    class Meta:
        verbose_name = "Пользователь (кастом)"
        verbose_name_plural = "Пользователи (кастомы)"
    

class UserProfile(models.Model):
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, verbose_name="Пользователь")
    phone = models.CharField("Телефон", max_length=14)
    avatar = models.ImageField("Аватар", upload_to="avatar/")
    birth = models.DateField("Дата рождения", null=True, blank=True)
    bio = models.TextField("Биография", null=True, blank=True)

    def __str__(self):
        return f"Профиль: {self.user.username}"

    class Meta:
        verbose_name = "Пользователь (профиль)"
        verbose_name_plural = "Пользователи (профили)"


class Address(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name="Пользователь")
    title = models.CharField("Адрес", max_length=100, null=True, blank=True)
    full_address = models.CharField("Полный адресс", max_length=200, null=True, blank=True)
    city = models.CharField("Город", max_length=100, null=True, blank=True)
    postal_code = models.CharField("Почтовый индекс", max_length=100, null=True, blank=True)
    is_default = models.BooleanField("Адрес по умолчанию", default=False)
    create_at = models.DateTimeField("Дата добавления", auto_now_add=True)

    def __str__(self):
        return f"Адрес: {self.user.username} - {self.city}"

    class Meta:
        verbose_name = "Адрес"
        verbose_name_plural = "Адреса"


class Wishlist(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name="Пользователь")
    book = models.ForeignKey(Book, on_delete=models.CASCADE, verbose_name="Книга")
    added_at = models.DateTimeField("Дата добавление", auto_now_add=True)

    def __str__(self):
        return f"Избранное: {self.user.username} - {self.book.title}"

    class Meta:
        verbose_name = "Избранный"
        verbose_name_plural = "Избранные"
        unique_together = ('user', 'book')
    