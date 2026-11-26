.include '../bsim4/bsim4_nmos.model'
.include '../bsim4/bsim4_pmos.model'

* Top-level simulation
VDD VDD 0 1.0
VSS VSS 0 0

* Inputs
VA A 0 PULSE(0 1 0n 100p 100p 200n 800n)
VB B 0 PULSE(0 1 0n 100p 100p 400n 800n)

* NAND part
* PMOS pull-up network
MP1 Y_NAND A VDD VDD pmos_devsim W=90n L=45n 
MP2 Y_NAND B VDD VDD pmos_devsim W=90n L=45n 

* NMOS pull-down network
MN1 Y_NAND A N1 VSS nmos_devsim W=90n L=45n 
MN2 N1 B VSS VSS nmos_devsim W=90n L=45n 

* Inverter part
MN3 Y Y_NAND VSS VSS nmos_devsim W=90n L=45n
MP3 Y Y_NAND VDD VDD pmos_devsim W=90n L=45n 

* Load
Cload Y 0 0.5f

.control

set wr_singlescale
set wr_vecnames

tran 5p 2u

wrdata results/AND2X1_transient.dat v(A) v(B) v(Y)

*plot v(A) v(B) v(Y)
plot v(A)
plot v(B)
plot v(Y)
.endc



