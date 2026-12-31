"""Classify a threat-intelligence report as Strategic, Tactical or Operational."""
import re

KEYWORDS = {
    "Strategic": ["board", "executive", "ciso", "management", "trend", "risk", "budget",
                  "investment", "policy", "long-term", "business", "geopolitical", "annual"],
    "Tactical": ["analyst", "soc", "network team", "ioc", "indicator", "ip address",
                 "domain", "hash", "signature", "firewall", "rule", "ttp", "technique", "block"],
    "Operational": ["incident response", "responder", "campaign", "actor", "attack group",
                    "imminent", "planned", "targeting", "upcoming", "motive", "timing"],
}


def classify(description, audience):
    """Return the best category and the keywords that matched each one."""
    text = f"{description} {audience}".lower()
    matches = {
        category: [w for w in words if re.search(rf"\b{re.escape(w)}(s|es)?\b", text)]
        for category, words in KEYWORDS.items()
    }
    scores = {category: len(found) for category, found in matches.items()}
    best = max(scores.values())
    winners = [c for c, s in scores.items() if s == best]
    if best == 0 or len(winners) > 1:
        return "Unclear (needs manual review)", matches
    return winners[0], matches


def main():
    print("Threat Intelligence Report Classifier")
    description = input("Enter the report description: ")
    audience = input("Enter the intended audience: ")
    category, matches = classify(description, audience)
    print("\nClassification:", category)
    for name, found in matches.items():
        print(f"  {name}: {len(found)} match(es) {', '.join(found)}")


if __name__ == "__main__":
    main()
