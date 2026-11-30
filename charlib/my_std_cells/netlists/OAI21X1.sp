* OAI21X1 gate with BSIM4 nmos and pmos

.subckt OAI21X1 A B C Y VDD VSS

* Y_OR = A AND B
M1 Y_NOR A n1 VDD pmos_devsim W=90n L=45n
M2 n1 B VDD VDD pmos_devsim W=90n L=45n
M3 Y_NOR A VSS VSS nmos_devsim W=90n L=45n
M4 Y_NOR B VSS VSS nmos_devsim W=90n L=45n

M5 Y_OR Y_NOR VDD VDD pmos_devsim W=90n L=45n
M6 Y_OR Y_NOR VSS VSS nmos_devsim W=90n L=45n

* Y = Y_OR NAND C
M7 Y Y_OR VDD VDD pmos_devsim W=90n L=45n
M8 Y C VDD VDD pmos_devsim W=90n L=45n
M9 Y Y_OR n2 VSS nmos_devsim W=90n L=45n
M10 n2 C VSS VSS nmos_devsim W=90n L=45n

.ends OAI21X1

