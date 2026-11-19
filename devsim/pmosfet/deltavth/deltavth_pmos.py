import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# === SETTINGS ===
csv_file = "vg_id_deltavth.csv"  # <-- Replace with your CSV filename
Id_threshold = -1.0  # constant current threshold method

# === LOAD CSV ===
df = pd.read_csv(csv_file)
df.columns = df.columns.str.strip()  # remove whitespace

# === EXTRACT Vth for each Vds ===
vds_values = sorted(df["Vd"].unique())
vth_list = []

for vd in vds_values:
    df_vd = df[df["Vd"] == vd].sort_values("Vg")
    vg_vals = df_vd["Vg"].values
    id_vals = df_vd["Id"].values

    # Ensure PMOS threshold is crossed
#    above_thresh = id_vals > Id_threshold
#    below_thresh = id_vals <= Id_threshold

#    crossing_idx = np.where(np.logical_and(above_thresh[:-1], below_thresh[1:]))[0]
    crossing_idx = np.where(np.logical_and(id_vals[:-1] <= Id_threshold,
                                           id_vals[1:] > Id_threshold))[0]

    if len(crossing_idx) > 0:
        idx = crossing_idx[0]
        x1, x2 = vg_vals[idx], vg_vals[idx + 1]
        y1, y2 = id_vals[idx], id_vals[idx + 1]

        # Linear interpolation for Vth
        vth = x1 + (Id_threshold - y1) * (x2 - x1) / (y2 - y1)
        vth_list.append(vth)
    else:
        vth_list.append(np.nan)  # no crossing found

for vd, vth in zip(vds_values, vth_list):
    print(f"Vd = {vd:.2f} V, Vth = {vth}")

# === PLOT Vth vs Vds ===
vds_arr = np.array(vds_values)
vth_arr = np.array(vth_list)

plt.plot(vds_arr, vth_arr, 'o-')
plt.xlabel("Vds (V)")
plt.ylabel("Vth (V)")
plt.title("Extracted Vth vs Vds")
plt.grid(True)
plt.tight_layout()
plt.savefig("id_vg_deltavth.png", dpi=75)
plt.close()

# === FIT LINE to get DELTAVTH ===
valid = ~np.isnan(vth_arr)
if np.sum(valid) >= 2:
    coeffs = np.polyfit(vds_arr[valid], vth_arr[valid], deg=1)
    delta_vth = coeffs[0]
    vth0 = coeffs[1]

    print(f"\nExtracted DELTAVTH = {delta_vth:.5f} V/V")
    print(f"Intercept Vth0     = {vth0:.5f} V")
else:
    print("\nNot enough valid Vth points to extract DELTAVTH.")
    


