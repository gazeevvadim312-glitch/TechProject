import socket
import json

HOST = '127.0.0.1'
PORT = 65433

def send_request(request_dict):
    # Теперь мы передаем в функцию сразу готовый словарь с данными
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client_socket:
        client_socket.connect((HOST, PORT))
        client_socket.sendall(json.dumps(request_dict).encode('utf-8'))
        
        data = client_socket.recv(1024)
        response = json.loads(data.decode('utf-8'))
        print(f"Ответ: {response}")

print("--- Тест 1: Регистрация нового пользователя ---")
# Отправляем команду, логин и пароль
send_request({"command": "register", "login": "Ivan", "password": "123"})

print("\n--- Тест 2: Попытка зарегистрировать того же пользователя ---")
send_request({"command": "register", "login": "Ivan", "password": "999"})

print("\n--- Тест 3: Правильная авторизация ---")
send_request({"command": "auth", "login": "Ivan", "password": "123"})

print("\n--- Тест 4: Авторизация с неверным паролем ---")
send_request({"command": "auth", "login": "Ivan", "password": "wrong_password"})
