# База данных — Job Interview Platform

База данных PostgreSQL для веб-платформы, помогающей пользователям готовиться к профессиональным собеседованиям. База хранит учетные записи и профили, профессии, навыки, вакансии, сессии собеседований, ответы, оценки ИИ, отчеты, активность и баллы.

## 1. Архитектура и основной поток данных

Фронтенд взаимодействует с бэкендом на FastAPI по протоколу HTTP. Бэкенд проверяет входные данные, выполняет логику приложения, обращается к PostgreSQL и вызывает ИИ-сервис, когда требуется оценка или генерация контента. ИИ-сервис не записывает данные напрямую в PostgreSQL: бэкенд проверяет ответ модели и сохраняет его.

## 2. SQL файлы

```text
database/
├── README.md
└── sql/
    ├── 01_create_tables.sql   # tables, primary/foreign keys, checks, indexes
    ├── 02_insert_data.sql     # initial demonstration data
    ├── 03_crud.sql            # INSERT, SELECT, UPDATE, DELETE examples
    ├── 04_select_queries.sql  # JOIN, nested SELECT, aggregation, window functions
    ├── 05_functions.sql       # user-defined functions
    ├── 06_triggers.sql        # updated_at, daily activity, daily login reward
    └── 07_procedures.sql      # interview workflow, answers, AI evaluations, points
```

## 3. Структура БД

The schema contains **17 main tables**:

| # | Table | Purpose |
|---:|---|---|
| 1 | `users` | User accounts and password hashes |
| 2 | `user_profiles` | One-to-one user profile and current points balance |
| 3 | `professions` | Profession dictionary |
| 4 | `skills` | Shared Hard/Soft skills dictionary |
| 5 | `user_skills` | User-to-skill M:N relation |
| 6 | `questions` | Shared question bank |
| 7 | `profession_questions` | Profession-to-question M:N relation |
| 8 | `question_skills` | Question-to-skill M:N relation |
| 9 | `vacancies` | User-owned vacancy descriptions |
| 10 | `vacancy_skills` | Skills and requirement levels extracted from vacancies |
| 11 | `interviews` | Interview session, source, difficulty, mode, and status |
| 12 | `interview_questions` | Question snapshots and order within an interview |
| 13 | `answers` | User's final answer to an interview question |
| 14 | `evaluations` | AI evaluation history; one answer may have multiple evaluations |
| 15 | `reports` | One final report per interview |
| 16 | `daily_activity` | User activity by date and type |
| 17 | `point_transactions` | Ledger of points earned or spent |


## 4. Основные связи

- `users` — `user_profiles`: 1:1 (`user_profiles.user_id` is both PK and FK).
- `users` — `skills` through `user_skills`: M:N.
- `professions` — `questions` through `profession_questions`: M:N.
- `questions` — `skills` through `question_skills`: M:N.
- `vacancies` — `skills` through `vacancy_skills`: M:N.
- `interviews` — `interview_questions`: 1:N.
- `interview_questions` — `answers`: 1:0..1. The unique FK permits at most one final answer per interview question.
- `answers` — `evaluations`: 1:N. Repeated AI evaluations are kept as history.
- `interviews` — `reports`: 1:0..1. A report is created when an interview is completed.
- `users` — `daily_activity`: 1:N.
- `users` — `point_transactions`: 1:N.

`interviews` must reference exactly one source: either a profession or a vacancy. `interview_questions.question_text` stores a snapshot so that the question shown to the user remains available even if the source question is later changed or deleted.

## 5. Нормализация

### 1NF
Каждое поле хранит одно значение; повторяющиеся коллекции вынесены в отдельные строки. Например, навыки пользователя хранятся в `user_skills`, а не в виде строки через запятую в `user_profiles`.

### 2NF
В связующих таблицах с составными первичными ключами неключевые атрибуты зависят от всего ключа целиком. Например, `vacancy_skills.requirement_type` и `importance` описывают пару `(vacancy_id, skill_id)`, а не только одну из них.

### 3NF
Неключевые атрибуты хранятся вместе с сущностью, которую они описывают. Например, название целевой профессии хранится в `professions`, а не дублируется в `user_profiles`; профиль хранит только `target_profession_id`.

## 6. Run order

Run scripts against an empty database, in this order:

1. `01_create_tables.sql`
2. `02_insert_data.sql`
3. `05_functions.sql`
4. `06_triggers.sql`
5. `07_procedures.sql`

`03_crud.sql` и `04_select_queries.sql` содержат демонстрационные операции и аналитические запросы. Запускайте их блоки вручную при необходимости; не запускайте их автоматически как скрипты инициализации, так как файл CRUD содержит примеры INSERT, UPDATE и DELETE.

