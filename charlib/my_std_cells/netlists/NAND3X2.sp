* NAND3X1 gate with BSIM4 nmoa and pmos

.subckt NAND3X2 A B C Y VDD VSS

* Three parallel PMOS transistors
M1 Y A VDD VDD pmos_devsim W=180n L=45n
M2 Y B VDD VDD pmos_devsim W=180n L=45n
M3 Y C VDD VDD pmos_devsim W=180n L=45n

* Three series NMOS transistors
M4 Y A n1 VSS nmos_devsim W=180n L=45n
M5 n1 B n2 VSS nmos_devsim W=180n L=45n
M6 n2 C VSS VSS nmos_devsim W=180n L=45n
*
.ends NAND3X2

