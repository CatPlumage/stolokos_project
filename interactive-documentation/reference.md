**Разделы документации:**
[Главная](index.md) | [Быстрый старт](quick-start.md) | [Установка и настройка](installation.md) | [Руководство пользователя](user-guide.md) | [Справка](reference.md) | [FAQ](faq.md)

---

# Справочная информация

Раздел содержит описание программного интерфейса пакета `crud`, примеры кода на Python, диагностические команды и перечень типовых ошибок.

## Модули пакета `crud`

| Модуль | Основные функции | Назначение |
|---|---|---|
| `crud/users.py` | `get_user_by_id`, `get_user_by_login`, `create_user`, `get_all_roles` | Работа с пользователями и ролями |
| `crud/products.py` | `get_all_products`, `get_product_by_id`, `create_product`, `update_product`, `delete_product` | Операции с каталогом товаров |
| `crud/orders.py` | `get_all_orders`, `get_order_by_id`, `create_order`, `update_order`, `delete_order`, `create_order_detail` | Управление заказами и позициями |
| `crud/references.py` | `get_all_categories`, `get_all_manufacturers`, `get_all_suppliers`, `get_all_pickup_points`, `get_all_order_statuses` | Чтение справочников |

## Пример программного обращения (Python)

Пример создания и обновления карточки товара через `crud.products`:

```python
from crud.products import create_product, update_product

product = create_product(
    name="Ботинки зимние",
    category_id=1,
    price=4990.00,
    quantity=15,
    discount=10.0,
    image_path="images/1.jpg"
)

updated = update_product(product.id, price=4590.00, quantity=12)
print(f"Обновлен товар ID={updated.id}, новая цена: {updated.price}")
```

**Назначение примера:** демонстрирует программное добавление и редактирование записи в таблице `products` через ORM SQLAlchemy. После выполнения в консоли выведется идентификатор созданного товара и его обновленная цена. Используется при интеграции с внешними скриптами или тестировании слоя бизнес-логики.

## Диагностические команды

Проверка доступности PostgreSQL и списка таблиц:

```bash
pg_isready -h localhost -p 5432
psql -h localhost -U postgres -d stolokos_db -c "\dt"
```

Создание резервной копии базы данных перед обновлением:

```bash
pg_dump -U postgres -F c -f stolokos_backup.dump stolokos_db
```

## Типовые ошибки и их устранение

| Сообщение об ошибке | Причина | Решение |
|---|---|---|
| `OperationalError: connection to server failed` | Остановлена служба PostgreSQL или неверен порт | Запустите службу PostgreSQL и проверьте `.env` |
| `FATAL: password authentication failed` | Неверный пароль роли `DB_USER` | Сверьте `DB_PASSWORD` в `.env` и настройки `pg_hba.conf` |
| `UndefinedTable: relation "..." does not exist` | Таблицы не созданы в целевой БД | Выполните инициализацию таблиц из раздела [Быстрый старт](quick-start.md) |
| `Товар присутствует в заказах и не может быть удалён` | На товар ссылаются записи `order_details` | Удаление запрещено бизнес-логикой; обнулите остаток вместо удаления |

---

Далее: [Частые вопросы (FAQ)](faq.md) | [<- Вернуться на главную страницу](index.md)
