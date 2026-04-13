# Backend

## 🚀 Tech Stack
- **Framework:** Django (ASGI with Daphne)
- **Database:** PostgreSQL
- **Caching/Queue:** Redis
- **Task Runner:** Celery
- **Containerization:** Docker & Docker Compose

## 🛠️ Installation & Setup

### 1. Prerequisites
Ensure you have **Docker** and **Docker Compose** installed on your machine.

### 2. Environment Variables
The system uses the following environment variables (defaults are set in `docker-compose.yml`):
- `POSTGRES_DB`, `POSTGRES_USER`, `POSTGRES_PASSWORD`
- `REDIS_URL`, `CELERY_BROKER_URL`


### 3. Launch the Services
Run the following command to build and start the infrastructure:
```bash

docker-compose up --build -d
```
### Necessary bash commands

```bash

docker-compose exec daphne python manage.py makemigrations core
docker-compose exec daphne python manage.py migrate
docker-compose exec daphne python manage.py createsuperuser
```
