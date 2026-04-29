import sys
import socket
import time 

def check_host(host, timeout):
    try:
        start = time.perf_counter()
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(timeout)
        sock.connect((host, 80))
        elapsed = (time.perf_counter() - start) * 1000 #  в миллисекундах
        sock.close()
        return True, elapsed
    except Exception:
        return False, 0

def main():
    if len(sys.argv) < 2:
        print("Использование: python site_checker.py <хост1> [хост2 ...]")
        sys.exit(1)
    hosts = sys.argv[1:]
    timeout = 2
    for host in hosts:
        print(f"Проверка {host}...")
        ok, response_time = check_host(host, timeout)
        if ok:
            print(f" Доступен, время ответа: {response_time:.3f} mc")
        else:
            print(f" Недоступен (таймаут {timeout} c)")

if __name__ == "__main__":
    main()
