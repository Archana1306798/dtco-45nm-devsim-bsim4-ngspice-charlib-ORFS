* OR gate using BSIM4 nmos and pmos

.include '../bsim4/bsim4_nmos.model'
.include '../bsim4/bsim4_pmos.model'
*.include 'INVX1.sp'

VDD VDD 0 1.0
VSS VSS 0 0

VA A 0 PULSE(0 1 0n 100p 100p 400n 800n)
VB B 0 PULSE(0 1 0n 100p 100p 200n 400n)

* NOR part
* PMOS pull-up (series)
MP1 Y_NOR A N1 VDD pmos_devsim W=90n L=45n  
MP2 N1 B VDD VDD pmos_devsim W=90n L=45n 

* NMOS pull-down (parallel)
MN1 Y_NOR A VSS VSS nmos_devsim W=90n L=45n
MN2 Y_NOR B VSS VSS nmos_devsim W=90n L=45n

* Inverter part
MN3 Y Y_NOR 0 0 nmos_devsim W=90n L=45n 
MP3 Y Y_NOR VDD VDD pmos_devsim W=90n L=45n 


* Load
Cload Y 0 0.5f

.control

set wr_singlescale
set wr_vecnames

tran 5p 5u

wrdata results/OR2X1_transient.dat v(A) v(B) v(Y)

*plot v(A) v(B) v(Y)
plot v(A)
plot v(B)
plot v(Y)
.endc

