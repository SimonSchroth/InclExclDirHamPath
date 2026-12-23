from itertools import combinations
from progress import show_progress

def set_dict_zero(nodes, is_start):
    counts = {}
    for node in nodes:
        counts[node] = 0
    if is_start:
        counts["s"] = 1
    return counts

def count_walks(nodes, graph, show=False):          #show=False turn of the loading screen for every step done by claude
    length_of_HamPath = len(nodes)-1
    total = length_of_HamPath                       #for loading screen done by claude
    old = set_dict_zero(nodes, True)

    while length_of_HamPath > 0:
        new = set_dict_zero(nodes, False)
        for (start, end) in graph:
            new[end] += old[start]
        length_of_HamPath -= 1
        old = new
        if show:
            show_progress(total - length_of_HamPath, total, "walks")
    return old["t"]

def delete_node(graph, node_to_delete):
    new_graph = []
    for (start, end) in graph:
        if start == node_to_delete or end == node_to_delete:
            continue
        else:
            new_graph.append((start, end))
    return new_graph

def count_ham_path(nodes, graph):
    middle_nodes = nodes[1:-1]
    summe = 0

    total = 2 ** len(middle_nodes)                              #for loading screen done by claude
    done = 0                                                    #for loading screen done by claude

    for i in range(len(middle_nodes) + 1):
        for group in combinations(middle_nodes, i):
            new_graph = graph
            for element in group:
                new_graph = delete_node(new_graph, element)
            if i % 2 == 0:
                summe += count_walks(nodes, new_graph)
            else:
                summe -= count_walks(nodes, new_graph)
            done += 1                                           #for loading screen done by claude
            show_progress(done, total, "DirHamPaths")           #for loading screen done by claude
    return summe