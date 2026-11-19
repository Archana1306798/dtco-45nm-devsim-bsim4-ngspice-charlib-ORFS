# -*- coding: utf-8 -*-

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import linregress

##############################################################################
# USER SETTINGS
##############################################################################

CSV_FILE = "vg_id_nfactor.csv"

TEMP = 300.0

# Choose subthreshold current window (A/cm)
ID_MIN = 1e-10
ID_MAX = 1e-6

##############################################################################
# LOAD DATA
##############################################################################

df = pd.read_csv(CSV_FILE)

if "Vg" not in df.columns:
    raise RuntimeError("Column Vg not found")

if "Id" not in df.columns:
    raise RuntimeError("Column Id not found")

##############################################################################
# CLEAN DATA
##############################################################################

# PMOS current magnitude
df["Id"] = np.abs(df["Id"])

# Remove zero or negative currents
df = df[df["Id"] > 0]

# Remove duplicate Vg values
df = df.groupby("Vg", as_index=False)["Id"].mean()

# Sort by Vg
df = df.sort_values("Vg")

Vg = df["Vg"].to_numpy()
Id = df["Id"].to_numpy()

##############################################################################
# BASIC CHECKS
##############################################################################

print("\nData Summary")
print("------------")
print(f"Min Id = {Id.min():.3e}")
print(f"Max Id = {Id.max():.3e}")
print(f"Number of points = {len(Id)}")

##############################################################################
# SELECT SUBTHRESHOLD REGION
##############################################################################

mask = (Id >= ID_MIN) & (Id <= ID_MAX)

Vg_sub = Vg[mask]
Id_sub = Id[mask]

if len(Vg_sub) < 5:
    raise RuntimeError(
        "\nNot enough points in subthreshold region.\n"
        "Adjust ID_MIN and ID_MAX or generate a wider Vg sweep."
    )

##############################################################################
# FIT log10(Id) vs Vg
##############################################################################

logId = np.log10(Id_sub)

slope, intercept, rvalue, pvalue, stderr = linregress(
    Vg_sub,
    logId
)

##############################################################################
# SUBTHRESHOLD SWING
##############################################################################

SS = abs(1000.0 / slope)

##############################################################################
# NFACTOR
##############################################################################

k = 1.380649e-23
q = 1.602176634e-19

Vt = k * TEMP / q

NFACTOR = SS / (2.303 * Vt * 1000)

##############################################################################
# RESULTS
##############################################################################

print("\n=========================")
print(" PMOS NFACTOR Extraction ")
print("=========================")

print(f"Slope      = {slope:.4f} dec/V")
print(f"SS         = {SS:.2f} mV/dec")
print(f"NFACTOR    = {NFACTOR:.3f}")
print(f"R-squared  = {rvalue**2:.5f}")

##############################################################################
# PLOTS
##############################################################################

plt.figure(figsize=(6,4))

plt.semilogy(Vg, Id, 'o', label="Simulation")

plt.semilogy(
    Vg_sub,
    10**(slope*Vg_sub + intercept),
    '-',
    linewidth=2,
    label="Subthreshold Fit"
)

plt.xlabel("Gate Voltage Vg (V)")
plt.ylabel("|Id| (A/cm)")

plt.title(
    f"PMOS NFACTOR\n"
    f"SS = {SS:.2f} mV/dec, "
    f"N = {NFACTOR:.2f}"
)

plt.grid(True, which='both')
plt.legend()

plt.tight_layout()

plt.savefig("pmos_nfactor.png", dpi=75)

print("\nSaved:")
print("pmos_nfactor.png")
