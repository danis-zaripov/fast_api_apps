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


Task Manager API 


1. Описание проекта
Task Manager API — это REST API-приложение для управления списком задач (ToDo). Приложение разработано на Python с использованием FastAPI и SQLite.

Оно позволяет создавать, просматривать, редактировать и удалять задачи.

2. Используемые технологии
Python 3.11 — язык программирования.

FastAPI — создание REST API.

SQLite — хранение данных.

Docker — контейнеризация приложения.

Uvicorn — запуск веб-сервера.

3. Основные возможности
Приложение поддерживает CRUD-операции:

Создание новой задачи.

Получение списка всех задач.

Получение задачи по ID.

Изменение информации о задаче.

Удаление задачи.

4. API endpoints
Метод

Endpoint

Описание

POST

/tasks

Создать задачу

GET

/tasks

Получить все задачи

GET

/tasks/{task_id}

Получить задачу по ID

PUT

/tasks/{task_id}

Обновить задачу

DELETE

/tasks/{task_id}

Удалить задачу

5. Структура задачи
Каждая задача содержит следующие поля:

id — уникальный идентификатор.

title — название задачи.

description — описание задачи.

completed — статус выполнения (true/false).

6. Запуск приложения через Docker
Сборка Docker-образа:


bash
docker build -t task-manager .
Запуск контейнера:


bash
docker run -d -p 80:80 -v todo_data:/app/data --name task-app task-manager
7. Документация API
После запуска приложения интерактивная документация Swagger доступна по адресу:

http://localhost/docs

Через Swagger можно выполнять запросы к API и проверять работу всех функций.

8. Хранение данных
Данные хранятся в SQLite-базе данных tasks.db.

Для сохранения данных при перезапуске контейнера используется Docker Volume, подключённый к директории /app/data.


9. Примеры использования API

Для проверки работы приложения можно использовать Swagger UI, доступный по адресу http://localhost/docs.

Пример создания задачи

POST /tasks

Запрос:

json
{
  "title": "Learn Python",
  "description": "Study FastAPI",
  "completed": false
}


Ответ:

json
{
  "id": 1,
  "title": "Learn Python",
  "description": "Study FastAPI",
  "completed": false
}

Пример получения всех задач

GET /tasks

Ответ:

json
[
  {
    "id": 1,
    "title": "Learn Python",
    "description": "Study FastAPI",
    "completed": false
  }
]

Пример обновления задачи

PUT /tasks/1

Запрос:

json
{
  "title": "Learn FastAPI",
  "description": "Complete the project",
  "completed": true
}


Ответ:

json
{
  "id": 1,
  "title": "Learn FastAPI",
  "description": "Complete the project",
  "completed": true
}

Пример удаления задачи

DELETE /tasks/1

Ответ: 204 No Content.

Обработка ошибок

Если задача с указанным ID не существует, API возвращает:

json
{
  "detail": "Task not found"
}


HTTP-статус: 404 Not Found.

Все примеры можно выполнить через Swagger UI или с помощью HTTP-клиента.
