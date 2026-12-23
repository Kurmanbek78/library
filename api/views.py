from django_filters.rest_framework import DjangoFilterBackend
from rest_framework import viewsets
from rest_framework.filters import SearchFilter

from .models import Category, Author, Book, Reader
from .serializers import (
    CategorySerializer,
    AuthorSerializer,
    BookSerializer,
    ReaderSerializer,
)


class CategoryViewSet(viewsets.ModelViewSet):
    """CRUD для категорий книг."""

    queryset = Category.objects.all()
    serializer_class = CategorySerializer
    filter_backends = [DjangoFilterBackend, SearchFilter]
    search_fields = ['name', 'description']


class AuthorViewSet(viewsets.ModelViewSet):
    """CRUD для авторов."""

    queryset = Author.objects.all()
    serializer_class = AuthorSerializer
    filter_backends = [DjangoFilterBackend, SearchFilter]
    filterset_fields = ['country', 'birth_year']
    search_fields = ['full_name', 'country', 'bio']


class BookViewSet(viewsets.ModelViewSet):
    """CRUD для книг."""

    queryset = Book.objects.select_related('author', 'category').all()
    serializer_class = BookSerializer
    filter_backends = [DjangoFilterBackend, SearchFilter]
    filterset_fields = ['author', 'category', 'published_year']
    search_fields = ['title', 'isbn', 'description', 'author__full_name', 'category__name']


class ReaderViewSet(viewsets.ModelViewSet):
    """CRUD для читателей."""

    queryset = Reader.objects.prefetch_related('favorite_books').all()
    serializer_class = ReaderSerializer
    filter_backends = [DjangoFilterBackend, SearchFilter]
    filterset_fields = ['registered_at']
    search_fields = ['full_name', 'email', 'phone']
