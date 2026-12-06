from cycle_detector import find_all_cycles
import matplotlib.pyplot as plt
import math


def draw_wait_for_graph(graph):

    # Detect cycles
    cycles = find_all_cycles(graph)

    # Store all processes
    processes = list(graph.keys())

    for targets in graph.values():
        for process in targets:
            if process not in processes:
                processes.append(process)

    # Identify processes involved in deadlocks
    deadlock_processes = set()
    deadlock_edges = set()

    for cycle in cycles:
        for process in cycle:
            deadlock_processes.add(process)

        for i in range(len(cycle) - 1):
            deadlock_edges.add((cycle[i], cycle[i + 1]))

    # Calculate node positions
    positions = {}

    for i, process in enumerate(processes):
        angle = 2 * math.pi * i / len(processes)

        x = math.cos(angle)
        y = math.sin(angle)

        positions[process] = (x, y)

    plt.figure(figsize=(7, 6))

    # Draw arrows
    for process, targets in graph.items():
        for target in targets:

            if (process, target) in deadlock_edges:
                color = "red"
            else:
                color = "gray"

            plt.annotate(
                "",
                xy=positions[target],
                xytext=positions[process],
                arrowprops=dict(
                    arrowstyle="->",
                    color=color,
                    linewidth=2,
                    shrinkA=20,
                    shrinkB=20
                )
            )

    # Draw process nodes
    for process, (x, y) in positions.items():

        if process in deadlock_processes:
            color = "red"
        else:
            color = "royalblue"

        plt.scatter(x, y, color=color, s=1400)

        plt.text(
            x, y, process,
            color="white",
            ha="center",
            va="center"
        )

    plt.title("Wait-for Graph - Deadlock Detection")

    plt.axis("off")
    plt.axis("equal")
    plt.show()

    print("Detected cycles:", cycles)

if __name__ == "__main__":

    wait_for = {
        "P1": ["P2"],
        "P2": ["P1"],
        "P3": ["P4"],
        "P4": ["P3"]
    }

    draw_wait_for_graph(wait_for)