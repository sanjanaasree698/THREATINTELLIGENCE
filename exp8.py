network = {
    "Low-Trust": ["Low-Trust"],
    "Sensitive": ["Sensitive"]
}

source = input("Enter source segment: ")
destination = input("Enter destination segment: ")

if destination in network.get(source, []):
    print("Access Allowed")
else:
    print("Access Blocked: Lateral movement prevented")
