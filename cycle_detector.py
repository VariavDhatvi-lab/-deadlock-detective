def check_cycle(process, graph, visited, path):

    if process in path:
     path.append(process)
     return True
    if process in visited:
        return False

    path.append(process)

    for neighbour in graph[process]:
        if check_cycle(neighbour, graph, visited, path):
            return True

    path.remove(process)
    visited.add(process)

    return False

#graph = {
 #   "P1": ["P2"],
  #  "P2": ["P3"],
   # "P3": []
#}

#visited = set()
#path = []

#for process in graph:
 #   if process not in visited:
  #      if check_cycle(process, graph, visited, path):
   #         print("Cycle detected!")
    #        break
#else:
 #   print("No cycle detected!")

def find_all_cycles(graph):
    cycles = []
    seen = set()

    def dfs(process, path):

        for neighbour in graph[process]:

            if neighbour in path:
                start = path.index(neighbour)
                cycle = path[start:] + [neighbour]

                core = cycle[:-1]
                rotations = [
                  tuple(core[i:] + core[:i])
                  for i in range(len(core))
                ]
                key = min(rotations)

                if key not in seen:
                    seen.add(key)
                    cycles.append(cycle)

            else:
                dfs(neighbour, path + [neighbour])

    for process in graph:
        dfs(process, [process])

    return cycles