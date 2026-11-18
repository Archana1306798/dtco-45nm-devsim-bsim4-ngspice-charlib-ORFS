import numpy as np
from scipy.special import erfc

# Constants
q = 1.602e-19
mu = 400.0               # cm^2/Vs

# Geometry
t = 0.9e-6               # diffusion thickness (cm)
y_diff = 0.9e-6
y_decay = 1e-10

Nd_peak = 5e19

# Sample through depth
y = np.linspace(0, t, 2000)

# Vertical profile
Nd = 0.5 * Nd_peak * erfc((y-y_diff)/y_decay)

# Conductivity
sigma = q * mu * Nd

# Sheet conductance
Gsheet = np.trapz(sigma, y)

RSH = 1/Gsheet

print("RSH = ", RSH)

W_um = 0.09
Ldiff_um = 0.036

RDSW = RSH * W_um

RSD = RSH * Ldiff_um / W_um

print("RDSW = ", RDSW)
print("RSD = ", RSD)
