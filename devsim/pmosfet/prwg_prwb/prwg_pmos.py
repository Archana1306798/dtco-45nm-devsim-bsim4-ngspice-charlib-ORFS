import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Load Id vs Vgs data at fixed Vds = -0.05 V
data = pd.read_csv("vg_id_data_prwg.csv")  # Vgs, Id
Vgs = data['Vg']
Id = data['Id']

# Your parameters
Vds = -0.05       # V
Vth = -0.2      # Use your extracted value

# Filter: only include points where (Vgs - Vth) > 0.05 V to avoid noise
valid = (Vgs - Vth) < -0.05
Vgs_valid = Vgs[valid]
Id_valid = np.abs(Id[valid])
deltaV = np.abs(Vgs_valid - Vth)

mu_eff = Id_valid / (deltaV * np.abs(Vds))

#gm = np.gradient(Id_valid, Vgs_valid)
#mu_eff = gm/Vds

# Normalize mu_eff to remove unit scaling (optional, but improves slope quality)
mu_eff_norm = mu_eff / np.max(mu_eff)
inv_mu = 1 / mu_eff_norm

# Fit line to inverse mobility vs Vgs
fit = np.polyfit(Vgs_valid, inv_mu, 1)
slope = fit[0]   # This is PRWG (proportional)
intercept = fit[1]

#plot
plt.plot(Vgs_valid, inv_mu, 'o')
plt.plot(Vgs_valid, np.polyval(fit, Vgs_valid), '--', label=f"Slope = {slope:.3f} (a.u.)")
plt.xlabel("Vgs (V)")
plt.ylabel("1 / mu_eff (normalized)")
plt.title("Extract PRWG from linear region")
plt.legend()
plt.grid()
plt.savefig("pmos_prwg.png", dpi=75)
plt.close()

print(f"PRWG (slope) = {fit[0]:.3e} 1/V")

