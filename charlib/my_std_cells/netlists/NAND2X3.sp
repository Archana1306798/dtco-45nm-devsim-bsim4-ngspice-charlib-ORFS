* NAND gate using BSIM4 NMOS and PMOS
 
.subckt NAND2X3 A B Y VDD VSS

* PMOS pull-up network
MP1 Y A VDD VDD pmos_devsim W=270n L=45n 
MP2 Y B VDD VDD pmos_devsim W=270n L=45n

* NMOS pull-down network
MN1 Y A N1 VSS nmos_devsim W=270n L=45n
MN2 N1 B VSS VSS nmos_devsim W=270n L=45n 

.ends NAND2X3


