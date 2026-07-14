#!/usr/bin/env python3
# -*- coding: utf-8 -*-

# site_checker.py
# Проверка доступности сайтов с цветным выводом и выбором протокола.

import socket
import sys
import time
from colorama import init, Fore, Style

init(autoreset=True)

def check_host(host, timeout=2, port=80):
    try:
        start = time.perf_counter()
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(timeout)
        sock.connect((host, port))
        elapsed = (time.perf_counter() - start) * 1000
        sock.close()
        return True, elapsed
    except Exception:
        return False, 0

def main():
    if len(sys.argv) < 2:
        print("Использование: python site_checker.py <хост1> [хост2 ...] [--https] [--timeout <сек>]")
        sys.exit(1)

    hosts = []
    port = 80
    timeout = 2
    i = 1
    while i < len(sys.argv):
        if sys.argv[i] == "--https":
            port = 443
            i += 1
        elif sys.argv[i] == "--timeout" and i + 1 < len(sys.argv):
            timeout = float(sys.argv[i + 1])
            i += 2
        else:
            hosts.append(sys.argv[i])
            i += 1

    if not hosts:
        print("Укажите хотя бы один хост.")
        sys.exit(1)

    protocol = "HTTPS" if port == 443 else "HTTP"
    print(f"{Fore.CYAN}Проверка {len(hosts)} хостов по {protocol} (таймаут {timeout}с){Style.RESET_ALL}\n")

    for host in hosts:
        print(f"{Fore.CYAN}Проверка {host}...{Style.RESET_ALL}")
        ok, response_time = check_host(host, timeout, port)
        if ok:
            print(f"  {Fore.GREEN}Доступен, время ответа: {response_time:.0f} мс{Style.RESET_ALL}")
        else:
            print(f"  {Fore.RED}Недоступен (таймаут {timeout} с){Style.RESET_ALL}")

if __name__ == "__main__":
    main()
