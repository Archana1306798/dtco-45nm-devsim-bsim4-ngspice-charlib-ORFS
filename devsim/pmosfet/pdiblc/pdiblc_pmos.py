import pandas as pd
import numpy as np
from scipy.optimize import curve_fit
import matplotlib.pyplot as plt

##############################################################################
# User settings
##############################################################################

CSV_FILE = "vd_id_vg_pdiblc.csv"

# Threshold current density criterion (A/cm)
Ith = 1.0

# Effective channel length (45 nm)
Leff = 4.5e-6   # cm

##############################################################################
# Load data
##############################################################################

df = pd.read_csv(CSV_FILE)

required_columns = ["Vd", "Vg", "Id"]

for col in required_columns:
    if col not in df.columns:
        raise RuntimeError(f"Missing column: {col}")

##############################################################################
# Extract Vth using constant-current method
##############################################################################

vth_data = []

for vd, group in df.groupby("Vd"):

    vg = group["Vg"].to_numpy()
    ids = np.abs(group["Id"].to_numpy())

    # Sort by current for interpolation
    order = np.argsort(ids)

    ids = ids[order]
    vg = vg[order]

    # Verify threshold lies inside range
    if Ith < ids.min() or Ith > ids.max():

        print(
            f"Skipping Vd={vd:.3f} V "
            f"(Ith={Ith} outside [{ids.min():.3e}, {ids.max():.3e}])"
        )
        continue

    Vth = np.interp(Ith, ids, vg)

    vth_data.append([vd, Vth])

    print(
        f"Vd = {vd: .3f} V, "
        f"Vth = {Vth: .6f} V"
    )

##############################################################################
# Check extraction
##############################################################################

if len(vth_data) < 2:
    raise RuntimeError(
        "Not enough Vth points extracted. "
        "Change Ith or check Id units."
    )

vth_data = np.array(vth_data)

Vds = vth_data[:, 0]
Vths = vth_data[:, 1]

##############################################################################
# Linear DIBL calculation
##############################################################################

coeffs = np.polyfit(Vds, Vths, 1)

slope = coeffs[0]
Vth0_linear = coeffs[1]

print("\n==============================")
print("Linear DIBL Extraction")
print("==============================")

print(f"DIBL slope = {slope:.6f} V/V")
print(f"Intercept Vth0 = {Vth0_linear:.6f} V")

##############################################################################
# BSIM-style PDIBLC fit
##############################################################################

def vth_model(Vds, pdiblc1, pdiblc2, Vth0):
    return Vth0 - pdiblc1 * (
        Vds / (1.0 + pdiblc2 * Leff)
    )

guess = [
    abs(slope),
    1.0e4,
    Vth0_linear
]

try:

    params, _ = curve_fit(
        vth_model,
        Vds,
        Vths,
        p0=guess,
        bounds=(
            [0.0, 0.0, -2.0],
            [10.0, 1.0e8, 2.0]
        )
    )

    pdiblc1, pdiblc2, Vth0_fit = params

    print("\n==============================")
    print("BSIM DIBL Parameters")
    print("==============================")

    print(f"PDIBLC1 = {pdiblc1:.6f}")
    print(f"PDIBLC2 = {pdiblc2:.6e}")
    print(f"VTH0    = {Vth0_fit:.6f} V")

except Exception as e:

    print("\nCurve fit failed.")
    print(e)

    pdiblc1 = np.nan
    pdiblc2 = np.nan
    Vth0_fit = np.nan

##############################################################################
# Plot
##############################################################################

plt.figure(figsize=(6,4))

plt.plot(
    Vds,
    Vths,
    'o',
    markersize=7,
    label="Extracted Vth"
)

if not np.isnan(pdiblc1):

    vd_fit = np.linspace(
        Vds.min(),
        Vds.max(),
        200
    )

    plt.plot(
        vd_fit,
        vth_model(
            vd_fit,
            pdiblc1,
            pdiblc2,
            Vth0_fit
        ),
        '-',
        label="BSIM Fit"
    )

plt.xlabel("Drain Voltage Vd (V)")
plt.ylabel("Threshold Voltage Vth (V)")
plt.title("PMOS DIBL / PDIBLC Extraction")

plt.grid(True)
plt.legend()

plt.tight_layout()
plt.savefig("pmos_pdiblc_fit.png", dpi=300)

print("\nPlot saved as:")
print("pmos_pdiblc_fit.png")
