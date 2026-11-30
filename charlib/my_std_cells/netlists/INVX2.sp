* Inverter using your NMOS and PMOS models

.subckt INVX2 A Y VDD VSS

M1 Y A 0 0 nmos_devsim W=180n L=45n
M2 Y A VDD VDD pmos_devsim W=180n L=45n

.ends INVX2