### Запуск из терминала

Приведенные ниже команды предполагают, что PostgreSQL доступен на `localhost:5433`. Замените имя пользователя и название базы данных на значения из вашей конфигурации `docker-compose.yml` / `.env`:

```bash
psql -h localhost -p 5433 -U <POSTGRES_USER> -d <POSTGRES_DB> -f database/sql/01_create_tables.sql
psql -h localhost -p 5433 -U <POSTGRES_USER> -d <POSTGRES_DB> -f database/sql/02_insert_data.sql
psql -h localhost -p 5433 -U <POSTGRES_USER> -d <POSTGRES_DB> -f database/sql/05_functions.sql
psql -h localhost -p 5433 -U <POSTGRES_USER> -d <POSTGRES_DB> -f database/sql/06_triggers.sql
psql -h localhost -p 5433 -U <POSTGRES_USER> -d <POSTGRES_DB> -f database/sql/07_procedures.sql
```

For Docker Compose, the PostgreSQL service in the current project configuration has been named `db`; check the actual service name before running:

```bash
docker compose ps
docker compose exec db psql -U <POSTGRES_USER> -d <POSTGRES_DB>
```

Примеры CRUD не являются скриптами инициализации.

**ВАЖНО:** Точка входа (entrypoint) PostgreSQL в Docker выполняет скрипты инициализации только при самой первой инициализации каталога данных базы. Редактирование SQL-файла не приведет к его повторному выполнению для уже существующего именованного тома (volume). Не удаляйте том просто для перезапуска скриптов, если вы не сделали резервную копию данных и не хотите намеренно создать чистую базу данных.

## 7. Баллы и зоны ответственности триггеров/процедур

Чтобы предотвратить дублирование наград, за каждое начисление отвечает одно конкретное место:

- Первая активность `LOGIN` за день: `trg_award_login_points` добавляет 10 балов. Ограничение уникальности (unique constraint) на `(user_id, activity_date, activity_type)` предотвращает создание еще одной записи `LOGIN` за этот день.
- ежедневная активность `OTHER`: `register_daily_activity()` добавляет 5 баллов только тогда, когда ее операция INSERT создает новую строку.
- Завершение собеседования: процедура `complete_interview()` • начисляет 50 базовых баллов плюс бонус за результат и добавляет награду один раз. Триггер для отчетов, который бы также начислял баллы за собеседование, намеренно отсутствует.
- Создание собеседования автоматически записывает `INTERVIEW` в `daily_activity`. Баллы за завершение начисляются только при успешном окончании собеседования.

`user_profiles.total_points` - это текущий баланс; `point_transactions` - журнал транзакций. Изменения в обеих таблицах должны выполняться в рамках одной транзакции базы данных.

## 8. Полезные проверки

```sql
-- Check table count in the current schema
SELECT COUNT(*)
FROM information_schema.tables
WHERE table_schema = 'public'
  AND table_type = 'BASE TABLE';

-- Check the M:N relation between professions and questions
SELECT p.name, COUNT(pq.question_id) AS question_count
FROM professions p
LEFT JOIN profession_questions pq ON pq.profession_id = p.id
GROUP BY p.id, p.name
ORDER BY p.name;

-- Compare balance in profile with the transaction ledger
SELECT u.email,
       up.total_points AS profile_balance,
       COALESCE(SUM(pt.points), 0) AS ledger_balance
FROM users u
JOIN user_profiles up ON up.user_id = u.id
LEFT JOIN point_transactions pt ON pt.user_id = u.id
GROUP BY u.id, u.email, up.total_points
ORDER BY u.email;
```

## 9. Выполнение требований к работе

- CRUD: `03_crud.sql` демонстрирует создание, чтение, обновление и удаление данных.
- JOIN по нескольким таблицам: `04_select_queries.sql` включает собеседования, вопросы, ответы, оценки, профессии, вакансии и навыки.
- Вложенный SELECT: пользователи, чья оценка по отчету выше среднего показателя по всем пользователям.
- Агрегация: `COUNT`, `AVG`, `SUM`, `MAX`, `STRING_AGG`, `GROUP BY` и `HAVING`.
- Оконная функция: `RANK()` для составления рейтинга пользователей.
- Функции: средний балл, количество собеседований, баллы, навыки, количество вопросов, статистика, поиск навыков и слабые стороны.
- Триггеры: автоматическое обновление `updated_at`, логирование активности собеседований и награда за ежедневный вход.
- • Процедуры: создание собеседования, отправка ответа, сохранение оценки, завершение собеседования, ежедневная активность и сброс баллов (только для тестирования).

