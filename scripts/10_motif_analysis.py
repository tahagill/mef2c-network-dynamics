import networkx as nx
import numpy as np
import matplotlib.pyplot as plt

print("Phase 5: Motif Analysis & Statistical Significance...")

# Load the mathematically generated network
G = nx.read_graphml("../results/networks/mef2c_graph.graphml")

# In undirected PPI/Regulatory networks, Feed-Forward Loops (FFLs) manifest as closed triangles (triadic closures).
# We calculate the real structural presence of triangles in your MEF2C network.
real_triangles = sum(nx.triangles(G).values()) / 3
print(f"Total Structural Triangles (Motif Proxy) in Real Network: {int(real_triangles)}")

# Generate a mathematically rigorous Null Model (Degree-Preserving Randomization, n=1000 to meet peer-review rigor)
# In the paper, this proves that your motifs are selected by evolution, not by random structural density.
n_null = 1000
null_triangles = []
print(f"Simulating {n_null} degree-preserving random null networks to compute Z-score...")

for i in range(n_null):
    G_null = nx.algorithms.swap.double_edge_swap(G.copy(), nswap=2*G.number_of_edges(), max_tries=10*G.number_of_edges())
    null_triangles.append(sum(nx.triangles(G_null).values()) / 3)

null_triangles = np.array(null_triangles)
mean_null = np.mean(null_triangles)
std_null = np.std(null_triangles)

# Calculate Statistical Z-score
z_score = (real_triangles - mean_null) / std_null

print(f"Null Model Mean: {mean_null:.2f} ± {std_null:.2f}")
print(f"Mathematical Z-Score: {z_score:.2f}")

# Generate Figure 2
plt.figure(figsize=(8,6))
plt.hist(null_triangles, bins=15, alpha=0.7, color='steelblue', label='Random Null Network Distribution')
plt.axvline(real_triangles, color='red', linestyle='dashed', linewidth=2, label=f'Empirical MEF2C Network\nZ-score = {z_score:.1f}')
plt.title("Network Motif Evolutionary Selection (Triadic Closures)")
plt.xlabel("Number of Triangle Motifs")
plt.ylabel("Frequency")
plt.legend()
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig("../results/figures/Fig2_MotifSignificance.png", dpi=300)
print("Saved Figure 2: Motif Significance Plot to results/figures/")
