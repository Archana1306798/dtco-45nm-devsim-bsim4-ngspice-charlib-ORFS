.subckt AOI21X1 A B C Y VDD vSS
* Y_AND = A & B
M1 Y_NAND A VDD VDD pmos_devsim W=90n L=45n
M2 Y_NAND B VDD VDD pmos_devsim W=90n L=45n
M3 Y_NAND A n1 VSS nmos_devsim W=90n L=45n
M4 n1 B VSS VSS nmos_devsim W=90n L=45n

M5 Y_AND Y_NAND VDD VDD pmos_devsim W=90n L=45n
M6 Y_AND Y_NAND VSS VSS nmos_devsim W=90n L=45n

* Y = Y_AND NOR C
M7 n2 Y_AND VDD VDD pmos_devsim W=90n L=45n
M8 Y C n2 VDD pmos_devsim W=90n L=45n
M9 Y Y_AND VSS VSS nmos_devsim w=90n L=45n
M10 Y C VSS VSS nmos_devsim W=90n L=45n 

.ends AOI21X1
