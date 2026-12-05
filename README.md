# Auth Service

Сервис аутентификации на Django + DRF + SimpleJWT + drf-spectacular.

## Запуск
```bash
python3 -m venv venv && source venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
python manage.py makemigrations users
python manage.py migrate
python manage.py runserver
```

## Эндпоинты
| Метод | URL | Описание |
|---|---|---|
| POST | /api/auth/register/ | регистрация (email, password, password_confirm) |
| POST | /api/auth/login/ | логин, возвращает access + refresh |
| POST | /api/auth/refresh/ | новый access (refresh ротируется) |
| POST | /api/auth/logout/ | refresh в blacklist (нужен Bearer access) |

Документация: `/api/docs/` (Swagger), `/api/redoc/`, схема `/api/schema/`.

Тесты: `python manage.py test`
