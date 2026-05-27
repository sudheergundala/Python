# requirment
#"We need a script that takes a list of server hostnames and reports which are production and which are non-prod, then gives a summary count at the end."
#input server list
#servers = [
#    "web1.dev.example.com",
#    "web2.prod.example.com",
#    "db1.prod.example.com",
#    "cache1.staging.example.com",
#    "  api1.PROD.example.com  ",
#    "",
#    "queue1.dev.example.com",
# ]

# input
# Read the server hostnames
# output
# identify production servers and non prod servers
# count the total of production and non prod servers
# Steps
# for loop is used to iterate all the servers in the list
# if condition used with .endswith method to find the type of server
# else will catch the other type of servers
# print() in the if will print the output on to the screen
# 3 variables will be initialized with 0. After the if condition the respected value will be incremented by 1.
# what can go wrong?
# case sensitive -- will use lower/upper()
# empty strings -- else part will catch as the condition is failed
# spaces before and after the names --- strip() is used

#servers = [ s.strip().lower() for s in ["web1.dev.example.com", "web2.prod.example.com", "db1.prod.example.com", "cache1.staging.example.com", "  api1.PROD.example.com  ", "", "queue1.dev.example.com" ]]
# This is correct. but the data is jammed inside the comprehension. In production script we wont write like this. 
# Instead we seperate data and its processing.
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
prod = 0
nonprod = 0
skipped = 0
for server in servers:
    if not server:
        print("[skipped] (empty hostname)")
        #skipped = skipped + 1
        skipped += 1
    elif server.endswith(".prod.example.com"):
        print(f"[PROD]  {server}")
        #prod = prod + 1
        prod += 1
    else:
        print(f"[non-prod]  {server}")
        #nonprod = nonprod + 1
        nonprod += 1

print(f"Summary: {prod} production, {nonprod} non-prod, {skipped} skipped")


# Here we have used string method(strip and lower) which cannot be directly used on the list. 
# so, we have iterated through list and applied on each string element.