def get_positive_integer(message):
    while True:
        try:
            number = int(input(message))

            if number > 0:
                return number
            else:
                print("Please enter a number greater than 0.")

        except ValueError:
            print("Invalid input! Enter a whole number.")

def get_non_negative_integer(message):
    while True:
        try:
            number = int(input(message))

            if number >= 0:
                return number
            else:
                print("Please enter zero or greater.")

        except ValueError:
            print("Invalid input! Enter a whole number.")

def get_system_details():
    process_count = get_positive_integer("Enter number of processes: ")
    resource_count = get_positive_integer("Enter number of resources: ")
    processes = [f"P{i}" for i in range(1, process_count + 1)]
    resources = [f"R{i}" for i in range(1, resource_count + 1)]
    return processes, resources

def get_allocation(processes, resources):

    allocation = {}

    for process in processes:
        allocation[process] = []
        count = get_non_negative_integer(
            f"How many resources does {process} hold? "
        )

        for i in range(count):

          while True:

            resource = input(
            f"Enter resource {i + 1} allocated to {process}: "
        ).strip().upper()

            if resource in resources:
              allocation[process].append(resource)
              break

        else:
            print("Invalid resource! Try again.")
    return allocation


def get_requests(processes, resources):
    requests = {}

    for process in processes:
        requests[process] = []

        count = get_non_negative_integer(
            f"How many resources does {process} request? "
        )

        for i in range(count):
            while True:
                resource = input(
                    f"Enter resource {i + 1} requested by {process}: "
                ).strip().upper()

                if resource in resources:
                    requests[process].append(resource)
                    break

                else:
                    print("Invalid resource! Try again.")

    return requests

if __name__ == "__main__":

         processes, resources = get_system_details()
         print("Processes:", processes)
         print("Resources:", resources)

         allocation = get_allocation(processes, resources)
         print("Allocation:", allocation)

         requests = get_requests(processes, resources)
         print("Requests:", requests)

def generate_wait_for(processes, allocation, requests):
    wait_for = {}

    for process in processes:
     wait_for[process] = []
    
    for process in processes:

      for resource in requests[process]:

        for holder in processes:
       
         if resource in allocation[holder] and holder != process:
          if holder not in wait_for[process]:
           wait_for[process].append(holder)
    return wait_for