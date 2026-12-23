import re
from django.utils import timezone
from rest_framework import serializers

from .models import Category, Author, Book, Reader


def validate_phone_number(value):
    """Простая проверка номера телефона."""
    cleaned = value.strip()
    if not re.fullmatch(r'[\d\s+\-()]+', cleaned):
        raise serializers.ValidationError('Телефон содержит недопустимые символы.')
    digits = re.sub(r'\D', '', cleaned)
    if len(digits) < 7 or len(digits) > 15:
        raise serializers.ValidationError('Телефон должен содержать от 7 до 15 цифр.')
    return cleaned


class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ['id', 'name', 'description']

    def validate_name(self, value):
        value = value.strip()
        if len(value) < 2:
            raise serializers.ValidationError('Название категории должно быть не короче 2 символов.')
        return value


class AuthorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Author
        fields = ['id', 'full_name', 'country', 'birth_year', 'bio']

    def validate_full_name(self, value):
        value = value.strip()
        if len(value) < 2:
            raise serializers.ValidationError('Имя автора должно быть не короче 2 символов.')
        return value

    def validate_birth_year(self, value):
        if value is not None:
            current_year = timezone.localdate().year
            if value < 1 or value > current_year:
                raise serializers.ValidationError(
                    f'Год рождения должен быть от 1 до {current_year}.'
                )
        return value


class BookSerializer(serializers.ModelSerializer):
    author_name = serializers.CharField(source='author.full_name', read_only=True)
    category_name = serializers.CharField(source='category.name', read_only=True)

    class Meta:
        model = Book
        fields = [
            'id',
            'title',
            'author',
            'author_name',
            'category',
            'category_name',
            'isbn',
            'published_year',
            'total_copies',
            'available_copies',
            'description',
        ]

    def validate_title(self, value):
        value = value.strip()
        if not value:
            raise serializers.ValidationError('Укажите название книги.')
        return value

    def validate_isbn(self, value):
        cleaned = value.strip()
        if not re.fullmatch(r'[\d\-]+', cleaned):
            raise serializers.ValidationError('ISBN может содержать только цифры и дефисы.')
        digits = re.sub(r'\D', '', cleaned)
        if len(digits) not in (10, 13):
            raise serializers.ValidationError('ISBN должен содержать 10 или 13 цифр.')
        return cleaned

    def validate_published_year(self, value):
        current_year = timezone.localdate().year
        if value < 1400 or value > current_year:
            raise serializers.ValidationError(
                f'Год издания должен быть от 1400 до {current_year}.'
            )
        return value

    def validate_total_copies(self, value):
        if value < 1:
            raise serializers.ValidationError('Количество экземпляров должно быть не меньше 1.')
        return value

    def validate(self, attrs):
        total = attrs.get('total_copies', getattr(self.instance, 'total_copies', 1))
        available = attrs.get('available_copies', getattr(self.instance, 'available_copies', total))
        if available > total:
            raise serializers.ValidationError(
                {'available_copies': 'Доступных экземпляров не может быть больше общего количества.'}
            )
        return attrs


class ReaderSerializer(serializers.ModelSerializer):
    class Meta:
        model = Reader
        fields = [
            'id',
            'full_name',
            'email',
            'phone',
            'registered_at',
            'favorite_books',
        ]
        read_only_fields = ['registered_at']

    def validate_full_name(self, value):
        value = value.strip()
        if len(value) < 2:
            raise serializers.ValidationError('ФИО читателя должно быть не короче 2 символов.')
        return value

    def validate_phone(self, value):
        return validate_phone_number(value)
