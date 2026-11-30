* Inverter using your NMOS and PMOS models

.subckt INVX1 A Y VDD VSS

M1 Y A VSS VSS nmos_devsim W=90n L=45n
M2 Y A VDD VDD pmos_devsim W=90n L=45n

.ends INVX1

