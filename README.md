# Docker Django REST API

Упаковано в Docker контейнер с использованием SQLite3 и переменных окружения.

## Сборка образа

```bash
docker build -t docker-django .

docker run -d -p 8000:8000 --name my-django-app \
  -e DJANGO_SECRET_KEY="your-secret-key" \
  -e DJANGO_DEBUG="True" \
  -e DJANGO_ALLOWED_HOSTS="localhost,127.0.0.1" \
  docker-django
