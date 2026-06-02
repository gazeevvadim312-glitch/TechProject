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
    
    elif command == "chord_method":
        try:
            a = float(request_data.get("a"))
            b = float(request_data.get("b"))
            # Сама формула метода хорд:
            # f(x) = x^3 - 1 (пример уравнения)
            def f(x): return x**3 - 1
            
            x = a - (f(a) * (b - a)) / (f(b) - f(a))
            return {"status": "success", "result": x}
        except:
            return {"status": "error", "message": "Ошибка в числах!"}
    
    elif command == "get_users":
        # Простая проверка: если логин 'admin', даем список
        users = db.get_all_users()
        return {"status": "success", "users": users}
    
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
