import matplotlib.pyplot as plt
import numpy as np

# ----------------------------
# Raw data (from your question)
# ----------------------------

data = {
    22: {
        "threads": [1, 2, 4, 16, 64, 256, 1024],
        "time":    [0.4704, 0.2463, 0.1331, 0.0434, 0.0338, 0.0444, 0.0793],
    },
    26: {
        "threads": [1, 2, 4, 16, 64, 256, 1024],
        "time":    [8.9389, 4.7721, 2.4797, 0.6995, 0.4193, 0.4939, 0.4837],
    }
}

# ----------------------------
# Compute speedup and efficiency
# ----------------------------

results = {}

for k, vals in data.items():
    threads = np.array(vals["threads"])
    times = np.array(vals["time"])
    T1 = times[threads == 1][0]
    speedup = T1 / times
    efficiency = speedup / threads
    results[k] = {"threads": threads, "speedup": speedup, "efficiency": efficiency}

# ----------------------------
# Plot stacked subplots
# ----------------------------

fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(8, 10), sharex=True)

for k, vals in results.items():
    ax1.plot(vals["threads"], vals["speedup"], marker="o", label=f"k={k}")
    ax2.plot(vals["threads"], vals["efficiency"], marker="o", label=f"k={k}")

# Top plot: Speedup
ax1.set_xscale("log", base=2)
ax1.set_ylabel("Speedup ($T_1 / T_p$)")
ax1.set_title("Speedup vs Threads")
ax1.grid(True, which="both", ls="--", lw=0.5)
ax1.legend()

# Bottom plot: Efficiency
ax2.set_xscale("log", base=2)
ax2.set_xlabel("Threads (log₂ scale)")
ax2.set_ylabel("Efficiency ($S / P$)")
ax2.set_title("Efficiency vs Threads")
ax2.grid(True, which="both", ls="--", lw=0.5)
ax2.legend()

plt.suptitle("Parallel Merge Sort: Speedup & Efficiency for k=22 and k=26", fontsize=14)
plt.tight_layout(rect=[0, 0, 1, 0.96])
plt.savefig("speedup_efficiency_k22_k26.png", dpi=300, bbox_inches="tight")
plt.show()
