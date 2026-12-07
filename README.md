# Python TCP Port Scanner

A lightweight TCP port scanner written in Python.

This project was created as a practical learning exercise to improve Python programming skills and understand basic network scanning concepts.

The scanner checks a specified range of TCP ports on a target host and reports which ports accept connections.

## Features

- Scan a custom range of TCP ports.
- Support for IP addresses and domain names.
- Multithreaded scanning with configurable thread count.
- Input validation and error handling.
- TCP connection timeout (2 seconds).
- Basic service name lookup using Python's socket module.
- Scan summary with elapsed time and open ports.

## Technologies

- Python 3
- socket
- time
- concurrent.futures

## Requirements

- Python 3.9 or higher
- Windows, Linux, or macOS

No external dependencies are required.

## Installation and Usage

1. Clone the repository:

   ```bash
   git clone https://github.com/YOUR_USERNAME/python-tcp-port-scanner.git
   ```

2. Navigate to the project directory:

   ```bash
   cd python-tcp-port-scanner
   ```

3. Run the scanner:

   ```bash
   python main.py
   ```

## Example

```text
Enter the IP address or domain: 127.0.0.1
Enter the start port (1-65535): 7998
Enter the end port (1-65535): 8002
Enter the number of threads: 5

Target: 127.0.0.1
Port range: 7998-8002
Total ports to scan: 5
Number of threads: 5
Starting scan...

Scanning complete
Target: 127.0.0.1
Port range: 7998-8002
Ports scanned: 5
Open ports: 1
Time elapsed: 0.XX seconds
[+] 8000 OPEN http
```

## Disclaimer

This tool is intended for educational purposes and authorized testing only.

Only scan systems that you own or have explicit permission to test.

The author is not responsible for misuse of this software.

## Development

This project is under active development.
