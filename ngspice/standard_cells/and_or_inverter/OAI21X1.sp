* OAI21X1 gate with BSIM4 nmos and pmos

.include '../bsim4/bsim4_nmos.model'
.include '../bsim4/bsim4_pmos.model'

VDD VDD 0 1.0
VSS VSS 0 0

VA A 0 PULSE(0 1 0n 100p 100p 500n 1000n)
VB B 0 PULSE(0 1 0n 100p 100p 500n 1000n)
VC C 0 PULSE(0 1 0n 100p 100p 1u 2u)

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

* Load
Cload Y 0 0.5f

.control

set wr_singlescale
set wr_vecnames

tran 5p 5u

wrdata results/OAI21X1_transient.dat v(A) v(B) v(C) v(Y)

*plot v(A) v(B) v(C) v(Y)
plot v(A)
plot v(B)
plot v(C)
plot v(Y)
.endc


