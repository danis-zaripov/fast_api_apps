URL Shortener

Простой сервис сокращения ссылок на Python с использованием FastAPI и SQLite.

Возможности
Создание коротких ссылок.
Перенаправление на исходный URL.
Получение информации о ссылках.
Хранение данных в SQLite.
Запуск приложения через Docker.
Технологии
Python 3.11
FastAPI
SQLite
Uvicorn
Docker
Локальный запуск
Клонировать репозиторий:
bash
git clone https://github.com/danis-zaripov/fast_api_apps.git
cd YOUR_REPOSITORY

Установить зависимости:
bash
pip install -r url_shortener/requirements.txt

Запустить приложение:
bash
cd url_shortener
uvicorn main:app --reload


Документация API: http://localhost:8000/docs

Запуск через Docker
Собрать образ:
bash
docker build -t shorturl-service:latest url_shortener/

Запустить контейнер:
bash
docker run -d -p 8001:80 -v shorturl_data:/app/data daniszaripov/shorturl-service:latest 


Документация API: http://localhost:8001/docs

API
Метод	Эндпоинт	Описание
POST	/shorten	Создание короткой ссылки
GET	/stats/{short_id}	Информация о ссылке
GET	/{short_id}	Перенаправление
Пример запроса

POST /shorten

json
{
  "url": "https://vk.ru"
}


Ответ:

json
{
  "short_id": "1pTXSU",
  "full_url": "https://vk.ru"
}
