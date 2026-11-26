* NAND gate using BSIM4 NMOS and PMOS

.include '../bsim4/bsim4_nmos.model'
.include '../bsim4/bsim4_pmos.model'

VDD VDD 0 1.0
VSS VSS 0 0
VA A 0 PULSE(0 1 0n 100p 100p 500n 1000n)
VB B 0 PULSE(0 1 0n 100p 100p 250n 500n)  

* PMOS pull-up network
MP1 Y A VDD VDD pmos_devsim W=270n L=45n 
MP2 Y B VDD VDD pmos_devsim W=270n L=45n

* NMOS pull-down network
MN1 Y A N1 VSS nmos_devsim W=270n L=45n
MN2 N1 B VSS VSS nmos_devsim W=270n L=45n 

* Load
Cload Y 0 0.5f

.control

set wr_singlescale
set wr_vecnames

tran 5p 5u

wrdata results/NAND2X3_transient.dat v(A) v(B) v(Y)

*plot v(A) v(B) v(Y)
plot v(A)
plot v(B)
plot v(Y)
*gnuplot nandplot v(a) v(b) v(y)
.endc



