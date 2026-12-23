from django.core.management.base import BaseCommand

from api.models import Category, Author, Book, Reader


class Command(BaseCommand):
    help = 'Заполняет базу данных тестовыми записями для library.'

    def handle(self, *args, **options):
        # 1. Категории
        cat_classic, _ = Category.objects.get_or_create(
            name='Классическая литература',
            defaults={'description': 'Произведения, проверенные временем.'},
        )
        cat_scifi, _ = Category.objects.get_or_create(
            name='Научная фантастика',
            defaults={'description': 'Книги о будущем, технологиях и космосе.'},
        )
        cat_programming, _ = Category.objects.get_or_create(
            name='Программирование',
            defaults={'description': 'Учебная и практическая литература по разработке ПО.'},
        )

        # 2. Авторы
        author_tolstoy, _ = Author.objects.get_or_create(
            full_name='Лев Толстой',
            defaults={
                'country': 'Россия',
                'birth_year': 1828,
                'bio': 'Русский писатель и мыслитель.',
            },
        )
        author_asimov, _ = Author.objects.get_or_create(
            full_name='Айзек Азимов',
            defaults={
                'country': 'США',
                'birth_year': 1920,
                'bio': 'Американский писатель-фантаст и популяризатор науки.',
            },
        )
        author_martin, _ = Author.objects.get_or_create(
            full_name='Роберт Мартин',
            defaults={
                'country': 'США',
                'birth_year': 1952,
                'bio': 'Инженер-программист, автор книги «Чистый код».',
            },
        )

        # 3. Книги
        book_war, _ = Book.objects.get_or_create(
            isbn='978-5-17-123456-7',
            defaults={
                'title': 'Война и мир',
                'author': author_tolstoy,
                'category': cat_classic,
                'published_year': 1869,
                'total_copies': 5,
                'available_copies': 3,
                'description': 'Роман-эпопея о российском обществе в эпоху войн против Наполеона.',
            },
        )
        book_foundation, _ = Book.objects.get_or_create(
            isbn='978-5-04-112233-4',
            defaults={
                'title': 'Основание',
                'author': author_asimov,
                'category': cat_scifi,
                'published_year': 1951,
                'total_copies': 4,
                'available_copies': 4,
                'description': 'Начало легендарного цикла о психоистории и Галактической Империи.',
            },
        )
        book_clean_code, _ = Book.objects.get_or_create(
            isbn='978-5-4461-0960-9',
            defaults={
                'title': 'Чистый код',
                'author': author_martin,
                'category': cat_programming,
                'published_year': 2008,
                'total_copies': 6,
                'available_copies': 2,
                'description': 'Создание, анализ и рефакторинг программного кода.',
            },
        )

        # 4. Читатели
        reader_alina, _ = Reader.objects.get_or_create(
            email='alina@example.com',
            defaults={
                'full_name': 'Соколова Алина Олеговна',
                'phone': '+7 701 444 55 66',
            },
        )
        reader_alina.favorite_books.add(book_war, book_clean_code)

        reader_marat, _ = Reader.objects.get_or_create(
            email='marat@example.com',
            defaults={
                'full_name': 'Каримов Марат Серикович',
                'phone': '+7 702 777 88 99',
            },
        )
        reader_marat.favorite_books.add(book_foundation)

        self.stdout.write(self.style.SUCCESS('База данных library успешно заполнена тестовыми данными!'))
