import socket
import argparse
from datetime import datetime
from concurrent.futures import ThreadPoolExecutor

open_ports = []

def scan_port(ip, port, timeout=1):
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
            sock.settimeout(timeout)
            result = sock.connect_ex((ip, port))
            if result == 0:
                print(f"[OPEN] Port {port}")
                open_ports.append(port)
    except socket.error:
        pass

def main():
    parser = argparse.ArgumentParser(description="Multithreaded Python Port Scanner")
    parser.add_argument("target", help="Target IP or hostname")
    parser.add_argument("-s", "--start", type=int, default=1, help="Start port (default: 1)")
    parser.add_argument("-e", "--end", type=int, default=1024, help="End port (default: 1024)")
    parser.add_argument("-t", "--timeout", type=float, default=0.5, help="Timeout per port (seconds)")
    parser.add_argument("-o", "--output", help="Output file to save open ports")
    parser.add_argument("-w", "--workers", type=int, default=100, help="Number of threads (default: 100)")

    args = parser.parse_args()
    target_ip = socket.gethostbyname(args.target)

    print(f"\n[+] Scanning target: {args.target} ({target_ip})")
    print(f"[+] Port range: {args.start}-{args.end}")
    print(f"[+] Using {args.workers} threads")
    print(f"[+] Scan started at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")

    ports = range(args.start, args.end + 1)

    try:
        with ThreadPoolExecutor(max_workers=args.workers) as executor:
            for port in ports:
                executor.submit(scan_port, target_ip, port, args.timeout)
    except KeyboardInterrupt:
        print("\n[!] Scan interrupted by user.")

    print(f"\n[+] Scan finished at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    
    if args.output:
        with open(args.output, "w") as f:
            for port in sorted(open_ports):
                f.write(f"{port}\n")
        print(f"[+] Open ports saved to: {args.output}")

if __name__ == "__main__":
    main()
