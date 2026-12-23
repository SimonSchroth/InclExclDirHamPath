import random

def generate_nodes(num_of_nodes):
    start_node = ["s"]
    end_node = ["t"]

    middle_nodes = []
    for i in range(num_of_nodes):
        middle_nodes.append(f"v{i}")

    nodes = start_node + middle_nodes + end_node
    return nodes

def make_graph(list_of_nodes, p):
    graph = []
    for start in list_of_nodes:
        for end in list_of_nodes:
            if start == end or start == "t" or end == "s":
                continue
            else:
                if random.random() < p:
                    graph.append((start, end))

    return graph