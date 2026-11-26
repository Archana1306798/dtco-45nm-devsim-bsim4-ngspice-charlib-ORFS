* OAI22X1 gate with BSIM4 nmoa and pmos

.include '../bsim4/bsim4_nmos.model'
.include '../bsim4/bsim4_pmos.model'

VDD VDD 0 1.0
VSS VSS 0 0

VA A 0 PULSE(0 1 0n 100p 100p 500n 1000n)
VB B 0 PULSE(0 1 0n 100p 100p 500n 1000n)
VC C 0 PULSE(0 1 0n 100p 100p 1u 2u)
VD D 0 PULSE(0 1 0n 100p 100p 1u 2u)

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

* Load
Cload Y 0 0.5f

.control

set wr_singlescale
set wr_vecnames

tran 5p 5u

wrdata results/OAI22X1_transient.dat v(A) v(B) v(C) v(D) v(Y)

*plot v(A) v(B) v(C) v(D) v(Y)
plot v(A)
plot v(B)
plot v(C)
plot v(D)
plot v(Y)
.endc

