""" RAW_SERVERS = [
    "web1.dev.example.com",
    "web2.prod.example.com",
    "db1.prod.example.com",
    "cache1.staging.example.com",
    "  api1.PROD.example.com  ",
    "",
    "queue1.dev.example.com",
    "legacy-host.internal",
    "mystery-box",
]

def classify_server(hostname: str) -> str:
    
    if not hostname:
        return "skipped"
    elif hostname.endswith(".prod.example.com"):
        return "Prod"
    elif hostname.endswith(".staging.example.com"):
        return "Staging"
    elif hostname.endswith(".dev.example.com"):
        return "Dev"
    else:
        return "unknown"
    

servers = [s.strip().lower() for s in RAW_SERVERS]
count = {}
for server in servers:
    category = classify_server(server)
    print(f"{category} {server}")
    count.setdefault(category, 0)
    count[category] += 1

for key, value in count.items():
    print(f"{key} : {value}")"""




"""Audit a list of server hostnames and classify them by environment."""

RAW_SERVERS = [
    "web1.dev.example.com",
    "web2.prod.example.com",
    "db1.prod.example.com",
    "cache1.staging.example.com",
    "  api1.PROD.example.com  ",
    "",
    "queue1.dev.example.com",
    "legacy-host.internal",
    "mystery-box",
]


def classify_server(hostname: str) -> str:
    """Return the category of a single normalized hostname.

    Expects the hostname to already be stripped and lowercased.
    Returns one of: prod, staging, dev, skipped, unknown.
    """
    if not hostname:
        return "skipped"
    elif hostname.endswith(".prod.example.com"):
        return "prod"
    elif hostname.endswith(".staging.example.com"):
        return "staging"
    elif hostname.endswith(".dev.example.com"):
        return "dev"
    else:
        return "unknown"


def audit(raw_servers: list) -> dict:
    """Classify each server, print results, and return counts by category."""
    counts = {"prod": 0, "staging": 0, "dev": 0, "skipped": 0, "unknown": 0}
    for raw in raw_servers:
        server = raw.strip().lower()
        category = classify_server(server)
        display = server if server else "(empty hostname)"  # This say use server if it is truthy. else use (empty hostname)
        print(f"[{category}]  {display}")
        counts[category] += 1
    return counts


if __name__ == "__main__":   # This says only execute when this script is executed directly, not when it's imported as a module.
    counts = audit(RAW_SERVERS)
    print()
    print("Summary:")
    for category, total in counts.items():
        print(f"  {category} = {total}")



