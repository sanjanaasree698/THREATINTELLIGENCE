report = input("Enter report description: ").lower()
audience = input("Enter intended audience: ").lower()

if any(word in report + audience for word in ["business", "management", "executive", "policy"]):
    print("Classification: Strategic")

elif any(word in report + audience for word in ["attacker", "technique", "tactic", "method"]):
    print("Classification: Tactical")

elif any(word in report + audience for word in ["ip address", "malware", "incident", "alert"]):
    print("Classification: Operational")

else:
    print("Classification: Unknown")
