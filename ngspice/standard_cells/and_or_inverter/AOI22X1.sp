* AOI22X1 gate with BSIM4 nmos and pmos

.include '../bsim4/bsim4_nmos.model'
.include '../bsim4/bsim4_pmos.model'

VDD VDD 0 1.0
VSS VSS 0 0

VA A 0 PULSE(0 1 0n 100p 100p 500n 1000n)
VB B 0 PULSE(0 1 0n 100p 100p 500n 1000n)
VC C 0 PULSE(0 1 0n 100p 100p 1u 2u)
VD D 0 PULSE(0 1 1u 100p 100p 1u 2u)

* Y_AND1 = A & B
M1 Y_NAND1 A VDD VDD pmos_devsim W=90n L=45n
M2 Y_NAND1 B VDD VDD pmos_devsim W=90n L=45n
M3 Y_NAND1 A n1 VSS nmos_devsim W=90n L=45n
M4 n1 B VSS VSS nmos_devsim W=90n L=45n

M5 Y_AND1 Y_NAND1 VSS VSS nmos_devsim W=90n L=45n
M6 Y_AND1 Y_NAND1 VDD VDD pmos_devsim W=90n L=45n

* Y_AND2 = C & D
M7 Y_NAND2 C VDD VDD pmos_devsim W=90n L=45n
M8 Y_NAND2 D VDD VDD pmos_devsim W=90n L=45n
M9 Y_NAND2 C n2 VSS nmos_devsim W=90n L=45n
M10 n2 D VSS VSS nmos_devsim W=90n L=45n

M11 Y_AND2 Y_NAND2 VSS VSS nmos_devsim W=90n L=45n
M12 Y_AND2 Y_NAND2 VDD VDD pmos_devsim W=90n L=45n

* Y = Y_AND1 NOR Y_AND2
M13 n3 Y_AND1 VDD VDD pmos_devsim W=90n L=45n
M14 Y Y_AND2 n3 VDD pmos_devsim W=90n L=45n
M15 Y Y_AND1 VSS VSS nmos_devsim W=90n L=45n
M16 Y Y_AND2 VSS VSS nmos_devsim W=90n L=45n

* Y_OR = INV Y_NOR
*M17 Y_OR Y_NOR VDD VDD pmos_devsim W=1u L=0.5u
*M18 Y_OR Y_NOR VSS VSS nmos_devsim W=1u L=0.5u

* Y = INV Y_OR
*M19 Y Y_OR VDD VDD pmos_devsim W=1u L=0.5u
*M20 Y Y_OR VSS VSS nmos_devsim W=1u L=0.5u

* Load
Cload Y 0 0.5f

.control

set wr_singlescale
set wr_vecnames

tran 5p 5u

wrdata results/AOI22X1_transient.dat v(A) v(B) v(C) v(D) v(Y)

*plot v(A) v(B) v(C) v(D) v(Y)
plot v(A)
plot v(B)
plot v(C)
plot v(D)
plot v(Y)
.endc

