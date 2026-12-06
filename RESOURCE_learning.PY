#WAIT FOR RESOURCES GRAPH
wait_for = {
    "P1": ["P2"],
    "P2": ["P1"],
    "P3": []
}
for process, waiting_on in wait_for.items():
    print(process, "is waiting for", waiting_on)

visited = set()

visited.add("P1")
visited.add("P2")

print(visited)
print("P1" in visited)
print("P3" in visited)

'''testing functions'''
#def check_visited(process, visited):
#if process in visited:
# return True
#else:
#return False
'''testin visited directly'''
#visited = {"P1", "P2"}
#print(check_visited("P1", visited))
#print(check_visited("P3", visited))

def check_cycle(process, path):
    if process in path:
        return True
    else:
        return False

#path = ["P1", "P2", "P3"]

#print(check_cycle("P2", path))
#print(check_cycle("P4", path))

#process = "P1"

#next_process = wait_for[process][0]
#print(next_process)

#process = "P1"

#next_process = wait_for[process][0]
#print("Current:", process)

#process = next_process
#print("Next:", process)
'''to solve cycle'''
process = "P3"
if wait_for[process]:
    next_process = wait_for[process][0]
    print(next_process)
else:
    print(process, "is not waiting for anyone")
'''one by one'''
print(wait_for)
#print(wait_for["P1"][0])
#print(wait_for["P1"][1])

for next_process in wait_for["P1"]:
    print("P1 is waiting for", next_process)
'''automatically'''
process = "P1"

for next_process in wait_for[process]:
    print("Currently at:", process)
    print("Following arrow to:", next_process)
    