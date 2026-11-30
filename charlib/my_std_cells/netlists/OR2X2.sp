* OR gate using BSIM4 nmos and pmos

.subckt OR2X2 A B Y VDD VSS

* NOR part
* PMOS pull-up (series)
MP1 Y_NOR A N1 VDD pmos_devsim W=180n L=45n
MP2 N1 B VDD VDD pmos_devsim W=180n L=45n 

* NMOS pull-down (parallel)
MN1 Y_NOR A VSS VSS nmos_devsim W=180n L=45n
MN2 Y_NOR B VSS VSS nmos_devsim W=180n L=45n

* Inverter part
MN3 Y Y_NOR 0 0 nmos_devsim W=180n L=45n
MP3 Y Y_NOR VDD VDD pmos_devsim W=180n L=45n 

.ends OR2X2

