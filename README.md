# Library API

Учебный REST API для библиотеки на Django + Django REST Framework.

## Модели
- `Category` — категории (жанры) книг.
- `Author` — авторы книг.
- `Book` — книги (связи `ForeignKey` с `Author` и `Category`).
- `Reader` — читатели (связь `ManyToManyField` с `Book` для избранных книг).

## Возможности
- CRUD через `ModelViewSet` и `DefaultRouter`.
- Фильтрация (`django-filter`) и поиск (`SearchFilter`).
- Валидация входящих данных (включая проверку ISBN, года и количества доступных экземпляров).
- Документация Swagger UI на `/swagger/`.
- Все модели зарегистрированы в Django Admin (`/admin/`).

## Установка и запуск (Windows PowerShell)

```powershell
# 1. Активировать виртуальное окружение
.\.venv\Scripts\Activate.ps1

# 2. (Если окружение создаётся с нуля) установить зависимости
pip install -r requirements.txt

# 3. Применить миграции
python manage.py migrate

# 4. Заполнить базу тестовыми данными
python manage.py seed

# 5. Запустить тесты
python manage.py test

# 6. Запустить сервер разработки
python manage.py runserver
```

## Полезные адреса
- API: `http://127.0.0.1:8000/api/`
- Swagger UI: `http://127.0.0.1:8000/swagger/`
- OpenAPI-схема: `http://127.0.0.1:8000/api/schema/`
- Админ-панель: `http://127.0.0.1:8000/admin/`

## Основные endpoints
- `/api/categories/` (поиск: `search`)
- `/api/authors/` (фильтры: `country`, `birth_year`; поиск: `search`)
- `/api/books/` (фильтры: `author`, `category`, `published_year`; поиск: `search`)
- `/api/readers/` (фильтр: `registered_at`; поиск: `search`)
