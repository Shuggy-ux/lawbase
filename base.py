import sqlite3

# ------------------------
# Шаг 1: Подключаемся к базе (если файла нет — создастся)
conn = sqlite3.connect("music.db")
cur = conn.cursor()

# ------------------------
# Шаг 2: Создаем таблицы

# Таблица пользователей
cur.execute("""
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    email TEXT UNIQUE NOT NULL
)
""")

# Таблица песен
cur.execute("""
CREATE TABLE IF NOT EXISTS songs (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    artist TEXT NOT NULL,
    duration INTEGER NOT NULL
)
""")

# Таблица плейлистов
cur.execute("""
CREATE TABLE IF NOT EXISTS playlists (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    user_id INTEGER NOT NULL,
    FOREIGN KEY(user_id) REFERENCES users(id)
)
""")

# Таблица связи песен и плейлистов (многие ко многим)
cur.execute("""
CREATE TABLE IF NOT EXISTS playlist_songs (
    playlist_id INTEGER NOT NULL,
    song_id INTEGER NOT NULL,
    PRIMARY KEY (playlist_id, song_id),
    FOREIGN KEY(playlist_id) REFERENCES playlists(id),
    FOREIGN KEY(song_id) REFERENCES songs(id)
)
""")

# ------------------------
# Шаг 3: Добавляем примеры данных

# Пользователи
cur.execute("INSERT OR IGNORE INTO users (name, email) VALUES (?, ?)", ("Никита", "nikita@example.com"))
cur.execute("INSERT OR IGNORE INTO users (name, email) VALUES (?, ?)", ("Алиса", "alisa@example.com"))

# Песни
cur.execute("INSERT OR IGNORE INTO songs (title, artist, duration) VALUES (?, ?, ?)", ("Song A", "Artist 1", 210))
cur.execute("INSERT OR IGNORE INTO songs (title, artist, duration) VALUES (?, ?, ?)", ("Song B", "Artist 2", 180))
cur.execute("INSERT OR IGNORE INTO songs (title, artist, duration) VALUES (?, ?, ?)", ("Song C", "Artist 1", 240))

# Плейлисты
cur.execute("INSERT OR IGNORE INTO playlists (name, user_id) VALUES (?, ?)", ("Мой плейлист", 1))
cur.execute("INSERT OR IGNORE INTO playlists (name, user_id) VALUES (?, ?)", ("Алиса плейлист", 2))

# Связь песен с плейлистами
cur.execute("INSERT OR IGNORE INTO playlist_songs (playlist_id, song_id) VALUES (?, ?)", (1, 1))
cur.execute("INSERT OR IGNORE INTO playlist_songs (playlist_id, song_id) VALUES (?, ?)", (1, 2))
cur.execute("INSERT OR IGNORE INTO playlist_songs (playlist_id, song_id) VALUES (?, ?)", (2, 2))
cur.execute("INSERT OR IGNORE INTO playlist_songs (playlist_id, song_id) VALUES (?, ?)", (2, 3))

# ------------------------
# Шаг 4: Выбираем и выводим данные для проверки

# Список всех пользователей
cur.execute("SELECT * FROM users")
users = cur.fetchall()
print("Пользователи:", users)

# Список всех песен
cur.execute("SELECT * FROM songs")
songs = cur.fetchall()
print("Песни:", songs)

# Список всех плейлистов с их пользователями
cur.execute("""
SELECT playlists.id, playlists.name, users.name
FROM playlists
JOIN users ON playlists.user_id = users.id
""")
playlists = cur.fetchall()
print("Плейлисты:", playlists)

# Песни в первом плейлисте
cur.execute("""
SELECT songs.title, songs.artist
FROM songs
JOIN playlist_songs ON songs.id = playlist_songs.song_id
WHERE playlist_songs.playlist_id = 1
""")
playlist_songs = cur.fetchall()
print("Песни в первом плейлисте:", playlist_songs)

# ------------------------
# Шаг 5: Сохраняем и закрываем базу
conn.commit()
conn.close()
print("База данных music.db успешно создана и заполнена!")
