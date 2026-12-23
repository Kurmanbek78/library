from rest_framework import status
from rest_framework.test import APITestCase

from .models import Category, Author, Book, Reader


class LibraryAPITests(APITestCase):
    """Тесты CRUD, валидации, поиска и фильтрации для API библиотеки."""

    def setUp(self):
        self.cat_classic = Category.objects.create(
            name='Классика',
            description='Классическая литература',
        )
        self.cat_scifi = Category.objects.create(
            name='Фантастика',
            description='Научная фантастика',
        )

        self.author_tolstoy = Author.objects.create(
            full_name='Лев Толстой',
            country='Россия',
            birth_year=1828,
            bio='Классик мировой литературы',
        )
        self.author_asimov = Author.objects.create(
            full_name='Айзек Азимов',
            country='США',
            birth_year=1920,
            bio='Автор научной фантастики',
        )

        self.book_war = Book.objects.create(
            title='Война и мир',
            author=self.author_tolstoy,
            category=self.cat_classic,
            isbn='978-5-17-123456-7',
            published_year=1869,
            total_copies=5,
            available_copies=3,
            description='Роман-эпопея',
        )
        self.book_foundation = Book.objects.create(
            title='Основание',
            author=self.author_asimov,
            category=self.cat_scifi,
            isbn='978-5-04-112233-4',
            published_year=1951,
            total_copies=4,
            available_copies=4,
            description='Космическая сага',
        )

        self.reader = Reader.objects.create(
            full_name='Соколова Алина Олеговна',
            email='alina@example.com',
            phone='+7 701 444 55 66',
        )
        self.reader.favorite_books.add(self.book_war)

    # 1. Список (GET): 200
    def test_list_endpoints_return_200(self):
        for url in [
            '/api/categories/',
            '/api/authors/',
            '/api/books/',
            '/api/readers/',
        ]:
            response = self.client.get(url)
            self.assertEqual(response.status_code, status.HTTP_200_OK, msg=f'Ошибка на {url}')
            self.assertIsInstance(response.data, list)

    # 2. Создание (POST): 201
    def test_create_book_and_reader_201(self):
        book_payload = {
            'title': 'Я, робот',
            'author': self.author_asimov.id,
            'category': self.cat_scifi.id,
            'isbn': '978-5-04-556677-8',
            'published_year': 1950,
            'total_copies': 3,
            'available_copies': 3,
            'description': 'Сборник рассказов о роботах',
        }
        book_resp = self.client.post('/api/books/', book_payload, format='json')
        self.assertEqual(book_resp.status_code, status.HTTP_201_CREATED)
        self.assertEqual(book_resp.data['title'], 'Я, робот')

        reader_payload = {
            'full_name': 'Иванов Сергей',
            'email': 'sergey@example.com',
            'phone': '+7 705 111 22 33',
            'favorite_books': [self.book_foundation.id],
        }
        reader_resp = self.client.post('/api/readers/', reader_payload, format='json')
        self.assertEqual(reader_resp.status_code, status.HTTP_201_CREATED)
        self.assertEqual(reader_resp.data['email'], 'sergey@example.com')

    # 3. Получение по ID: 200
    def test_retrieve_by_id_200(self):
        response = self.client.get(f'/api/books/{self.book_war.id}/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['title'], 'Война и мир')

    # 4. Полное изменение (PUT): 200
    def test_full_update_put_200(self):
        payload = {
            'name': 'Мировая классика',
            'description': 'Обновлённое описание категории',
        }
        response = self.client.put(
            f'/api/categories/{self.cat_classic.id}/',
            payload,
            format='json',
        )
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['name'], 'Мировая классика')

    # 5. Частичное изменение (PATCH): 200
    def test_partial_update_patch_200(self):
        response = self.client.patch(
            f'/api/books/{self.book_war.id}/',
            {'available_copies': 2},
            format='json',
        )
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['available_copies'], 2)

    # 6. Удаление (DELETE): 204
    def test_delete_204(self):
        response = self.client.delete(f'/api/readers/{self.reader.id}/')
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertFalse(Reader.objects.filter(id=self.reader.id).exists())

    # 7. Несуществующий ID: 404
    def test_nonexistent_id_404(self):
        response = self.client.get('/api/books/999999/')
        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)

    # 8. Некорректные данные: 400
    def test_invalid_data_400(self):
        # Некорректный ISBN и available_copies > total_copies
        bad_book = {
            'title': 'Ошибочная книга',
            'author': self.author_asimov.id,
            'category': self.cat_scifi.id,
            'isbn': 'INVALID-ISBN',
            'published_year': 2999,
            'total_copies': 2,
            'available_copies': 5,
        }
        response = self.client.post('/api/books/', bad_book, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

        # available_copies больше total_copies при PATCH
        bad_patch = self.client.patch(
            f'/api/books/{self.book_war.id}/',
            {'available_copies': 99},
            format='json',
        )
        self.assertEqual(bad_patch.status_code, status.HTTP_400_BAD_REQUEST)

    # 9. Без обязательных полей: 400
    def test_missing_required_fields_400(self):
        response = self.client.post('/api/books/', {}, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        for field in ['title', 'author', 'category', 'isbn', 'published_year']:
            self.assertIn(field, response.data)

    # 10. Поиск и фильтрация: в ответе только подходящие записи
    def test_search_and_filter(self):
        # Фильтр книг по категории
        filter_resp = self.client.get(f'/api/books/?category={self.cat_scifi.id}')
        self.assertEqual(filter_resp.status_code, status.HTTP_200_OK)
        self.assertEqual(len(filter_resp.data), 1)
        self.assertEqual(filter_resp.data[0]['id'], self.book_foundation.id)

        # Поиск книг по названию
        search_resp = self.client.get('/api/books/?search=Война')
        self.assertEqual(search_resp.status_code, status.HTTP_200_OK)
        self.assertEqual(len(search_resp.data), 1)
        self.assertEqual(search_resp.data[0]['id'], self.book_war.id)

        # Фильтр авторов по стране
        author_filter = self.client.get('/api/authors/?country=США')
        self.assertEqual(author_filter.status_code, status.HTTP_200_OK)
        self.assertEqual(len(author_filter.data), 1)
        self.assertEqual(author_filter.data[0]['id'], self.author_asimov.id)
