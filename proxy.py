import socket
import select
import threading

# Настройки локального сервера
LOCAL_HOST = '127.0.0.1'
LOCAL_PORT = 8080

# Данные вашего внешнего прокси-сервера
UPSTREAM_PROXY_HOST = '127.0.0.1'  # Замените на IP/хост вашего внешнего прокси
UPSTREAM_PROXY_PORT = 1080         # Замените на порт вашего внешнего прокси

def handle_client(client_socket):
    try:
        # Перенаправление трафика на внешний прокси
        remote_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        remote_socket.connect((UPSTREAM_PROXY_HOST, UPSTREAM_PROXY_PORT))
        
        sockets = [client_socket, remote_socket]
        while True:
            readable, _, _ = select.select(sockets, [], [], 10)
            if not readable:
                break
            for s in readable:
                other = remote_socket if s is client_socket else client_socket
                data = s.recv(8192)
                if not data:
                    return
                other.sendall(data)
    except Exception:
        pass
    finally:
        client_socket.close()

def main():
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.bind((LOCAL_HOST, LOCAL_PORT))
    server.listen(100)
    print(f"[+] Локальный прокси запущен: {LOCAL_HOST}:{LOCAL_PORT}")
    print(f"[+] Трафик перенаправляется на: {UPSTREAM_PROXY_HOST}:{UPSTREAM_PROXY_PORT}")
    
    while True:
        client_sock, _ = server.accept()
        thread = threading.Thread(target=handle_client, args=(client_sock,))
        thread.daemon = True
        thread.start()

if __name__ == "__main__":
    main()