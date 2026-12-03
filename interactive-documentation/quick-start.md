**Разделы документации:**
[Главная](index.md) | [Быстрый старт](quick-start.md) | [Установка и настройка](installation.md) | [Руководство пользователя](user-guide.md) | [Справка](reference.md) | [FAQ](faq.md)

---

# Быстрый старт

Данный раздел позволяет развернуть и запустить приложение **«Stolokos»** на локальной рабочей станции за 5 минут.

> Важно: перед запуском убедитесь, что на компьютере установлены Python 3.13+ и служба PostgreSQL 14+. Подробные требования приведены в разделе [Установка и настройка](installation.md).

## Пошаговый запуск

1. Клонируйте репозиторий проекта и перейдите в корневую папку:
   ```bash
   git clone https://github.com/catplumage/stolokos_project.git
   cd stolokos_project
   ```

2. Создайте и активируйте виртуальное окружение, затем установите зависимости:
   ```bash
   python -m venv venv
   source venv/bin/activate  # для Windows: venv\Scripts\activate
   pip install PyQt6 SQLAlchemy psycopg2-binary python-dotenv pandas openpyxl
   ```

3. Настройте файл `.env` в корне проекта (укажите параметры вашей базы данных `stolokos_db`):
   ```ini
   DB_USER=postgres
   DB_PASSWORD=secure_password
   DB_HOST=localhost
   DB_PORT=5432
   DB_NAME=stolokos_db
   ```

4. Создайте таблицы в PostgreSQL на основе моделей `database/models.py`:
   ```bash
   python -c "from database.db_init import engine; from database.models import Base; Base.metadata.create_all(bind=engine); print('Tables created: OK')"
   ```
   **Назначение команды:** автоматически создает все 10 таблиц схемы БД без ручного ввода SQL. После успешного выполнения в терминале появится строка `Tables created: OK`. Используется при первом развертывании на пустой базе.

5. Запустите графическое приложение:
   ```bash
   python main.py
   ```
   **Ожидаемый результат:** откроется окно авторизации `LoginWindow`.

## Что делать дальше

- Чтобы загрузить тестовые данные из Excel и изучить схему БД, перейдите в [Установка и настройка](installation.md).
- Чтобы ознакомиться с правами ролей и операциями в интерфейсе, откройте [Руководство пользователя](user-guide.md).
- Если при запуске возникла ошибка подключения, проверьте раздел [FAQ](faq.md) или [Справочную информацию](reference.md).

---

[<- Вернуться на главную страницу](index.md)
