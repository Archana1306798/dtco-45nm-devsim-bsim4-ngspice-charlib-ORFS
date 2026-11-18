import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# === SETTINGS ===
csv_file = "vg_id_deltavth.csv"  # <-- Replace with your CSV filename
Id_threshold = 1e-6  # constant current threshold method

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

    # Look for Id crossing threshold
    if np.any(id_vals >= Id_threshold):
        idx = np.argmax(id_vals >= Id_threshold)
        if idx == 0:
            vth = vg_vals[0]
        else:
            # Linear interpolation
            x1, x2 = vg_vals[idx - 1], vg_vals[idx]
            y1, y2 = id_vals[idx - 1], id_vals[idx]
            vth = x1 + (Id_threshold - y1) * (x2 - x1) / (y2 - y1)
        vth_list.append(vth)
    else:
        vth_list.append(np.nan)  # Vth undefined here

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
coeffs = np.polyfit(vds_arr[valid], vth_arr[valid], 1)
slope, intercept = coeffs
deltavth = -slope

print(f"Extracted DELTAVTH = {deltavth:.5f} V/V")
print(f"Intercept Vth0     = {intercept:.5f} V")

