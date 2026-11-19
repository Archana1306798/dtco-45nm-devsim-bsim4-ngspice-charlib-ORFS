import numpy as np
import pandas as pd
from scipy.stats import linregress

# Effective channel length (cm)
Leff = 3.9e-6      # Change if required

# Load Id-Vd data
data = pd.read_csv("vd_id_data_pclm.csv")

Vds = data["Vd"].values
Id = np.abs(data["Id"].values)   # PMOS: use magnitude of current

# --------------------------------------------------------
# Select saturation region
# Adjust this according to your Vd sweep
# Example: Vd = 0, -0.1, -0.2 ... -1.2 V
# --------------------------------------------------------
mask = Vds < -0.5

Vds_sat = Vds[mask]
Id_sat = Id[mask]

if len(Vds_sat) < 2:
    raise ValueError("Not enough points in saturation region.")

# Linear fit
slope, intercept, r_value, p_value, std_err = linregress(Vds_sat, Id_sat)

# Since Vds is negative, slope is usually negative.
# Use its magnitude for lambda.
Id_sat_ref = Id_sat[0]

lambda_val = abs(slope) / Id_sat_ref

# PCLM
pclm = lambda_val * Leff
#pclm(lambda_val) == 1 / lambda_val

print("========== Results ==========")
print(f"Slope      = {slope:.6e} A/V")
print(f"Lambda     = {lambda_val:.6e} 1/V")
print(f"PCLM       = {pclm:.6e}")
#print(f"PCLM(lambda)= {pclm(lambd_aval):.6f}")
print(f"R^2         = {r_value**2:.6f}") #  Here I took pclm = 1/lambda_val 
