import math

import matplotlib.pyplot as plt
import networkx as nx


def plot_graph(nodes, graph, filename=None):
    G = nx.DiGraph()
    G.add_nodes_from(nodes)
    G.add_edges_from(graph)

    # s links, t rechts, die mittleren Knoten im Kreis dazwischen
    middle_nodes = nodes[1:-1]
    pos = {"s": (-2, 0), "t": (2, 0)}
    for i, node in enumerate(middle_nodes):
        angle = math.pi / 2 - 2 * math.pi * i / len(middle_nodes)
        pos[node] = (math.cos(angle), math.sin(angle))

    colors = []
    for node in G.nodes:
        if node == "s":
            colors.append("lightgreen")
        elif node == "t":
            colors.append("salmon")
        else:
            colors.append("lightblue")

    plt.figure(figsize=(9, 5))
    nx.draw(G, pos, with_labels=True, node_color=colors, node_size=1000,
            edge_color="gray", arrowsize=16, connectionstyle="arc3,rad=0.15")

    if filename:
        plt.savefig(filename, dpi=200)
    plt.show()