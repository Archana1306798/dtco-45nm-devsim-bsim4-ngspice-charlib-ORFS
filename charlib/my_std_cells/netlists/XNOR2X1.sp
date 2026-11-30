* XNOR2X1 gate with BSIM4 nmoa and pmos

.subckt XNOR2X1 A B Y VDD VSS

* XOR using transmission gates
* Inverter for A
MNinvA invA A VSS VSS nmos_devsim W=90n L=45n
MPinvA invA A VDD VDD pmos_devsim W=90n L=45n

* Inverter for B
MNinvB invB B VSS VSS nmos_devsim W=90n L=45n
MPinvB invB B VDD VDD pmos_devsim W=90n L=45n

* Transmission gate for A and ~B
MNtg1 Y_XOR A invB VSS nmos_devsim W=90n L=45n
MPtg1 Y_XOR A B VDD pmos_devsim W=90n L=45n

* Transmission gate for ~A and B
MNtg2 Y_XOR invA B VSS nmos_devsim W=90n L=45n
MPtg2 Y_XOR invA invB VDD pmos_devsim W=90n L=45n

*Inverter part
M1 Y Y_XOR 0 0 nmos_devsim W=90n L=45n
M2 Y Y_XOR VDD VDD pmos_devsim W=90n L=45n

.ends XNOR2X1

