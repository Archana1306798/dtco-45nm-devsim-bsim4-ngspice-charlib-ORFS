import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# === Load your Vbs vs Id data ===
data = pd.read_csv("vg_id_data_prwb.csv")  # Update to your filename
Vbs = data['Vb']  # Body bias: 0 to 1 V
Id = data['Id']    # Drain current in A

# === Device parameters ===
Vgs = -1.0      # Gate voltage in V
Vth = -0.6      # Threshold voltage in V (your value)
Vds = -0.05     # Small drain voltage

# === Compute effective mobility ===
mu_eff = np.abs(Id) / (np.abs(Vgs - Vth) * np.abs(Vds))
mu_eff_norm = mu_eff / np.max(mu_eff)
inv_mu = 1 / mu_eff_norm

# === Fit line: 1/mu_eff vs Vbs ===
fit = np.polyfit(Vbs, inv_mu, 1)
slope = fit[0]    # PRWB in arbitrary units (normalized)
intercept = fit[1]

# === Plot ===
plt.plot(Vbs, inv_mu, 'o')
plt.plot(Vbs, np.polyval(fit, Vbs), '--', label=f"Slope = {slope:.3f} (a.u.)")
plt.xlabel("Vbs (V)")
plt.ylabel("1 / u_eff (normalized)")
plt.title("Extract PRWB from body bias sweep")
plt.grid(True)
plt.legend()
plt.savefig("pmos_prwb.png", dpi=75)
plt.close()

# === Print PRWB ===
print(f"Extracted PRWB (normalized slope): {slope:.3f} 1/V")


