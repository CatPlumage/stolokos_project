# Stolokos — система учёта товаров и оформления заказов обуви

Учебный проект: десктопное приложение на Python (PyQt6) и PostgreSQL для просмотра каталога обуви, оформления заказов и управления пунктами выдачи.

## Возможности
- просмотр каталога моделей обуви с ценой, скидкой (>15% выделяется цветом) и количеством пар на складе;
- сортировка, фильтрация и поиск товаров;
- авторизация пользователей с разграничением прав (гость, клиент, менеджер, администратор);
- управление товарами и заказами.

## Требования
- Python 3.13+
- PostgreSQL 14+
- зависимости из файла `requirements.txt`

## Установка и запуск
1. Клонировать репозиторий: `git clone https://github.com/CatPlumage/stolokos_project.git`
2. Создать окружение и установить зависимости: `python -m venv .venv`, `source .venv/bin/activate`, `pip install -r requirements.txt`
3. Скопировать `.env.example` в `.env` (или `config.ini.example` в `config.ini`) и указать параметры подключения к PostgreSQL.
4. Запустить приложение: `python main.py`

## Структура репозитория
- `crud/` — модули работы с данными
- `database/` — модели ORM, подключение и скрипты импорта
- `excel/` — исходные файлы импорта
- `images/` — изображения товаров и `picture.png`
- `ui/` и `user_interface/` — интерфейс PyQt6
- `interactive-documentation/` — документация и ER-диаграмма

## Автор
Сидорова З. В., группа ПКС-44

## База данных и ER-диаграмма
ER-диаграмма базы данных `stolokos_db` находится в файле `interactive-documentation/images/db-schema.png`.
Основные таблицы: `roles`, `users`, `categories`, `manufacturers`, `suppliers`, `products`, `order_statuses`, `pickup_points`, `orders`, `order_details`.
