# 🚀 Multithreaded Port Scanner in Python

This is a fast, multithreaded TCP port scanner written in Python. It uses `ThreadPoolExecutor` to scan ports in parallel and allows outputting results to a file.

---

## ✅ Features

- 🔍 Scan a target IP or hostname for open TCP ports
- ⚡ Fast multithreaded scanning using `concurrent.futures`
- 📄 Optional output to a `.txt` file
- ⏱ Customizable timeout and thread count
- 🧠 Clean, readable CLI with `argparse`

---

## 📦 Requirements

- Python 3.6+
- No external libraries needed (uses only standard Python modules)

---

## 🛠 Usage

```bash
python multithread_port_scanner.py <target> [options]
```

### 🔧 Options

| Option              | Description                             | Default     |
|---------------------|-----------------------------------------|-------------|
| `-s, --start`       | Start port                              | 1           |
| `-e, --end`         | End port                                | 1024        |
| `-t, --timeout`     | Timeout per port (seconds)              | 0.5         |
| `-o, --output`      | Output file to save open ports          | None        |
| `-w, --workers`     | Number of threads                       | 100         |

---

## 🔍 Examples

### Scan localhost from ports 1–100:
```bash
python multithread_port_scanner.py 127.0.0.1 -s 1 -e 100
```

### Save output to `open_ports.txt`:
```bash
python multithread_port_scanner.py 192.168.1.1 -o open_ports.txt
```

### Increase thread count and timeout:
```bash
python multithread_port_scanner.py example.com -w 300 -t 1.0
```

---

## ⚠️ Legal & Ethical Use

Use this tool **only on systems and networks you own or have permission to test**. Unauthorized scanning may be illegal and unethical.

---

## 📁 File Structure

```
multithread_port_scanner.py   # Main port scanner script
```

---

Built with ❤️ for cybersecurity learning and testing.

