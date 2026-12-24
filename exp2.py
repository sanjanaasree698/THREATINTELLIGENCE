import socket

host = input("Enter target IP: ")
found = False

for port in range(1, 101):
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.settimeout(0.5)

    result = s.connect_ex((host, port))

    if result == 0:
        print("Port", port, "is OPEN")
        found = True

    s.close()

if found == False:
    print("No open ports found")

print("Scanning completed")
