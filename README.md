# Counting Directed Hamiltonian Paths with Inclusion-Exclusion

I wrote this for my seminar "Selected Topics in Algorithms" to get
familiar with the inclusion-exclusion principle.

The program generates a random directed graph with a start node s and
an end node t. It counts all paths from s to t that visit every node
exactly once.

## Idea
1. Count all walks from s to t with n-1 edges (dynamic programming).
2. Do the same for every subset of deleted nodes.
3. Add or subtract the results, depending on the size of the subset.

Running time: O*(2^n), so keep it to about 16 nodes between s and t.

## Usage
    pip install networkx matplotlib
    python main.py

## Reference
F. V. Fomin, D. Kratsch: Exact Exponential Algorithms, Springer, 2010,
Section 4.2.2

The plotting and progress bar helpers were written with the help of Claude.
