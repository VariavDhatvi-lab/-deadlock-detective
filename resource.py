def build_wait_for(request, available, allocation):
    wait_for = {}

    for process in request:
        wait_for[process] = []

        for resource in request[process]:

            if available[resource] == 0:

                for holder in allocation:

                    if holder != process and resource in allocation[holder]:
                        if holder not in wait_for[process]:
                            wait_for[process].append(holder)

    return wait_for

def calculate_available(resources, allocation):
    available = {}

    for resource in resources:
        available[resource] = 1

    for process in allocation:
        for resource in allocation[process]:
            available[resource] -= 1

    return available