* Buffer using your NMOS and PMOS models

.subckt BUFX2 A Y VDD VSS

* First inverter part
M1 Y_1 A 0 0 nmos_devsim W=180n L=45n
M2 Y_1 A VDD VDD pmos_devsim W=180n L=45n 

* Second inverter part
M3 Y Y_1 0 0 nmos_devsim W=180n L=45n
M4 Y Y_1 VDD VDD pmos_devsim W=180n L=45n

.ends BUFX2

