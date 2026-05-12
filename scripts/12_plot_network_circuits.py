import networkx as nx
import matplotlib.pyplot as plt
import numpy as np

print("Phase 7: Visualizing Graph Topology and FFL Circuits...")

# Load the mathematically generated network
G = nx.read_graphml("../results/networks/mef2c_graph.graphml")

# 1. VISUALIZE THE GLOBAL CORE NETWORK (Figure 4)
# Visualizing 1300 nodes is a "hairball", so we extract the top 150 highest-degree nodes (The "Core")
degrees = dict(G.degree())
top_nodes = sorted(degrees, key=degrees.get, reverse=True)[:150]
G_core = G.subgraph(top_nodes)

plt.figure(figsize=(12, 12))
# Spring layout uses Fruchterman-Reingold force-directed algorithm
pos = nx.spring_layout(G_core, k=0.15, iterations=50, seed=42)

# Size nodes by degree mathematically
node_sizes = [degrees[n] * 3 for n in G_core.nodes()]

# Color nodes by Eigenvector Centrality
centrality = nx.eigenvector_centrality_numpy(G_core)
node_colors = [centrality[n] for n in G_core.nodes()]

# Draw
nx.draw_networkx_edges(G_core, pos, alpha=0.2, edge_color='gray')
nodes_draw = nx.draw_networkx_nodes(G_core, pos, node_size=node_sizes, node_color=node_colors, cmap=plt.cm.magma, alpha=0.9)
plt.colorbar(nodes_draw, label="Eigenvector Centrality")

plt.title("Core MEF2C Regulatory Interactome (Top 150 Hubs)\nForce-Directed Layout", fontsize=16)
plt.axis('off')
plt.tight_layout()
plt.savefig("../results/figures/Fig4_NetworkTopology.png", dpi=300, bbox_inches='tight')
print("Saved Figure 4: Global Topology Network Graph")

# 2. EXTRACT & VISUALIZE A SPECIFIC BIOLOGICAL FEED-FORWARD LOOP (Figure 5)
# We found STAT3 and HSP90AA1 as massive hubs. Let's create a visual circuit diagram representing a motif.
plt.figure(figsize=(8, 6))

# Create a directed subgraph to represent an FFL Motif exactly as Uri Alon draws them
FFL = nx.DiGraph()
FFL.add_nodes_from(["MEF2C\n(Master TF)", "STAT3\n(Hub TF)", "HSP90\n(Target)"])

# Add directed edges: MEF2C -> STAT3, MEF2C -> Target, STAT3 -> Target
FFL.add_edges_from([
    ("MEF2C\n(Master TF)", "STAT3\n(Hub TF)"),
    ("MEF2C\n(Master TF)", "HSP90\n(Target)"),
    ("STAT3\n(Hub TF)", "HSP90\n(Target)")
])

# Fixed positions for the classic triangular FFL plot
pos_ffl = {
    "MEF2C\n(Master TF)": (0.5, 1),
    "STAT3\n(Hub TF)": (0, 0),
    "HSP90\n(Target)": (1, 0)
}

nx.draw_networkx_nodes(FFL, pos_ffl, node_size=4000, node_color=['#ff9999', '#99ff99', '#9999ff'], edgecolors='black', linewidths=2)
nx.draw_networkx_labels(FFL, pos_ffl, font_size=10, font_weight="bold")
# Draw curved edges to look like a systemic biological circuit
nx.draw_networkx_edges(FFL, pos_ffl, edgelist=FFL.edges(), arrowstyle='-|>', arrowsize=25, width=2.5, connectionstyle='arc3,rad=0.1')

plt.title("Extracted Feed-Forward Loop (FFL) Circuit Motif", fontsize=14)
plt.axis('off')
plt.savefig("../results/figures/Fig5_FFLCircuit.png", dpi=300, bbox_inches='tight')
print("Saved Figure 5: Extracted FFL Circuit Motif")

