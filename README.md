# HomeFix API + Frontend

HomeFix - qurilish materiallari, quote, order va delivery uchun full-stack loyiha.

## Stack

- Django + DRF + JWT
- React + Vite
- PostgreSQL
- Gunicorn
- Nginx
- Docker Compose

## Local development

Backend:

```bash
cd /home/eshmuminovjavohir/VS/start_up/homefix
../venv/bin/python manage.py migrate
../venv/bin/python manage.py seed_homefix
../venv/bin/python manage.py runserver
```

Frontend:

```bash
cd /home/eshmuminovjavohir/VS/start_up/homefix/frontend
export PATH=/home/eshmuminovjavohir/VS/start_up/.local-node/bin:$PATH
npm install
npm run dev
```

## Demo seller

- Email: `seller@homefix.uz`
- Password: `Seller123!`

## Production deploy with Docker

1. Environment fayl yarating:

```bash
cd /home/eshmuminovjavohir/VS/start_up/homefix
cp .env.example .env
```

2. `.env` ichida quyilarni o'zgartiring:

- `DJANGO_SECRET_KEY`
- `DJANGO_ALLOWED_HOSTS`
- `DJANGO_CSRF_TRUSTED_ORIGINS`
- `DB_PASSWORD`
- kerak bo'lsa secure cookie flaglar

3. Build va run:

```bash
docker compose up -d --build
```

4. Tekshirish:

- Frontend: `http://YOUR_SERVER_IP/`
- API health: `http://YOUR_SERVER_IP/api/health/`

5. Demo data kerak bo'lsa:

```bash
docker compose exec backend python manage.py seed_homefix
```

6. Superuser yaratish:

```bash
docker compose exec backend python manage.py createsuperuser
```

## Deploy structure

- [`docker-compose.yml`](/home/eshmuminovjavohir/VS/start_up/homefix/docker-compose.yml)
- [`deploy/backend/Dockerfile`](/home/eshmuminovjavohir/VS/start_up/homefix/deploy/backend/Dockerfile)
- [`deploy/backend/entrypoint.sh`](/home/eshmuminovjavohir/VS/start_up/homefix/deploy/backend/entrypoint.sh)
- [`deploy/frontend/Dockerfile`](/home/eshmuminovjavohir/VS/start_up/homefix/deploy/frontend/Dockerfile)
- [`deploy/frontend/nginx.conf`](/home/eshmuminovjavohir/VS/start_up/homefix/deploy/frontend/nginx.conf)
- [`.env.example`](/home/eshmuminovjavohir/VS/start_up/homefix/.env.example)
