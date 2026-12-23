from plot import plot_graph
from progress import show_progress

from generate import generate_nodes, make_graph
from hampath import count_walks, count_ham_path

def main():
    while True:
        try:
            nodes_between_s_and_t = int(input("Enter number of nodes between s and t (recommended between 3 and 10):\n"))
        except ValueError:
            print("please enter a number")
            continue
        if nodes_between_s_and_t >= 0:
            break
        print("number must be at least 0")
        
    
    while True:
        try:
            probabillity_factor =  float(input("Enter probabillity factor p for node connections (between 0 and 1):\n"))
        except ValueError:
            print("please enter a number")
            continue
        if 0 <= probabillity_factor <= 1:
            break
        print("please enter a number from 0 to 1")

    nodes = generate_nodes(nodes_between_s_and_t)
    graph = make_graph(nodes, probabillity_factor)

    num_of_walks = count_walks(nodes, graph, show=True)
    print("number of walks:", num_of_walks)
    num_of_dirham_paths = count_ham_path(nodes, graph)
    print("number of DirHamPaths:", num_of_dirham_paths)

    plot_graph(nodes, graph)
main()