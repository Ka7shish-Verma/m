import matplotlib.pyplot as plt
import networkx as nx

graph = {
'A': ['B', 'C'],
'B': ['D', 'F'],
'C': ['E','G'],
'D': ['I'],
'I': ['J'],
'F': [],
'E': [],
'G': [],
'J': []
    
}

visited = set()

def dfs(visited, graph, node):

    if node not in visited:

'A': []
    
}

visited = set()

def dfs(visited, graph, node):

    if node not in visited:

        print(node)

        visited.add(node)

        for neighbor in graph[node]:

            dfs(visited, graph, neighbor)



print("DFS Traversal starting from node")

dfs(visited, graph, 'A')


G = nx.DiGraph()

for node in graph:

    for neighbor in graph[node]:

        G.add_edge(node, neighbor)

plt.figure(figsize=(8, 5))

pos = nx.spring_layout(G)

nx.draw(G, pos, with_labels=True, node_color='lightblue', node_size=1500, edge_color='gray', font_size=12, font_weight='bold')

plt.title("Graph Visualization for DFS")

plt.show()