This project is a simple, single-port service identification tool. It's the logical follow-up to Project 21 (Port Scanner). After identifying *that* a port is open, this tool attempts to determine *what* service and version is running on that port.

This process is known as "Banner Grabbing" or "Service Fingerprinting" and is a critical step in reconnaissance.

## Project Purpose & Concepts Learned

The goal is to move beyond just "Port 80 is open" to "Port 80 is running `nginx/1.10.3`." This intelligence allows an attacker to search for known vulnerabilities (exploits) specific to that version.

- **`socket.connect()`:** Used the standard blocking connect method and relied on `try...except` blocks to handle errors (Timeouts, Refusals).
- **`socket.send()` & `socket.recv()`:** Learned to send a "provocation" payload (a simple HTTP GET request) to "silent" ports (like HTTP) and receive the server's response (the banner).
- **"Chatty" vs. "Silent" Protocols:** Understood that some protocols (like SSH) send a banner immediately upon connection, while others (like HTTP) wait for the client to speak first. The code attempts to read `recv()` first, and if that fails, it uses `send()` to provoke a response.
- **Byte Encoding/Decoding:** Practiced converting strings to bytes (`.encode('utf-8')`) before sending them over the network and converting received bytes back to strings (`.decode('utf-8')`) for printing.
- **`sys.argv`:** Learned to take command-line arguments (IP and Port) as input for faster testing, making the tool more script-friendly.

## How to Use

This script is run from the command line, providing the target IP and a single port number as arguments.

1.  Run the script with the target IP and port:
    ```bash
    python banner_grabber.py <target_ip> <port_number>
    ```

2.  **Example (Scanning `testphp.vulnweb.com` - IP: 176.28.50.165):**
    ```bash
    python banner_grabber.py 176.28.50.165 80
    ```

## Example Output

### Testing an HTTP Port (Port 80)
C:> python banner_grabber.py 176.28.50.165 80 '176.28.50.165:80' adresindeki 'banner' alınıyor... [80] Cevap gelmedi. HTTP GET isteği gönderiliyor...
Cevap (Banner):

HTTP/1.1 301 Moved Permanently Server: nginx/1.10.3 (Ubuntu) Date: Thu, 30 Oct 2025 16:30:00 GMT Content-Type: text/html Content-Length: 194 Connection: close Location: http://www.testphp.vulnweb.com/

<html> <head><title>301 Moved Permanently</title></head> ... (Rest of HTML) ...
*(**Intelligence Gained:** The server is running `nginx/1.10.3 (Ubuntu)`.)*

### Testing an SSH Port (Port 22)

C:> python banner_grabber.py 176.28.50.165 22 '176.28.50.165:22' adresindeki 'banner' alınıyor...
Cevap (Banner):

SSH-2.0-OpenSSH_7.2p2 Ubuntu-4ubuntu2.8


*(**Intelligence Gained:** The server is running `OpenSSH 7.2p2` on Ubuntu.)*

## Disclaimer

⚠️ **For Educational Purposes Only.** ⚠️

This tool was created to learn about network protocols. You should **only** use this script on systems that you own or have explicit, written permission to test. Unauthorized banner grabbing against systems you do not own can be considered a hostile act and is illegal and unethical.