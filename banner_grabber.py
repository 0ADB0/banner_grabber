import socket
import sys

def grab_banner(ip, port):
    """
    Attempts to connect to the specified IP and Port to retrieve the service banner.
    """
    try:
        s = socket.socket()
        
        s.settimeout(1)
        s.connect((ip, port))
        
        # Try to receive 1024 bytes of data immediately after connecting
        # This works for "chatty" protocols like SSH, FTP, SMTP
        banner = s.recv(1024)
        
        # If no banner is received (i.e., the protocol is "silent" like HTTP)
        if not banner:
            # Provoke the server by sending a standard HTTP GET request
            print(f"[{port}] No initial response. Sending HTTP GET probe...")
            # We encode the IP into bytes for the Host header
            payload = b'GET / HTTP/1.0\r\nHost: ' + ip.encode('utf-8') + b'\r\n\r\n'
            s.send(payload)
            
            # Now, try to receive the response after sending the probe
            banner = s.recv(1024)
            
        s.close()
        
        # Decode the received bytes (b'...') into a readable string
        return banner.decode('utf-8').strip() 
        
    except socket.timeout:
        return f"ERROR: Port {port} timed out."
    except ConnectionRefusedError:
        return f"ERROR: Port {port} connection refused."
    except socket.error as e:
        return f"ERROR: Port {port} - {e}"
    except UnicodeDecodeError:
        return f"[RAW DATA (decoding failed)]: {banner}"

if __name__ == "__main__":
    
    if len(sys.argv) != 3:
        print("Usage Error!")
        print(f"Please run as: python {sys.argv[0]} <target_ip> <port_number>")
        print("Example: python banner_grabber.py 176.28.50.165 80")
        sys.exit()

    target_ip = sys.argv[1]
    
    try:
        target_port = int(sys.argv[2])
        if not (1 <= target_port <= 65535):
            raise ValueError
    except ValueError:
        print(f"Error: Port must be a valid number between 1 and 65535.")
        sys.exit()

    print(f"Grabbing banner from '{target_ip}:{target_port}'...")
    
    # Quick check to see if the IP/hostname is resolvable
    try:
        socket.gethostbyname(target_ip)
    except socket.gaierror:
        print(f"Error: Cannot resolve hostname '{target_ip}'.")
        sys.exit()

    banner = grab_banner(target_ip, target_port)
    
    print("-" * 50)
    print(f"Response (Banner):\n")
    print(banner)
    print("-" * 50)