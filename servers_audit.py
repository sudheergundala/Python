# Input
# we have the servers list raw and unprocessed
# Output
# we need to print what type of servers they are and how many are there each type.
# here we need to use .items()
# Steps to do so
# Read the input list and process the list to trim the extra spaces, convert into similar case.
# for that we need to use the for loop to iterate the complete list and use strip() and lower() functions to remove spaces before and after name of the serevers and turn into lower case. 
# to count the list of different server types we will use the dictionary 
# we use for loop on the processed list to find the type of servers.
# here we will iterate all over the list and use if case with .endswith() to match the same type of list and incement the count values of the same type.
# Also use not in if case to catch if the list has empty names.
# we will be catching the unknow case with else.
# then print the summary of all the server types by using the for loop to iterate count.items()
# here we will check the order of count dict object declared before and make sure we are okay with it as the count.items() will print the same order. 
# what may go wrong
# server list may have extra spaces
# un uniform cases used in the server list
# we need to check the server list to see if the order of the if condition changes anything?
# Also need to handel the unknow case regarding the server list if not matches witht the condition.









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

servers = [s.strip().lower() for s in RAW_SERVERS]
count = {"prod" : 0, "staging": 0, "dev": 0, "skipped": 0, "unknown": 0}
for server in servers:
    if not server:
        print("[Skipped]  (empty name)")
        count["skipped"] += 1
    elif server.endswith(".prod.example.com"):
        print(f"[Prod]  {server}")
        count["prod"] += 1
    elif server.endswith(".staging.example.com"):
        print(f"[Staging]  {server}")
        count["staging"] += 1
    elif server.endswith(".dev.example.com"):
        print(f"[Dev]  {server}")
        count["dev"] += 1
    else:
        print(f"[Unknown]  {server}")
        count["unknown"] += 1
for key, value in count.items():
    print(f"{key} = {value}")


