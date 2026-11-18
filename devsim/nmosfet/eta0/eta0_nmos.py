import pandas as pd
import numpy as np
from scipy.interpolate import interp1d
from scipy.stats import linregress
import matplotlib.pyplot as plt

# Load data
df = pd.read_csv("transfer_characteristics_eta0_all.csv")
Id_threshold = 1.0 #2e-2  # Adjust if needed

vds_list = []
vth_list = []

for vd in sorted(df["Vd"].unique()):
    sub = df[(df["Vd"] == vd) & (df["Id"] > 0)].sort_values("Vg")

    if len(sub) < 2 or sub["Id"].max() < Id_threshold:
        print(f"Skipping Vd = {vd:.2f}: Id too low or insufficient data.")
        continue

    try:
        if not (np.any(sub["Id"] <= Id_threshold) and np.any(sub["Id"] >= Id_threshold)):
            print(f"Skipping Vd = {vd:.2f}: Threshold not crossed.")
            continue

        f_interp = interp1d(sub["Id"], sub["Vg"], kind="linear")
        vth = float(f_interp(Id_threshold))

        vds_list.append(vd)
        vth_list.append(vth)
        print(f"Vd = {vd:.2f}, Vth = {vth:.4f}")

    except Exception as e:
        print(f"Error at Vd = {vd:.2f}: {e}")

# Fit and plot ETA0
if len(vds_list) >= 2:
    slope, intercept, *_ = linregress(vds_list, vth_list)
    eta0 = -slope
    vth0 = intercept

    plt.plot(vds_list, vth_list, 'o', label="Extracted Vth")
    plt.plot(vds_list, [intercept - slope * vd for vd in vds_list], '-', label=f"Fit: ETA0 = {eta0:.4f}")
    plt.xlabel("Vds (V)")
    plt.ylabel("Vth (V)")
    plt.title("Vth vs Vds - ETA0 Extraction")
    plt.grid(True)
    plt.legend()
    plt.tight_layout()
    plt.savefig("vth_vds_eta0.png", dpi=75)
    plt.close()

    print(f"Extracted ETA0 = {eta0:.4f}")
    print(f"Extracted Vth0 = {vth0:.4f}")
else:
    print("\nNot enough valid Vth points to extract ETA0.")


