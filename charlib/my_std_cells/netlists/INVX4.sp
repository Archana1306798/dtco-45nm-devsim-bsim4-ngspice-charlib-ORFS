* Inverter using your NMOS and PMOS models

.subckt INVX4 A Y VDD VSS

M1 Y A 0 0 nmos_devsim W=360n L=45n
M2 Y A VDD VDD pmos_devsim W=360n L=45n

.ends INVX4

