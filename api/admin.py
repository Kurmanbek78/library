from django.contrib import admin

from .models import Category, Author, Book, Reader


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('id', 'name')
    search_fields = ('name', 'description')


@admin.register(Author)
class AuthorAdmin(admin.ModelAdmin):
    list_display = ('id', 'full_name', 'country', 'birth_year')
    list_filter = ('country',)
    search_fields = ('full_name', 'country', 'bio')


@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = ('id', 'title', 'author', 'category', 'published_year', 'available_copies', 'total_copies')
    list_filter = ('category', 'author', 'published_year')
    search_fields = ('title', 'isbn', 'author__full_name')


@admin.register(Reader)
class ReaderAdmin(admin.ModelAdmin):
    list_display = ('id', 'full_name', 'email', 'phone', 'registered_at')
    list_filter = ('registered_at',)
    search_fields = ('full_name', 'email', 'phone')
    filter_horizontal = ('favorite_books',)
