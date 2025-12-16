from django.contrib import admin
from .models import *


@admin.register(User)
class UserAdmin(admin.ModelAdmin):
    list_display = ['username', 'email', 'is_active']
    search_fields = ['username', 'email']


@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
    list_display = ['get_username', 'phone', 'birth']
    search_fields = ['user__username']

    def get_username(self, obj):
        return odj.user.username

    get_username.short_description = "Логин пользователя"


@admin.register(Address)
class AddressAdmin(admin.ModelAdmin):
    list_display = ['get_username', 'title', 'city', 'is_default', 'create_at']
    search_fields = ['user__username', 'title', 'city', 'create_at']

    def get_username(self, obj):
        return obj.user.username

    get_username.short_description = "Имя (адрес)"


@admin.register(Wishlist)
class WishlistAdmin(admin.ModelAdmin):
    list_display = ['get_username', 'get_title_book', 'added_at']
    search_fields = ['user__username', 'book__title', 'added_at']

    def get_username(self, obj):
        return obj.user.username

    get_username.short_description = "Имя (избранные)"

    def get_title_book(self, obj):
        return obj.book.title

    get_title_book.short_description = "Название книги"