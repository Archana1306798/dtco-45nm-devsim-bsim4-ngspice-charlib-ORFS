Rsd = 100.0        # Ohms (from simulation)
W_um = 0.9e-6          # Width in um (9.0e-7 cm = 0.009 um)
Rdsw = Rsd * W_um   # in Ohm.um

print(f"RDSW = {Rdsw:.2e} um")

