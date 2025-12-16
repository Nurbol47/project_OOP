from django.contrib import admin
from .models import Category, Author, Publisher, Book, Review


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['category_title', 'description', 'image']
    search_fields = ['name']


@admin.register(Author)
class AuthorAdmin(admin.ModelAdmin):
    list_display = ['name', 'bio', 'photo', 'birth_date']
    search_fields = ['name', 'birth_date']


@admin.register(Publisher)
class PublisherAdmin(admin.ModelAdmin):
    list_display = ['name', 'country', 'website', 'description']
    search_fields = ['name', 'country']


@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    # Книга
    list_display = ['title', 'get_authors', 'get_category', 'is_available', 'get_publisher', 'price', 'language', 'create_at']
    search_fields = ['title', 'price', 'create_at']

    def get_authors(self, obj):
        return ", ".join([author.name for author in obj.authors.all()])

    get_authors.short_description = "Автор (книги)"

    def get_category(self, obj):
        return obj.category.category_title

    get_category.short_description = "Категория (книги)"

    def get_publisher(self, obj):
        return obj.publisher.name 

    get_publisher.short_description = "Издательство (книги)"


@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    # Отзыв
    list_display = ['get_book_title', 'get_user_username', 'rating', 'create_at', 'is_approved']
    search_fields = ['book__title', 'user__username', 'rating', 'is_approved']

    def get_book_title(self, obj):
        return obj.book.title

    get_book_title.short_description = "Заголовок (отзыв)"

    def get_user_username(self, obj):
        return obj.user.username

    get_user_username.short_description = "Логин (отзыв)"