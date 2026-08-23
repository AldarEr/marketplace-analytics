Аналитика маркетплейсов
## Запуск проекта

1. Запустить Docker Desktop
2. Поднять контейнеры:
   cd docker
   docker compose up -d
3. Superset: http://localhost:8088 (admin / admin)
4. Активировать окружение (для Python-скриптов):
   venv\Scripts\Activate.ps1

   # Marketplace Analytics

Аналитический проект на данных бразильского маркетплейса Olist.
Стек: PostgreSQL, Python, Superset, Docker.

## Данные
Brazilian E-Commerce Public Dataset by Olist (Kaggle).
Скачать и распаковать 9 CSV в `data/raw/`.

## Запуск

1. Скопировать `.env.example` в `.env`
2. Поднять инфраструктуру:
   cd docker
   docker compose up -d
3. Создать окружение и поставить зависимости:
   python -m venv venv
   venv\Scripts\Activate.ps1
   pip install -r requirements.txt
4. Загрузить сырые данные:
   python scripts\load_raw.py

Superset: http://localhost:8088 (admin / admin)