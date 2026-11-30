* CLKBUF3 with BSIM4 nmos and pmos

.subckt CLKBUF3 A Y VDD VSS

* First inverter
MP1 n1 A VDD VDD pmos_devsim W=270n L=45n
MN1 n1 A VSS VSS nmos_devsim W=270n L=45n

* Second inverter
MP2 Y n1 VDD VDD pmos_devsim W=270n L=45n
MN2 Y n1 VSS VSS nmos_devsim W=270n L=45n

.ends CLKBUF3

