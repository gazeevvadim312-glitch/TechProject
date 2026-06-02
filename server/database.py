import sqlite3
import hashlib # НОВОЕ: Встроенная библиотека Python для хеширования

class DatabaseSingleton:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super(DatabaseSingleton, cls).__new__(cls)
            cls._instance.connection = sqlite3.connect('server/my_database.db', check_same_thread=False)
            cls._instance.init_db()
        return cls._instance

    def init_db(self):
        cursor = self.connection.cursor()
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                login TEXT UNIQUE,
                password TEXT,
                role TEXT
            )
        ''')
        self.connection.commit()

    # --- ТВОЕ ИНДИВИДУАЛЬНОЕ ЗАДАНИЕ (ТЕМА 20) ---
    def _hash_password(self, password):
        """Пропускаем пароль через алгоритм SHA-384"""
        # Превращаем текст в байты, хешируем и возвращаем как строку (hexdigest)
        return hashlib.sha384(password.encode('utf-8')).hexdigest()

    def register_user(self, login, password):
        cursor = self.connection.cursor()
        # Хешируем пароль перед сохранением в базу!
        hashed_password = self._hash_password(password) 
        
        try:
            cursor.execute("INSERT INTO users (login, password, role) VALUES (?, ?, 'user')", (login, hashed_password))
            self.connection.commit()
            return True
        except sqlite3.IntegrityError:
            return False

    def check_user(self, login, password):
        cursor = self.connection.cursor()
        # Хешируем введенный пароль, чтобы сравнить его с тем, что в базе
        hashed_password = self._hash_password(password) 
        
        cursor.execute("SELECT * FROM users WHERE login = ? AND password = ?", (login, hashed_password))
        user = cursor.fetchone()
        return user is not None
    def get_all_users(self):
        """Возвращает список всех пользователей из базы"""
        cursor = self.connection.cursor()
        cursor.execute("SELECT login, role FROM users")
        return cursor.fetchall() # Вернет список типа [('Ivan', 'user'), ('Admin', 'admin')]
