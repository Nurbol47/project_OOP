from django.db import models
from django.conf import settings
from django.contrib.auth import get_user_model
from .models import *



class Category(models.Model):
    category_title = models.CharField("Категория", max_length=100)
    slug = models.SlugField(max_length=250, unique=True, db_index=True)
    description = models.TextField("Описание", null=True, blank=True)
    image = models.ImageField("Изображение", null=True, blank=True)

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = "Категория"
        verbose_name_plural = "Категории"



class Author(models.Model):
    name = models.CharField("ФИО автора", max_length=150)
    bio = models.TextField("Биография")
    photo = models.ImageField("Фото автора", upload_to = 'authors/', null=True, blank=True)
    birth_date = models.DateField("Дата рождения")

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = "Автор"
        verbose_name_plural = "Авторы"

    
class Publisher(models.Model): 
    name = models.CharField("Название издательства", max_length=200)
    country = models.CharField("Страна", max_length=200, null=True, blank=True)
    website = models.URLField("Веб-сайт", max_length=200, null=True, blank=True)
    description = models.TextField("Описание издательства", null=True, blank=True)

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = "Издательство"
        verbose_name_plural = "Издательства"


class Book(models.Model):

    title = models.CharField("Заголовок", max_length=300)
    slug = models.SlugField(max_length=300, unique=True, db_index=True)
    authors = models.ManyToManyField(Author, verbose_name="Авторы")
    category = models.ForeignKey(Category, on_delete=models.PROTECT)
    publisher = models.ForeignKey(Publisher, on_delete=models.PROTECT)
    isbn = models.CharField("ISBN код", max_length=13, unique=True)
    description = models.TextField("Описание", null=True, blank=True)
    price = models.DecimalField("Цена", max_digits=10, decimal_places=2)
    discount_price = models.DecimalField("Цена со скидкой", max_digits=10, decimal_places=2, null=True, blank=True)
    pages = models.IntegerField("Страницы")
    language = models.CharField("Язык", max_length=150, null=True, blank=True)
    publication_date = models.DateField("Дата издания", null=True, blank=True)
    cover_image = models.ImageField("Изображение обложки", upload_to='cover_image/', null=True, blank=True)
    stock = models.IntegerField("Количество", default=0)
    views_count = models.IntegerField("Кол-во просмотров", default=0)
    rating = models.FloatField("Рейтинг", default=5.0)
    create_at = models.DateTimeField("Дата добавления", auto_now_add=True)
    update_at = models.DateTimeField("Дата обновления", auto_now=True)

    @property
    def is_available(self):
        """Вычисляемое свойство для проверки доступности на основе запаса."""
        return self.stock > 0

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = "Книга"
        verbose_name_plural = "Книги"


class Review(models.Model):
    """Отзыв"""

    book = models.ForeignKey(Book, on_delete=models.CASCADE, verbose_name="Книга")
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, verbose_name="Пользователь")
    rating = models.PositiveSmallIntegerField("Рейтинг", default=5, null=True, blank=True)
    comment = models.TextField('Комментарий', null=True, blank=True)
    create_at = models.DateTimeField("Дата создания", auto_now_add=True)
    is_approved = models.BooleanField("Одобрен", default=False)
    def __str__(self):
        return f"Отзыв на {self.book.title} от {self.user.username}"

    class Meta:
        verbose_name = "Отзыв"
        verbose_name_plural = "Отзывы"
