* AOI21X1 gate with BSIM4 nmos and pmos

.include '../bsim4/bsim4_nmos.model'
.include '../bsim4/bsim4_pmos.model'

VDD VDD 0 1.0
VSS VSS 0 0

VA A 0 PULSE(0 1 0n 100p 100p 200n 1000n)
VB B 0 PULSE(0 1 1n 100p 100p 300n 1000n)
VC C 0 PULSE(0 1 0n 100p 100p 500n 1000n)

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

* Load
Cload Y 0 0.5f

.control

set wr_singlescale
set wr_vecnames

tran 5p 2u

wrdata results/AOI21X1_transient.dat v(A) v(B) v(C) v(Y)

*plot v(A) v(B) v(C) v(Y)
plot v(A)
plot v(B)
plot v(C)
plot v(Y)
.endc


