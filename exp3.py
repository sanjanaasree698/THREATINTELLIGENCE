policy = input("Enter security policy document: ").lower()

elements = ["scope", "roles and responsibilities",
            "enforcement", "review cycle",
            "approval authority"]

missing = []

for item in elements:
    if item not in policy:
        missing.append(item)

if len(missing) == 0:
    print("All governance elements are present.")
else:
    print("Missing governance elements:")
    for item in missing:
        print(item)
