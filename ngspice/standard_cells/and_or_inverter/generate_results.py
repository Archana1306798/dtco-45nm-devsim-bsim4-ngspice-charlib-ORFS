import pandas as pd
import matplotlib.pyplot as plt
import sys

name = sys.argv[1]

# To generate csv file
df = pd.read_csv(f"results/{name}_transient.dat", sep=r"\s+")

df.to_csv(f"results/{name}_transient.csv", index=False)

# To generate plot
# Read ngspice transient data
#df = pd.read_csv("results/HAX1_transient.dat", sep=r"\s+")

time_ns = df.iloc[:, 0] * 1e9

signals = df.columns[1:]

# Create vertically stacked plots
fig, axes = plt.subplots(
    len(signals), 1,
    figsize=(12, 10),
    sharex=True
)

for ax, signal in zip(axes, signals):

    ax.plot(time_ns, df[signal], linewidth=2.5)

    ax.set_ylabel(f"{signal} (V)")
    ax.set_ylim(-0.1, 1.1)
    ax.grid(True, linestyle="--", alpha=0.5)

axes[-1].set_xlabel("Time (ns)")

fig.suptitle(f"{name} Transient Response - 45 nm", fontsize=14)

plt.tight_layout()

plt.savefig(
    f"results/{name}_transient.png",
    dpi=75,
    bbox_inches="tight"
)

plt.close()

print("csv and png files are generated")


