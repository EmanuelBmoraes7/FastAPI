-- Criaçao de tabelas para o banco de dados 'USERS'--

CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_name TEXT NOT NULL,
    age INTEGER,
    uf TEXT
);