import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import odeint

print("Phase 6: ODE Phase Plane & Steady State Modeling (Haploinsufficiency)...")

# We mathematically model a Coherent Feed-Forward Loop (FFL) driven by MEF2C.
# MEF2C (S) -> Target (Y) -> Sub-target (Z) AND MEF2C (S) -> Sub-target (Z)

# Non-linear Hill Kinetics
def hill(x, K, n):
    return (x**n) / (K**n + x**n)

# Systems Biology ODE Model
def ffl_model(vars, t, S):
    Y, Z = vars
    # Biological kinetic parameters
    alpha_y, alpha_z = 2.0, 2.0  # Production rates
    gamma_y, gamma_z = 1.0, 1.0  # Degradation rates
    K, n = 0.5, 2                # Dissociation constant and Hill coefficient
    
    # Y is activated by S
    dYdt = alpha_y * hill(S, K, n) - gamma_y * Y
    # Z is activated by both S AND Y (Coherent FFL AND-Gate)
    dZdt = alpha_z * hill(S, K, n) * hill(Y, K, n) - gamma_z * Z
    
    return [dYdt, dZdt]

# Generate Phase Space Arrays
y = np.linspace(0, 2.5, 20)
z = np.linspace(0, 2.5, 20)
Y, Z = np.meshgrid(y, z)

plt.figure(figsize=(15, 5))

# We map the three biological conditions of your data
# S_val is the dosage of MEF2C
conditions = [
    ("Control (Wild-Type)", 1.0, 131),   # 100% Dose
    ("Heterozygous (HET)", 0.5, 132),    # 50% Dose
    ("Knockout (KO)", 0.0, 133)          # 0% Dose
]

for title, S_val, subplot_pos in conditions:
    plt.subplot(subplot_pos)
    dY = np.zeros_like(Y)
    dZ = np.zeros_like(Z)
    
    for i in range(Y.shape[0]):
        for j in range(Y.shape[1]):
            dY[i,j], dZ[i,j] = ffl_model([Y[i,j], Z[i,j]], 0, S_val)
            
    # Calculate vector magnitude for quiver plot aesthetics        
    M = np.hypot(dY, dZ)
    M[M == 0] = 1.0
    
    plt.quiver(Y, Z, dY/M, dZ/M, M, cmap='viridis', pivot='mid', alpha=0.8)
    
    # Algebraically solve for stable Steady States
    ss_Y = 2.0 * hill(S_val, 0.5, 2)
    ss_Z = 2.0 * hill(S_val, 0.5, 2) * hill(ss_Y, 0.5, 2)
    
    plt.plot(ss_Y, ss_Z, 'ro', markersize=10, markeredgecolor='black', label="Stable Steady State")
    plt.title(f"{title} | MEF2C Dose = {S_val}")
    plt.xlabel("[Intermediate Target Y]")
    plt.ylabel("[Downstream Target Z]")
    if subplot_pos == 131: 
        plt.legend(loc="upper left")

plt.tight_layout()
plt.savefig("../results/figures/Fig3_PhasePlanes.png", dpi=300)
print("Saved Figure 3: Phase Portraits to results/figures/")
