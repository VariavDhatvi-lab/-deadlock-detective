
import matplotlib.pyplot as plt
import math


def draw_rag(processes, resources, allocation, requests):

    # Calculate node positions
    positions = {}

    total_nodes = len(processes) + len(resources)

    for i, process in enumerate(processes):
        angle = 2 * math.pi * i / total_nodes
        positions[process] = (
            2 * math.cos(angle),
            2 * math.sin(angle)
        )

    for i, resource in enumerate(resources):
        angle = 2 * math.pi * (i + len(processes)) / total_nodes
        positions[resource] = (
            2 * math.cos(angle),
            2 * math.sin(angle)
        )

    plt.figure(figsize=(8, 7))

    # Draw allocation edges: Resource -> Process
    for process, held_resources in allocation.items():
        for resource in held_resources:

            plt.annotate(
                "",
                xy=positions[process],
                xytext=positions[resource],
                arrowprops=dict(
                    arrowstyle="->",
                    color="green",
                    linewidth=2,
                    shrinkA=20,
                    shrinkB=20
                )
            )

    # Draw request edges: Process -> Resource
    for process, requested_resources in requests.items():
        for resource in requested_resources:

            plt.annotate(
                "",
                xy=positions[resource],
                xytext=positions[process],
                arrowprops=dict(
                    arrowstyle="->",
                    color="red",
                    linewidth=2,
                    shrinkA=20,
                    shrinkB=20
                )
            )

    # Draw process nodes
    for process in processes:
        x, y = positions[process]

        plt.scatter(x, y, color="royalblue", s=1200)
        plt.text(
            x, y, process,
            color="white",
            ha="center",
            va="center"
        )

    # Draw resource nodes
    for resource in resources:
        x, y = positions[resource]

        plt.scatter(x, y, color="seagreen", s=1200, marker="s")
        plt.text(
            x, y, resource,
            color="white",
            ha="center",
            va="center"
        )

    plt.title("Resource Allocation Graph")
    plt.axis("off")
    plt.axis("equal")
    plt.show()
