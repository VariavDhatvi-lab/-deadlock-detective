
from input_handler import (
    get_system_details,
    get_allocation,
    get_requests
)

from resource import calculate_available, build_wait_for
from cycle_detector import find_all_cycles
from report import display_deadlock_report
from wait_for_visulizer import draw_wait_for_graph
from visualizer import draw_rag

# Collect system details
processes, resources = get_system_details()

# Collect allocation and requests
allocation = get_allocation(processes, resources)
requests = get_requests(processes, resources)

# Calculate available resources
available = calculate_available(resources, allocation)

# Generate wait-for graph
wait_for = build_wait_for(requests, available, allocation)

# Detect cycles
print("\nGenerated Wait-for Graph:")
print(wait_for)

cycles = find_all_cycles(wait_for)

display_deadlock_report(cycles, resources, available)
#display wait_for graph
draw_wait_for_graph(wait_for)
draw_rag(processes, resources, allocation, requests)