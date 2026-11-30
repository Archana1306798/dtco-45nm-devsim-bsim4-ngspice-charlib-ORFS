* NOR gate using BSIM4 NMOS and PMOS

.subckt NOR2X3 A B Y VDD VSS
* PMOS pull-up (series)
MP1 Y A N1 VDD pmos_devsim W=270n L=45n 
MP2 N1 B VDD VDD pmos_devsim W=270n L=45n 

* NMOS pull-down (parallel)
MN1 Y A VSS VSS nmos_devsim W=270n L=45n 
MN2 Y B VSS VSS nmos_devsim W=270n L=45n

.ends NOR2X3

