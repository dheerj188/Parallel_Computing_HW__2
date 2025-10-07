import matplotlib.pyplot as plt
import numpy as np

# ===============================
# Data
# ===============================
threads = np.array([1, 2, 4, 16, 64, 256, 1024])

times = {
    12: np.array([0.0012, 0.0017, 0.0011, 0.0019, 0.0032, 0.0117, 0.0490]),
    20: np.array([0.1091, 0.0582, 0.0320, 0.0116, 0.0104, 0.0235, 0.0685]),
    28: np.array([38.6611, 20.0605, 10.5598, 2.9514, 1.4690, 1.6611, 1.8464])
}

# ===============================
# Compute Speedup and Efficiency
# ===============================
speedup = {}
efficiency = {}

for k, t in times.items():
    T1 = t[0]
    S = T1 / t
    E = S / threads
    speedup[k] = S
    efficiency[k] = E

# ===============================
# Plot Speedup
# ===============================
plt.figure(figsize=(10, 6))
for k in times.keys():
    plt.plot(threads, speedup[k], marker='o', label=f'k={k}')
plt.xscale('log', base=2)
plt.title('Speedup vs Number of Threads')
plt.xlabel('Threads (log scale)')
plt.ylabel('Speedup (T₁ / Tₚ)')
plt.grid(True, which="both", ls="--", lw=0.5)
plt.legend()
plt.tight_layout()
plt.show()

# ===============================
# Plot Efficiency
# ===============================
plt.figure(figsize=(10, 6))
for k in times.keys():
    plt.plot(threads, efficiency[k], marker='o', label=f'k={k}')
plt.xscale('log', base=2)
plt.title('Efficiency vs Number of Threads')
plt.xlabel('Threads (log scale)')
plt.ylabel('Efficiency (Speedup / Threads)')
plt.grid(True, which="both", ls="--", lw=0.5)
plt.legend()
plt.tight_layout()
plt.show()
