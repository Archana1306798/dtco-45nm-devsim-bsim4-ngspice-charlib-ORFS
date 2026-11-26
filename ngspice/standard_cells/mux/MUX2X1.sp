* MUX with BSIM4 nmos and pmos

.include '../bsim4/bsim4_nmos.model'
.include '../bsim4/bsim4_pmos.model'

VDD VDD 0 1.0
VSS VSS 0 0

VA A 0 PULSE(0 1 0n 100p 100p 500n 1000n)
VB B 0 PULSE(0 1 500n 100p 100p 500n 1000n)  
VS S 0 PULSE(0 1 500n 100p 100p 1u 2u)

* 2:1 MUX using transmission gates
* Inputs: A, B, S
* Output: Y
* VDD and VSS are power rails


* Inverted select
M1 nS S VDD VDD pmos_devsim W=90n L=45n
M2 nS S VSS VSS nmos_devsim W=90n L=45n

* Transmission gate for A path (when S = 0)
M3 Y_MUX A nS VDD pmos_devsim W=90n L=45n
M4 Y_MUX A S  VSS nmos_devsim W=90n L=45n

* Transmission gate for B path (when S = 1)
M5 Y_MUX B S  VDD pmos_devsim W=90n L=45n
M6 Y_MUX B nS VSS nmos_devsim W=90n L=45n

* Buffer after mux output
M7 Y_INV Y_MUX VDD VDD pmos_devsim W=90n L=45n
M8 Y_INV Y_MUX VSS VSS nmos_devsim W=90n L=45n

M9 Y Y_INV VDD VDD pmos_devsim W=90n L=45n
M10 Y Y_INV VSS VSS nmos_devsim W=90n L=45n

* Load
Cload Y 0 0.5f

.control

set wr_singlescale
set wr_vecnames

tran 5p 5u

wrdata results/MUX2X1_transient.dat v(A) v(B) v(S) v(Y)

*plot v(A) v(B) v(S) v(Y)
plot v(A)
plot v(B)
plot v(S)
plot v(Y)
*gnuplot nandplot v(a) v(b) v(s) v(y)
.endc

