import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from scipy.interpolate import interp1d
from scipy.stats import linregress

df = pd.read_csv("transfer_characteristics_eta0_all.csv")

# Constant-current threshold (A)
Id_threshold = 1.0

vds_list = []
vth_list = []

for vd in sorted(df["Vd"].unique()):

    # Use absolute drain current for PMOS
    sub = df[df["Vd"] == vd].copy()

    sub["Id_abs"] = np.abs(sub["Id"])

    # Sort by gate voltage
    sub = sub.sort_values("Vg")

    if len(sub) < 2 or sub["Id_abs"].max() < Id_threshold:
        print(f"Skipping Vd = {vd:.2f}: Id too low or insufficient data.")
        continue

    try:
        if not (np.any(sub["Id_abs"] <= Id_threshold) and
                np.any(sub["Id_abs"] >= Id_threshold)):
            print(f"Skipping Vd = {vd:.2f}: Threshold not crossed.")
            continue

        f_interp = interp1d(sub["Id_abs"], sub["Vg"], kind="linear")

        vth = float(f_interp(Id_threshold))

        vds_list.append(vd)
        vth_list.append(vth)

        print(f"Vd = {vd:.2f}, Vth = {vth:.4f}")

    except Exception as e:
        print(f"Error at Vd = {vd:.2f}: {e}")

# -------------------------------------------------
# ETA0 Extraction
# -------------------------------------------------
if len(vds_list) >= 2:

    slope, intercept, *_ = linregress(vds_list, vth_list)

    eta0 = -slope
    vth0 = intercept

    plt.figure(figsize=(6,4))
    plt.plot(vds_list, vth_list, 'o', label="Extracted Vth")
    plt.plot(vds_list,
             intercept + slope*np.array(vds_list),
             '-',
             label=f"ETA0 = {eta0:.4f}")

    plt.xlabel("VDS (V)")
    plt.ylabel("VTH (V)")
    plt.title("PMOS ETA0 Extraction")
    plt.grid(True)
    plt.legend()
    plt.tight_layout()
    plt.savefig("vth_vds_eta0_pmos.png", dpi=150)
    plt.close()

    print("\n========== Results ==========")
    print(f"ETA0 = {eta0:.6f}")
    print(f"VTH0 = {vth0:.6f}")

else:
    print("Not enough valid points.")
