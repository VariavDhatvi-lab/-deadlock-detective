#for process in request:
   # print("Checking", process)

    #   print(resource, "available:", available[resource])
#for process in request:
    #can_proceed = True

    #for resource in request[process]:
      #  if available[resource] == 0:
     #       can_proceed = False

    #if can_proceed:
     #   print(process, "can proceed")
    #else:
        #print(process, "must wait")

##RESOURCE ALLOCATION GRAPH
request = {
    "P1": ["R1"],
    "P2": ["R2"],
    "P3": ["R1"]
}

available = {
    "R1": 0,
    "R2": 0
}

allocation = {
    "P1": ["R2"],
    "P2": ["R1"],
    "P3": []
}
def release_resources(process):
    for resource in allocation[process]:
        available[resource] += 1

    allocation[process] = []

print(available)
print(allocation)

def can_proceed(process):
    for resource in set(request[process]):
        if request[process].count(resource) > available[resource]:
            return False

    return True
finished = []
while len(finished) < len(request):
    progress = False

    for process in request:
        if process not in finished and can_proceed(process):
            print(process, "can proceed")

            release_resources(process)
            finished.append(process)

            progress = True

    if not progress:
        break


print("Finished processes:", finished)

if len(finished) == len(request):
    print("No deadlock detected!")
else:
    print("Deadlock detected!")

for process in request:
    if process not in finished:
        print(process, "is stuck")

print(request["P1"].count("R1"))