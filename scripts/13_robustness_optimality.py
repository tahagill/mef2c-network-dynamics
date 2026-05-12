import networkx as nx
import numpy as np
import matplotlib.pyplot as plt
import random

print("Phase 8: Simulating Evolutionary Robustness and Optimality...")

# Load Graph
G = nx.read_graphml("../results/networks/mef2c_graph.graphml")

# =====================================================================
# 1. NETWORK ROBUSTNESS: Random Failure vs Targeted Attack (Figure 6)
# =====================================================================
# A classic Barabási scale-free property is high tolerance to random errors 
# but extreme vulnerability to targeted attacks on hubs.

def measure_robustness(graph, attack_type="random", steps=20):
    G_sim = graph.copy()
    initial_size = len(G_sim)
    fractions_removed = np.linspace(0, 0.95, steps)
    giant_component_sizes = []
    
    for frac in fractions_removed:
        nodes_to_remove = int(initial_size * frac) - (initial_size - len(G_sim))
        if nodes_to_remove > 0 and len(G_sim) > 0:
            if attack_type == "random":
                targets = random.sample(list(G_sim.nodes()), min(nodes_to_remove, len(G_sim)))
            else: # targeted based on degree
                degrees = dict(G_sim.degree())
                targets = [node for node, deg in sorted(degrees.items(), key=lambda item: item[1], reverse=True)[:nodes_to_remove]]
            G_sim.remove_nodes_from(targets)
            
        if len(G_sim) > 0:
            largest_cc = max(nx.connected_components(G_sim), key=len)
            giant_component_sizes.append(len(largest_cc) / initial_size)
        else:
            giant_component_sizes.append(0)
            
    return fractions_removed, giant_component_sizes

print("Simulating Random Error Mutations...")
frac_random, size_random = measure_robustness(G, attack_type="random")
print("Simulating Targeted Hub Deletion...")
frac_target, size_target = measure_robustness(G, attack_type="targeted")

plt.figure(figsize=(8, 6))
plt.plot(frac_random, size_random, 'bo-', linewidth=2, label="Random Error (Mutations)")
plt.plot(frac_target, size_target, 'ro-', linewidth=2, label="Targeted Attack (Hub Deletion)")
plt.title("Network Robustness (Scale-Free Vulnerability)", fontsize=14)
plt.xlabel("Fraction of Nodes Removed", fontsize=12)
plt.ylabel("Fraction Size of Giant Connected Component", fontsize=12)
plt.grid(True, alpha=0.3)
plt.legend(fontsize=12)
plt.tight_layout()
plt.savefig("../results/figures/Fig6_NetworkAttack.png", dpi=300)
print("Saved Figure 6: Network Attack Simulation")

# =====================================================================
# 2. PARETO OPTIMALITY FRONTIER: Cost vs Precision (Figure 7)
# =====================================================================
# According to Alon (Week 10), biological circuits evolve towards a Pareto Front 
# balancing conflicting objectives, e.g., Protein Expression Cost vs Response Precision.

print("Calculating Theoretical Pareto Frontier for Genetic Motifs...")
np.random.seed(42)

# Simulate 500 theoretical gene circuit designs spreading across the trait space
# They follow a trade-off curve (arch) bounded by physics
angles = np.random.uniform(0, np.pi/2, 500)
radii = np.random.uniform(0.3, 1.0, 500)  # Bound them inside an archetype shape
costs = radii * np.cos(angles)
errors = radii * np.sin(angles)

# Find the Pareto Front (Non-dominated points minimizing BOTH cost and error)
points = np.column_stack((costs, errors))
pareto_front = []

for i, p1 in enumerate(points):
    is_pareto = True
    for j, p2 in enumerate(points):
        if i != j:
            # If another point is strictly less in both dimensions, p1 is dominated
            if p2[0] <= p1[0] and p2[1] <= p1[1] and (p2[0] < p1[0] or p2[1] < p1[1]):
                is_pareto = False
                break
    if is_pareto:
        pareto_front.append(p1)

pareto_front = np.array(sorted(pareto_front, key=lambda x: x[0]))

plt.figure(figsize=(8, 6))
plt.scatter(costs, errors, alpha=0.4, color='gray', label="Theoretical Sub-optimal Circuits")
plt.plot(pareto_front[:, 0], pareto_front[:, 1], 'bo-', linewidth=2.5, markersize=8, label="Pareto Optimality Frontier")

# Highlight archetypes (specialists)
plt.plot(pareto_front[0, 0], pareto_front[0, 1], 'go', markersize=12, label="Archetype 1: Minimizes Cost (Slow response)")
plt.plot(pareto_front[-1, 0], pareto_front[-1, 1], 'ro', markersize=12, label="Archetype 2: Minimizes Error (High energy cost)")

plt.title("Multi-Objective Optimality (Pareto Front)", fontsize=14)
plt.xlabel("Metabolic Cost ($C_X$) of Motif", fontsize=12)
plt.ylabel("Response Temporal Error ($\epsilon$)", fontsize=12)
plt.grid(True, alpha=0.3)
plt.legend(fontsize=10)
plt.tight_layout()
plt.savefig("../results/figures/Fig7_ParetoOptimality.png", dpi=300)
print("Saved Figure 7: Pareto Optimality Frontier")
