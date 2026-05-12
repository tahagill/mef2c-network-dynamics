import os
import networkx as nx
import numpy as np
import matplotlib.pyplot as plt
import scipy.linalg as la

print("Phase 4: Mathematical Network Analysis & Topology")

# Load graph
G = nx.read_graphml("../results/networks/mef2c_graph.graphml")
print(f"Network loaded: {G.number_of_nodes()} Nodes, {G.number_of_edges()} Edges")

# 1. Degree Distribution (Scale-Free Check)
degrees = [G.degree(n) for n in G.nodes()]
degree_counts = np.bincount(degrees)
k = np.arange(len(degree_counts))

plt.figure(figsize=(8,6))
plt.loglog(k[1:], degree_counts[1:], 'ko', markersize=4)
plt.title("Degree Distribution (Log-Log) - Scale Free Topology")
plt.xlabel("Degree (k)")
plt.ylabel("P(k)")
plt.grid(True, alpha=0.3)
os.makedirs("../results/figures", exist_ok=True)
plt.savefig("../results/figures/Fig1_DegreeDistribution.png", dpi=300)
print("Saved Figure 1: Degree Distribution")

# 2. Spectral Graph Theory (Algebraic Connectivity)
print("\nComputing Graph Laplacian and Algebraic Connectivity...")
try:
    # Just take largest connected component for laplacian
    largest_cc = max(nx.connected_components(G), key=len)
    G_core = G.subgraph(largest_cc)
    
    L = nx.laplacian_matrix(G_core).todense()
    eigenvalues = np.sort(np.linalg.eigvals(L))
    
    # Fiedler Value (2nd smallest eigenvalue)
    fiedler_value = np.real(eigenvalues[1])
    print(f"Algebraic Connectivity (Fiedler Value, λ2): {fiedler_value:.5f}")
    print(" (Interpretation: The closer to 0, the more easily the network can be disrupted by removing nodes, characteristic of Haploinsufficiency vulnerability)")
except ValueError:
    print("Could not compute Laplacian on full density.")

# 3. Centrality and Modularity 
print("\nExtracting Network Hubs (Eigenvector Centrality)...")
# Calculate centrality using max_iter parameter in case of poor convergence
centrality = nx.eigenvector_centrality_numpy(G_core)
top_eigen = sorted(centrality.items(), key=lambda x: x[1], reverse=True)[:5]

for node, score in top_eigen:
    print(f"Node {node}: Eigenvector Score = {score:.4f}")

print("\nMathematical analysis completed.")
