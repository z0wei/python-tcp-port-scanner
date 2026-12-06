import socket
import time
from concurrent.futures import ThreadPoolExecutor


def get_target():  # Получение начального и конечного порта и проверка.
    while True:
        try:
            port_start = int(input("Enter the start port (1-65535): "))
            port_end = int(input("Enter the end port (1-65535): "))

            if port_start < 1 or port_start > 65535 or port_end < 1 or port_end > 65535:
                print("Invalid port number. Please enter a number between 1 and 65535.")
                continue
            return port_start, port_end
        except ValueError:
            print("Invalid input. Please enter a valid integer for the port number.")


def get_port_range():  # Проверка на правильность последовательности ввода портов.
    while True:
        port_start, port_end = get_target()
        if port_start <= port_end:
            return port_start, port_end
        else:
            print("Start port must be less than or equal to end port.")


def scan_ports(host, max_workers, ports):  # Сканирование портов и ответ
    open_ports = []
    with ThreadPoolExecutor(max_workers=max_workers) as executor:
        result = executor.map(check_port, [host] * len(ports), ports)
    for result_port, port in zip(result, ports):
        if result_port:
            service = get_service(port)
            open_ports.append((port, service))
    return open_ports


def get_threads():  # Получение и проверка кол-ва потоков
    while True:
        try:
            max_workers = int(input("Enter the number of threads: "))
            if max_workers >= 1 and max_workers <= 100:
                return max_workers
            else:
                print("Enter a number from 1 to 100:")
        except ValueError:
            print("Invalid input")
            continue


def check_port(host, port):  # Сканирование порта
    try:
        with socket.create_connection((host, port), timeout=2):
            return True
    except OSError:
        return False


def get_host():  # Получение host и его проверка
    while True:
        try:
            host = input("Enter the IP address or domain: ")
            host = host.strip()
            if not host:
                print("Scanning cannot take place without a host")
                continue
            else:
                socket.gethostbyname(host)
                return host
        except socket.gaierror:
            print("Enter a valid host")


def get_total_ports(port_start, port_end):  # Получение кол-во портов для сканирования
    return port_end - port_start + 1


def get_info(host, port_start, port_end, max_workers, total_ports):  # Вывод информации
    print(
        f"Target: {host}\nPort range: {port_start}-{port_end}\nTotal ports to scan: {total_ports}\nNumber of threads: {max_workers}\nStarting scan..."
    )


def get_service(port):  # Определение сервиса
    try:
        return socket.getservbyport(port, "tcp")
    except OSError:
        return "unknown"


def print_report(
    host, total_ports, port_start, port_end, open_ports, elapsed_time
):  # Вывод результата сканирования
    print(
        f"Scanning complete\nTarget: {host}\nPort range: {port_start}-{port_end}\nPorts scanned: {total_ports}\nOpen ports: {len(open_ports)}\nTime elapsed: {elapsed_time:.2f} seconds"
    )
    if open_ports:
        for port, service in open_ports:
            print(f"[+] {port} OPEN {service}")
    else:
        print("No open ports found.")


def main():  # Главная функция
    host = get_host()
    port_start, port_end = get_port_range()
    max_workers = get_threads()
    total_ports = get_total_ports(port_start, port_end)
    ports = list(range(port_start, port_end + 1))
    get_info(host, port_start, port_end, max_workers, total_ports)
    start_time = time.perf_counter()
    open_ports = scan_ports(host, max_workers, ports)
    end_time = time.perf_counter()
    elapsed_time = end_time - start_time
    print_report(host, total_ports, port_start, port_end, open_ports, elapsed_time)


if __name__ == "__main__":  # Запуск главной функции при открытии скрипта
    main()
