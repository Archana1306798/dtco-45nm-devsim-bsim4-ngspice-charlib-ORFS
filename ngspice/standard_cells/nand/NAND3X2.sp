* NAND3X1 gate with BSIM4 nmoa and pmos

.include '../bsim4/bsim4_nmos.model'
.include '../bsim4/bsim4_pmos.model'

VDD VDD 0 1.0
VSS VSS 0 0

VA A 0 PULSE(0 1 0n 100p 100p 500n 1000n)
VB B 0 PULSE(0 1 0n 100p 100p 2u 3u)
VC C 0 PULSE(0 1 0n 100p 100p 3u 5u)

* Y_NAND = A NAND B
M1 Y_NAND A VDD VDD pmos_devsim W=180n L=45n
M2 Y_NAND B VDD VDD pmos_devsim W=180n L=45n
M3 Y_NAND A n1 VSS nmos_devsim W=180n L=45n
M4 n1 B VSS VSS nmos_devsim W=180n L=45n

* Y = Y_NAND NAND C
M5 Y Y_NAND VDD VDD pmos_devsim W=180n L=45n
M6 Y C VDD VDD pmos_devsim W=180n L=45n
M7 Y Y_NAND n2 VSS nmos_devsim W=180n L=45n
M8 n2 C VSS VSS nmos_devsim W=180n L=45n

* Load
Cload Y 0 0.5f

.control

set wr_singlescale
set wr_vecnames

tran 5p 5u

wrdata results/NAND3X2_transient.dat v(A) v(B) v(C) v(Y)

*plot v(A) v(B) v(C) v(Y)
plot v(A)
plot v(B)
plot v(C)
plot v(Y)
.endc



