# MEF2C Network Dynamics & Haploinsufficiency Modeling

This repository contains the codebase, network topologies, and mathematical models for investigating MEF2C Haploinsufficiency Syndrome (MHS).

## The Core Question
Why does losing just one copy of the *MEF2C* gene (a 50% reduction in gene dosage) cause such severe neurological and cardiovascular collapse? A purely linear view of genetics might assume that a 50% drop in a transcription factor would just result in 50% less downstream product. But clinical reality shows total systemic failure.

To figure out why, this project bridges the gap between raw sequencing data and theoretical physics. We transition from bulk transcriptomics to network graph theory, and finally to ordinary differential equations (ODEs), to show that MHS is fundamentally a network threshold problem.

## What's in this Repository?

The analysis is broken down into a few major phases (found in the `scripts/` directory):

### 1. Preprocessing & Peak Calling
We started with raw human ChIP-Seq alignments. Using MACS3, we mapped exactly where MEF2C binds across the genome. We applied strict cutoffs (FDR < 0.05) and deliberately restricted our focus to the immediate promoter window (-2000 to +1000 bp of the TSS) to ensure high-confidence *cis*-regulatory edges and avoid the mathematical noise of distal enhancers.
* **Result:** Moving from Wild-Type (~11k targets) to Heterozygous (~5k targets) to Knockout (83 targets) shows a massive, non-linear drop-off in binding capacity.

### 2. Network Topology & Graph Theory
We took the high-confidence MEF2C targets and ran them through the STRING database to extract known physiological interactions. This generated a massive 1,336-node undirected graph.
* **Result:** The network forms a strict scale-free architecture anchored by heavily connected hubs (like STAT3 and HSP90). When we simulated random genetic damage, the network held up fine. But when we simulated targeted attacks against those central hubs, the entire biological structure collapsed instantly.

### 3. Motif Analysis (Finding the Logic Gates)
Is the shape of this network an accident? To find out, we looked for specific architectural "motifs" — specifically Coherent Feed-Forward Loops (FFLs), which act like biological "AND-gates" that filter out transient noise. 
* **Result:** We compared our real MEF2C network against 1,000 degree-preserving randomized null models. The empirical network showed an enormous statistical preference for FFLs ($Z \approx 180$), validating that this structure is an evolutionarily selected feature, just a random byproduct of dense connections.

### 4. ODE Phase Plane Modeling
Finally, we modeled the Coherent Feed-Forward Loops using Hill kinetics. We wanted to see what happens dynamically when you cut the incoming MEF2C signal by 50%.
* **Result:** Plotting the ODE phase planes revealed a stark threshold effect. At 100% dosage, the system vectors guide the cell to full activation. At 50% dosage, the kinetic flow fails to clear the required dissociation constants, and the entire system collapses back to zero. This demonstrates mechanically why heterezygous MEF2C mutations act like total physical knockouts downstream.

## Running the Code
The pipeline scripts are numbered sequentially in the `/scripts` folder. 
* Scripts `01` through `07` are bash arrays handling the raw sequencing downloads (SRA), alignment, and MACS3 peak calling. (Note: Running the alignments requires significant compute and storage).
* Scripts `08` through `13` are Python scripts that handle the graph theory, motif randomization, ODE solvers, and Pareto frontier modeling.

## Code Dependencies
* `networkx` for graph manipulation
* `scipy` / `numpy` for ODE solving and statistical null models
* `matplotlib` for phase plane and network layouts
* `MACS3` for upstream peak calling

## Notes & Limitations
This pipeline utilizes STRING data, which inherently carries literature bias (genes like STAT3 appear as massive hubs partly because they are intensely studied). Additionally, the ODEs act as phenomenological models demonstrating macroscopic threshold collapse, using uniform theoretical parameters ($\alpha=10$, $\gamma=0.5$, $K=3$) rather than attempting to derive exact *in vivo* kinetic rates for all 1,336 proteins.
