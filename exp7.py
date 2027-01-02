logs = [
    "INFO User login successful",
    "ERROR Database connection failed",
    "INFO File uploaded",
    "WARNING High memory usage",
    "ERROR Login failed"
]

events = []

# Logstash - Parsing
for log in logs:
    parts = log.split(" ", 1)
    event = {"level": parts[0], "message": parts[1]}
    events.append(event)

# Elasticsearch - Indexing
print("Indexed Events:")
for event in events:
    print(event)

# Kibana - Aggregation
print("\nLog Aggregation:")
count = {}

for event in events:
    level = event["level"]
    count[level] = count.get(level, 0) + 1

for level, total in count.items():
    print(level, ":", total)
