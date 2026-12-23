from django.db import models


class Category(models.Model):
    """Категория (жанр) книг."""

    name = models.CharField('Название', max_length=120, unique=True)
    description = models.TextField('Описание', blank=True)

    class Meta:
        verbose_name = 'Категория'
        verbose_name_plural = 'Категории'
        ordering = ['id']

    def __str__(self):
        return self.name


class Author(models.Model):
    """Автор книг."""

    full_name = models.CharField('ФИО', max_length=150)
    country = models.CharField('Страна', max_length=100, blank=True)
    birth_year = models.PositiveIntegerField('Год рождения', null=True, blank=True)
    bio = models.TextField('Биография', blank=True)

    class Meta:
        verbose_name = 'Автор'
        verbose_name_plural = 'Авторы'
        ordering = ['id']

    def __str__(self):
        return self.full_name


class Book(models.Model):
    """Книга в библиотеке."""

    title = models.CharField('Название', max_length=200)
    author = models.ForeignKey(
        Author,
        on_delete=models.CASCADE,
        related_name='books',
        verbose_name='Автор',
    )
    category = models.ForeignKey(
        Category,
        on_delete=models.PROTECT,
        related_name='books',
        verbose_name='Категория',
    )
    isbn = models.CharField('ISBN', max_length=20, unique=True)
    published_year = models.PositiveIntegerField('Год издания')
    total_copies = models.PositiveIntegerField('Всего экземпляров', default=1)
    available_copies = models.PositiveIntegerField('Доступно экземпляров', default=1)
    description = models.TextField('Описание', blank=True)

    class Meta:
        verbose_name = 'Книга'
        verbose_name_plural = 'Книги'
        ordering = ['id']

    def __str__(self):
        return f'{self.title} ({self.author})'


class Reader(models.Model):
    """Читатель библиотеки."""

    full_name = models.CharField('ФИО', max_length=150)
    email = models.EmailField('Email', unique=True)
    phone = models.CharField('Телефон', max_length=30)
    registered_at = models.DateField('Дата регистрации', auto_now_add=True)
    favorite_books = models.ManyToManyField(
        Book,
        blank=True,
        related_name='readers',
        verbose_name='Избранные книги',
    )

    class Meta:
        verbose_name = 'Читатель'
        verbose_name_plural = 'Читатели'
        ordering = ['id']

    def __str__(self):
        return self.full_name
