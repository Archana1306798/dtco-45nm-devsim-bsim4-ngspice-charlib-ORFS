.subckt AND2X1 A B Y VDD VSS

* NAND part
* PMOS pull-up network
MP1 Y_NAND A VDD VDD pmos_devsim W=90n L=45n 
MP2 Y_NAND B VDD VDD pmos_devsim W=90n L=45n 

* NMOS pull-down network
MN1 Y_NAND A N1 VSS nmos_devsim W=90n L=45n 
MN2 N1 B VSS VSS nmos_devsim W=90n L=45n 

* Inverter part
MN3 Y Y_NAND VSS VSS nmos_devsim W=90n L=45n
MP3 Y Y_NAND VDD VDD pmos_devsim W=90n L=45n 

.ends AND2X1




