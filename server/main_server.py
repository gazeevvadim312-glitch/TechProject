import socket
import json
from database import DatabaseSingleton # Подключаем нашу БД!

HOST = '127.0.0.1'
PORT = 65433

# Получаем нашу базу данных (благодаря Синглтону она будет одна)
db = DatabaseSingleton() 

def handle_request(request_data):
    command = request_data.get("command")
    
    # --- НАСТОЯЩАЯ РЕГИСТРАЦИЯ ---
    if command == "register":
        login = request_data.get("login")       # Достаем логин из заказа
        password = request_data.get("password") # Достаем пароль из заказа
        
        if db.register_user(login, password):
            return {"status": "success", "message": f"Пользователь {login} успешно зарегистрирован!"}
        else:
            return {"status": "error", "message": "Ошибка: Такой логин уже занят!"}

    # --- НАСТОЯЩАЯ АВТОРИЗАЦИЯ ---
    elif command == "auth":
        login = request_data.get("login")
        password = request_data.get("password")
        
        if db.check_user(login, password):
            return {"status": "success", "message": f"Добро пожаловать, {login}!"}
        else:
            return {"status": "error", "message": "Неверный логин или пароль"}
    
    # --- ЗАГЛУШКА ДЛЯ ТВОЕЙ ТЕМЫ (пока оставляем) ---
    elif command == "chord_method":
        return {"status": "success", "result": 1.414}
        
    else:
        return {"status": "error", "message": "Неизвестная команда"}

def start_server():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server_socket:
        server_socket.bind((HOST, PORT))
        server_socket.listen(1)
        print(f"Сервер запущен на порту {PORT}! База данных подключена.")

        while True:
            conn, addr = server_socket.accept()
            with conn:
                data = conn.recv(1024)
                if not data:
                    break
                    
                request = json.loads(data.decode('utf-8'))
                response = handle_request(request)
                conn.sendall(json.dumps(response).encode('utf-8'))

if __name__ == "__main__":
    start_server()
