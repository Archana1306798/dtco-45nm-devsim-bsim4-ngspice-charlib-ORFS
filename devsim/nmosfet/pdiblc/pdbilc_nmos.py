import pandas as pd
import numpy as np
from scipy.optimize import curve_fit
import matplotlib.pyplot as plt

# Load your CSV
df = pd.read_csv("vd_id_vg_pdiblc.csv")

# Set threshold current (e.g., 1 uA/cm)
Ith = 22.2 #10 #24.56
#Id_vals = group["Id"].values
#Ith = 0.1 * np.max(Id_vals)
# Set Leff in cm (e.g., 50 um)
Leff = 4.5e-6

# Group by Vd and extract Vth using constant current method
vth_data = []

for vd, group in df.groupby("Vd"):
    vg = group["Vg"].values
    id = group["Id"].values

    # Sort for interpolation
    sorted_indices = np.argsort(vg)
    vg = vg[sorted_indices]
    id = id[sorted_indices]

    # Skip if Ith is out of range
    if (id.min() > Ith) or (id.max() < Ith):
        continue

    # Interpolate Vth where Id crosses Ith
    Vth = np.interp(Ith, id, vg)
    vth_data.append((vd, Vth))

# Convert to NumPy array
vth_data = np.array(vth_data)
Vds = vth_data[:, 0]
Vth_measured = vth_data[:, 1]

# Define BSIM DIBL model
def Vth_model(Vds, pdiblc1, pdiblc2, Vth0):
    return Vth0 - pdiblc1 * (Vds / (1 + pdiblc2 * Leff))

# Initial guess
guess = [0.1, 1e3, Vth_measured[0]]

# Curve fitting
params, _ = curve_fit(Vth_model, Vds, Vth_measured, p0=guess, bounds=([0.1, 0, -10], [1.5, 1e7, 10]))
pdiblc1, pdiblc2, Vth0_fit = params

print(f"Extracted PDIBLC1: {pdiblc1:.6f}")
print(f"Extracted PDIBLC2: {pdiblc2:.2f}")
print(f"Extracted Vth0   : {Vth0_fit:.3f} V")

# Plot result
plt.plot(Vds, Vth_measured, 'o', label='Extracted Vth')
plt.plot(Vds, Vth_model(Vds, *params), '-', label='Fitted Model')
plt.xlabel("Vds (V)")
plt.ylabel("Vth (V)")
plt.title("DIBL Curve Fit")
plt.grid()
plt.legend()
plt.tight_layout()
plt.savefig("nmos_pdiblc.png", dpi=75)
plt.close()

