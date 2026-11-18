import numpy as np
import pandas as pd
from scipy.stats import linregress

# Constants
Leff = 3.9e-6  #  change as per your device

# Load your Id-Vds data
data = pd.read_csv("vd_id_data_pclm.csv")  # assumes Vds and Id columns
Vds = data['Vd'].values
Id = data['Id'].values

# Fit only the saturation region (e.g., Vds > 0.5V)
mask = Vds > 0.5
Vds_sat = Vds[mask]
Id_sat = Id[mask]

# Linear regression: Id = m * Vds + c
slope, intercept, r_value, p_value, std_err = linregress(Vds_sat, Id_sat)

# Get Id at beginning of saturation
Id_sat_ref = Id_sat[0]  # or use average

# Compute lambda
lambda_val = slope / Id_sat_ref

# Compute PCLM
pclm = lambda_val * Leff

print(f"Extracted lambda(pclm) = {lambda_val:.4e} 1/V")
#print(f"Extracted PCLM = {pclm:.4e}")

