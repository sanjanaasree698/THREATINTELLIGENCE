activity = input("Enter activity description: ").lower()

if "requirement" in activity or "planning" in activity:
    print("Stage: Direction")

elif "gather" in activity or "collect" in activity:
    print("Stage: Collection")

elif "filter" in activity or "organize" in activity:
    print("Stage: Processing")

elif "investigate" in activity or "analyze" in activity:
    print("Stage: Analysis")

elif "share" in activity or "report" in activity:
    print("Stage: Dissemination")

elif "response" in activity or "feedback" in activity:
    print("Stage: Feedback")

else:
    print("Stage not identified")
