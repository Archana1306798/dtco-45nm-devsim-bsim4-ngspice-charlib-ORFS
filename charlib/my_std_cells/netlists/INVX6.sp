* Inverter using your NMOS and PMOS models

.subckt INVX6 A Y VDD VSS

M1 Y A 0 0 nmos_devsim W=540n L=45n
M2 Y A VDD VDD pmos_devsim W=540n L=45n

.ends INVX6


