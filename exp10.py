connections = []

print("1. Outbound")
print("2. Inbound")

choice = int(input("Enter packet type: "))
ip = input("Enter IP address: ")

if choice == 1:
    connections.append(ip)
    print("Outbound connection allowed")

elif choice == 2:
    if ip in connections:
        print("Inbound return traffic allowed")
    else:
        print("Inbound packet blocked")
