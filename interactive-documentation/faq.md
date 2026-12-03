**Разделы документации:**
[Главная](index.md) | [Быстрый старт](quick-start.md) | [Установка и настройка](installation.md) | [Руководство пользователя](user-guide.md) | [Справка](reference.md) | [FAQ](faq.md)

---

# Частые вопросы (FAQ)

<details>
<summary><b>1. Приложение не запускается и выдает ошибку подключения к PostgreSQL</b></summary>

Проверьте, что служба PostgreSQL запущена (`systemctl status postgresql` на Linux или «Службы» в Windows), и убедитесь, что параметры `DB_USER`, `DB_PASSWORD`, `DB_HOST`, `DB_PORT`, `DB_NAME` в файле `.env` совпадают с настройками сервера. Подробнее в разделе [Установка и настройка](installation.md).

</details>

<details>
<summary><b>2. В каталоге товаров не отображаются фотографии</b></summary>

Убедитесь, что вы запускаете `python main.py` из корневого каталога проекта `stolokos_project`, а папка `images/` содержит файлы `1.jpg`..`10.jpg` и `picture.png`.

</details>

<details>
<summary><b>3. Как включить вывод всех SQL-запросов для отладки?</b></summary>

Откройте файл `database/db_init.py` и замените параметр `echo = False` на `echo = True` в строке `engine = create_engine(DATABASE_URL, echo = True)`.

</details>

<details>
<summary><b>4. Почему скрипт импорта get_order_data.py пропускает заказы?</b></summary>

Заказы ссылаются на пункты выдачи, пользователей и товары. Сначала необходимо выполнить `get_pickup_points_data.py`, `get_user_data.py` и `get_products_data.py`, и только затем запускать `get_order_data.py`.

</details>

---

[<- Вернуться на главную страницу](index.md)
