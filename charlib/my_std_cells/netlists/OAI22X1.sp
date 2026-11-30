* OAI22X1 gate with BSIM4 nmoa and pmos

.subckt OAI22X1 A B C D Y VDD VSS

* OR1 = A | B
M1 Y_NOR1 A n1 VDD pmos_devsim W=90n L=45n
M2 n1 B VDD VDD pmos_devsim W=90n L=45n
M3 Y_NOR1 A VSS VSS nmos_devsim W=90n L=45n
M4 Y_NOR1 B VSS VSS nmos_devsim W=90n L=45n

M5 Y_OR1 Y_NOR1 VSS VSS nmos_devsim W=90n L=45n
M6 Y_OR1 Y_NOR1 VDD VDD pmos_devsim W=90n L=45n

* OR2 = C | D
M7 Y_NOR2 C n2 VDD pmos_devsim W=90n L=45n
M8 n2 D VDD VDD pmos_devsim W=90n L=45n
M9 Y_NOR2 C VSS VSS nmos_devsim W=90n L=45n
M10 Y_NOR2 D VSS VSS nmos_devsim W=90n L=45n

M11 Y_OR2 Y_NOR2 VSS VSS nmos_devsim W=90n L=45n
M12 Y_OR2 Y_NOR2 VDD VDD pmos_devsim W=90n L=45n

* Y = OR1 NAND OR2
M13 Y Y_OR1 VDD VDD pmos_devsim W=90n L=45n
M14 Y Y_OR2 VDD VDD pmos_devsim W=90n L=45n
M15 Y Y_OR1 n3 VSS nmos_devsim W=90n L=45n
M16 n3 Y_OR2 VSS VSS nmos_devsim W=90n L=45n

.ends OAI22X1


