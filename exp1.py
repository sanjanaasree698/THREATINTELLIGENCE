scenario = input("Enter the business scenario: ").lower()

if "bank" in scenario or "financial" in scenario or "payment" in scenario:
    print("Threat Intelligence Application: Banking Fraud Prevention")

elif "hospital" in scenario or "healthcare" in scenario or "patient" in scenario:
    print("Threat Intelligence Application: Healthcare Data Protection")

elif "shopping" in scenario or "e-commerce" in scenario or "online store" in scenario:
    print("Threat Intelligence Application: E-commerce Fraud Prevention")

else:
    print("Threat Intelligence Application: General Cyber Threat Monitoring")
