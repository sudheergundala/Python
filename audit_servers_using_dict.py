# in this progrm we will use dictionaries instead of 3 variables.

SERVERS = [
    "web1.dev.example.com",
    "web2.prod.example.com",
    "db1.prod.example.com",
    "cache1.staging.example.com",
    "  api1.PROD.example.com  ",
    "",
    "queue1.dev.example.com",
]

servers = [s.strip().lower() for s in SERVERS]

counts = {"prod" : 0, "nonprod" : 0, "skipped": 0}

for server in servers:
    if not server:
        print("[skipped]  (empty hostname)")
        counts["skipped"] += 1
    elif server.endswith(".prod.example.com"):
        print(f"[Prod]  {server} ")
        counts["prod"] += 1
    else:
        print(f"[nonprod] {server}")
        counts["nonprod"] += 1

print(f"Summary: {counts['prod']} production, {counts['nonprod']} nonprod, {counts['skipped']} skipped")
