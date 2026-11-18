#!/usr/bin/env python3

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# --------------------------------------------------
# Configuration
# --------------------------------------------------

csv_file = "vg_id_data.csv"

# Thermal voltage at 300 K
VT = 0.02585

# --------------------------------------------------
# Read CSV
# --------------------------------------------------

df = pd.read_csv(csv_file)

print("Columns:", df.columns.tolist())

# Update these names if needed
vg = df["Vg"].values
idrain = np.abs(df["Id"].values)

print("Minimum Id =", np.min(idrain))
print("Maximum Id =", np.max(idrain))

# Remove zero or negative currents
mask = idrain > 1e-20
vg = vg[mask]
idrain = idrain[mask]

log_id = np.log10(idrain)

# --------------------------------------------------
# Automatically choose subthreshold region
# --------------------------------------------------

# Use current between 1e-12 and 1e-8 A/cm
mask_sub = (idrain >= 1e-4) & (idrain <= 1e-2)

if np.sum(mask_sub) < 5:
    raise RuntimeError(
        "Not enough points in subthreshold region.\n"
        "Increase Vg resolution or modify current limits."
    )

vg_sub = vg[mask_sub]
log_sub = log_id[mask_sub]

# --------------------------------------------------
# Linear fit
# --------------------------------------------------

coeff = np.polyfit(vg_sub, log_sub, 1)

slope = coeff[0]

# --------------------------------------------------
# Subthreshold Swing
# --------------------------------------------------

SS = 1.0 / slope * 1000.0

# --------------------------------------------------
# NFACTOR
# --------------------------------------------------

nfactor = SS / (2.303 * VT * 1000)

print("\n========== Results ==========")
print(f"Slope               : {slope:.4f} decades/V")
print(f"Subthreshold Swing  : {SS:.2f} mV/dec")
print(f"NFACTOR             : {nfactor:.3f}")

# --------------------------------------------------
# Plot
# --------------------------------------------------

plt.figure(figsize=(7,5))
plt.semilogy(vg, idrain, 'bo-', label='Simulation')
plt.semilogy(vg_sub, idrain[mask_sub], 'ro', label='Fit Region')
plt.xlabel("VGS (V)")
plt.ylabel("Drain Current (A/cm)")
plt.grid(True, which='both')
plt.legend()
plt.tight_layout()
#plt.show()
plt.savefig("Id_Vg_subthreshold_fit.png", dpi=75)
plt.close()


