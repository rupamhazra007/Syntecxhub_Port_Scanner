import socket
import threading
from datetime import datetime

print("TCP Port Scanner")

target = input("Enter Target IP or Host: ")
start_port = int(input("Enter Start Port: "))
end_port = int(input("Enter End Port: "))

print("\nScanning Started...")
start_time = datetime.now()

log_file = open("scan_log.txt", "w")

def scan_port(port):
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.settimeout(1)
    try:
        result = s.connect_ex((target, port))
        if result == 0:
            print(f"Port {port} is OPEN")
            log_file.write(f"Port {port} is OPEN\n")
        else:
            print(f"Port {port} is CLOSED")
            log_file.write(f"Port {port} is CLOSED\n")
        s.close()
    except socket.timeout:
        print(f"Port {port} TIMEOUT")
        log_file.write(f"Port {port} TIMEOUT\n")
    except:
        print(f"Error on port {port}")
        log_file.write(f"Error on port {port}\n")

threads = []

for port in range(start_port, end_port + 1):
    thread = threading.Thread(target=scan_port, args=(port,))
    threads.append(thread)
    thread.start()

for thread in threads:
    thread.join()

end_time = datetime.now()

print("\nScanning Completed!")
print("Time Taken:", end_time - start_time)

log_file.close()