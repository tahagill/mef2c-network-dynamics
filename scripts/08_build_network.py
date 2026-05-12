import requests
import networkx as nx
import pandas as pd
import os

print("Starting Phase 3: Graph Construction via STRING API")

# 1. Identify high-confidence genes (Intersection of both WT Control replicates)
annot_dir = "../results/annotated_genes"
d4n_genes = set(open(f"{annot_dir}/Control_D4N_peaks_target_genes.txt").read().splitlines())
c42n_genes = set(open(f"{annot_dir}/Control_42N_peaks_target_genes.txt").read().splitlines())

# Find the robust consensus targets
consensus_genes = list(d4n_genes.intersection(c42n_genes))
# Remove empty strings if any
consensus_genes = [g for g in consensus_genes if g.strip()]

print(f"Total consensus MEF2C targets across both WT controls: {len(consensus_genes)}")

# To prevent overwhelming the STRING API (which caps around 2000), 
# we'll take the top 1500 genes as our core regulatory network module for this motif analysis.
# In a full paper run, we would download the entire STRING database locally.
core_genes = consensus_genes[:1500] 

# Add MEF2C explicitly to ensure the Hub is present
if "MEF2C" not in core_genes:
    core_genes.append("MEF2C")

print(f"Querying STRING database for {len(core_genes)} core genes...")

# 2. STRING API Query
string_api_url = "https://string-db.org/api/tsv/network"
params = {
    "identifiers": "%0d".join(core_genes), # payload
    "species": 9606, # Human
    "required_score": 400, # Medium confidence
    "network_type": "functional"
}

response = requests.post(string_api_url, data=params)

if response.status_code == 200:
    os.makedirs("../results/networks", exist_ok=True)
    out_file = "../results/networks/mef2c_string_network.tsv"
    with open(out_file, 'w') as f:
        f.write(response.text)
    print(f"Network edges successfully saved to {out_file}")
    
    # 3. Build the Mathematical Graph using NetworkX
    G = nx.Graph()
    lines = response.text.strip().split('\n')
    header = lines[0].split('\t')
    
    edges_added = 0
    for line in lines[1:]:
        parts = line.split('\t')
        if len(parts) >= 3:
            nodeA, nodeB, score = parts[0], parts[1], float(parts[5])
            G.add_edge(nodeA, nodeB, weight=score)
            edges_added += 1
            
    # Export as GraphML for viewing mathematically inside Cytoscape or Python plotting
    nx.write_graphml(G, "../results/networks/mef2c_graph.graphml")
    
    print("\n--- Network Mathematical Topology ---")
    print(f"Nodes (Proteins/Genes): {G.number_of_nodes()}")
    print(f"Edges (Interactions): {G.number_of_edges()}")
    
    # Quick Centrality Check
    degree_dict = dict(G.degree())
    most_connected = sorted(degree_dict.items(), key=lambda x: x[1], reverse=True)[:5]
    print(f"Top 5 Degree Hubs: {most_connected}")
    
else:
    print(f"Error querying STRING: {response.status_code}")

