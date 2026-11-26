* XNOR2X1 gate with BSIM4 nmoa and pmos

.include '../bsim4/bsim4_nmos.model'
.include '../bsim4/bsim4_pmos.model'

VDD VDD 0 1.0
VSS VSS 0 0

VA A 0 PULSE(0 1 0n 100p 100p 500n 1000n)
VB B 0 PULSE(0 1 0n 100p 100p 250n 500n)

* XOR using transmission gates
* Inverter for A
MNinvA invA A VSS VSS nmos_devsim W=90n L=45n
MPinvA invA A VDD VDD pmos_devsim W=90n L=45n

* Inverter for B
MNinvB invB B VSS VSS nmos_devsim W=90n L=45n
MPinvB invB B VDD VDD pmos_devsim W=90n L=45n

* Transmission gate for A and ~B
MNtg1 Y_XOR A invB VSS nmos_devsim W=90n L=45n
MPtg1 Y_XOR A B VDD pmos_devsim W=90n L=45n

* Transmission gate for ~A and B
MNtg2 Y_XOR invA B VSS nmos_devsim W=90n L=45n
MPtg2 Y_XOR invA invB VDD pmos_devsim W=90n L=45n

*Inverter part
M1 Y Y_XOR 0 0 nmos_devsim W=90n L=45n
M2 Y Y_XOR VDD VDD pmos_devsim W=90n L=45n


* Load
Cload Y 0 0.5f

.control
tran 5p 5u

wrdata results/XNOR2X1_transient.dat v(A) v(B) v(Y)

*plot v(A) v(B) v(Y)
plot v(A)
plot v(B)
plot v(Y)
.endc

