
def display_deadlock_report(cycles, resources, available):

    print("\n" + "=" * 45)
    print("          DEADLOCK DETECTIVE")
    print("             SYSTEM REPORT")
    print("=" * 45)

    # RESOURCE UTILIZATION
    print("\n--- RESOURCE UTILIZATION ---")

    allocated_count = 0

    for resource in resources:

        if available[resource] == 0:
            print(f"{resource}: Allocated")
            allocated_count += 1

        else:
            print(f"{resource}: Available")

    total_resources = len(resources)
    available_count = total_resources - allocated_count

    if total_resources > 0:
        utilization = (allocated_count / total_resources) * 100
    else:
        utilization = 0

    print(f"\nTotal resources: {total_resources}")
    print(f"Allocated: {allocated_count}")
    print(f"Available: {available_count}")
    print(f"Utilization: {utilization:.2f}%")

    # DEADLOCK ANALYSIS
    if not cycles:
        print("\nStatus: NO DEADLOCK DETECTED")
        print("The system has no circular wait.")
        print("=" * 45)
        return

    involved_processes = []

    for cycle in cycles:
        for process in cycle[:-1]:
            if process not in involved_processes:
                involved_processes.append(process)

    print("\nStatus: DEADLOCK DETECTED")
    print(f"Number of deadlock cycles: {len(cycles)}")

    print("\n--- DETECTED CYCLES ---")

    for number, cycle in enumerate(cycles, start=1):
        print(f"\nCycle {number}:")
        print(" -> ".join(cycle))

    print("\n--- INVOLVED PROCESSES ---")
    print(", ".join(involved_processes))

    print(f"\nTotal affected processes: {len(involved_processes)}")

    print("\n" + "=" * 45)
