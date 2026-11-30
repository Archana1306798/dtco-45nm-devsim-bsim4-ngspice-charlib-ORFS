* XOR2X1 gate with BSIM4 nmoa and pmos

.subckt XOR2X1 A B Y VDD VSS

* XOR using transmission gates
* Inverter for A
MNinvA invA A VSS VSS nmos_devsim W=90n L=45n
MPinvA invA A VDD VDD pmos_devsim W=90n L=45n

* Inverter for B
MNinvB invB B VSS VSS nmos_devsim W=90n L=45n
MPinvB invB B VDD VDD pmos_devsim W=90n L=45n

* Transmission gate for A and ~B
MNtg1 Y A invB VSS nmos_devsim W=90n L=45n
MPtg1 Y A B VDD pmos_devsim W=90n L=45n

* Transmission gate for ~A and B
MNtg2 Y invA B VSS nmos_devsim W=90n L=45n
MPtg2 Y invA invB VDD pmos_devsim W=90n L=45n

.ends XOR2X1

