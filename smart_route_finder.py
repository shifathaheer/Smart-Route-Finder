import networkx as nx
import matplotlib.pyplot as plt

# Create graph
G = nx.Graph()

# Add roads and distances
G.add_weighted_edges_from([
    ('Home', 'A', 4),
    ('Home', 'B', 2),
    ('A', 'C', 5),
    ('B', 'C', 1),
    ('B', 'D', 7),
    ('C', 'Office', 3),
    ('D', 'Office', 2)
])

# Find shortest route
shortest_path = nx.shortest_path(
    G,
    source='Home',
    target='Office',
    weight='weight'
)

# Find shortest distance
shortest_distance = nx.shortest_path_length(
    G,
    source='Home',
    target='Office',
    weight='weight'
)

# Print output
print("===== SMART ROUTE FINDER =====")
print("Shortest Path:", " -> ".join(shortest_path))
print("Total Distance:", shortest_distance, "km")

# Draw graph
pos = nx.spring_layout(G)

nx.draw(
    G,
    pos,
    with_labels=True,
    node_color='lightblue',
    node_size=2500,
    font_size=10,
    font_weight='bold'
)

# Distance labels
edge_labels = nx.get_edge_attributes(G, 'weight')
nx.draw_networkx_edge_labels(G, pos, edge_labels=edge_labels)

# Highlight shortest path
path_edges = list(zip(shortest_path, shortest_path[1:]))

nx.draw_networkx_edges(
    G,
    pos,
    edgelist=path_edges,
    edge_color='red',
    width=3
)

plt.title("Smart Route Finder using Graph Theory")
plt.show()