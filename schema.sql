-- ============================================================
-- АИС «Учёт выдачи книг в библиотеке»
-- Скрипт создания базы данных PostgreSQL
-- ============================================================

-- Таблица «Книга»
CREATE TABLE books (
    id              SERIAL PRIMARY KEY,               -- ID_Книги
    title           VARCHAR(255) NOT NULL,             -- Название
    author          VARCHAR(150) NOT NULL,             -- Автор
    year_published  INTEGER NOT NULL,                  -- Год_издания
    quantity        INTEGER NOT NULL DEFAULT 0,        -- Количество
    genre           VARCHAR(100) NOT NULL              -- Жанр
);

-- Таблица «Сотрудник»
CREATE TABLE employees (
    id              SERIAL PRIMARY KEY,               -- ID_Сотрудника
    full_name       VARCHAR(150) NOT NULL,             -- ФИО
    position        VARCHAR(100) NOT NULL              -- Должность
);

-- Таблица «Читатель»
CREATE TABLE readers (
    id              SERIAL PRIMARY KEY,               -- ID_Читателя
    full_name       VARCHAR(150) NOT NULL,             -- ФИО
    address         VARCHAR(255),                      -- Адрес
    phone           VARCHAR(20) NOT NULL,              -- Телефон
    library_card    VARCHAR(150) NOT NULL              -- Читательский_билет
);

-- Таблица «Журнал выдачи»
CREATE TABLE issue_log (
    id                    SERIAL PRIMARY KEY,                          -- ID_Выдачи
    book_id               INTEGER NOT NULL REFERENCES books(id),       -- Книга (FK)
    reader_id             INTEGER NOT NULL REFERENCES readers(id),     -- Читатель (FK)
    employee_id           INTEGER NOT NULL REFERENCES employees(id),   -- Сотрудник (FK)
    phone                 VARCHAR(20),                                 -- Телефон
    address               VARCHAR(255),                                -- Адрес
    book_count            INTEGER DEFAULT 1,                           -- Кол_во_книг
    issue_date            DATE NOT NULL,                               -- Дата_выдачи
    return_period         VARCHAR(100),                                -- Срок_выдачи
    actual_return_date    DATE                                         -- Фактическая_дата_возврата
);

-- Таблица «Поступление книг»
CREATE TABLE book_arrivals (
    id                  SERIAL PRIMARY KEY,                          -- ID_Поступления
    book_id             INTEGER NOT NULL REFERENCES books(id),       -- Книга (FK)
    employee_id         INTEGER NOT NULL REFERENCES employees(id),   -- Сотрудник (FK)
    title               VARCHAR(255) NOT NULL,                       -- Название
    author              VARCHAR(150),                                -- Автор
    year_published      INTEGER,                                     -- Год_издания
    genre               VARCHAR(100),                                -- Жанр
    arrival_date        DATE NOT NULL,                               -- Дата
    quantity            INTEGER NOT NULL DEFAULT 0,                  -- Количество
    arrival_reason      VARCHAR(255)                                 -- Причина_поступления
);
