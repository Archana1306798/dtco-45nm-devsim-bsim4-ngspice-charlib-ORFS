* CLKBUF2 with BSIM4 nmos and pmos

.include '../bsim4/bsim4_nmos.model'
.include '../bsim4/bsim4_pmos.model'

VDD VDD 0 1.0
VSS VSS 0 0

VA A 0 PULSE(0 1 0n 100p 100p 500n 1000n)

* First inverter
MP1 n1 A VDD VDD pmos_devsim W=180n L=45n
MN1 n1 A VSS VSS nmos_devsim W=180n L=45n

* Second inverter
MP2 Y n1 VDD VDD pmos_devsim W=180n L=45n
MN2 Y n1 VSS VSS nmos_devsim W=180n L=45n

* Load
Cload Y 0 0.5f

.control

set wr_singlescale
set wr_vecnames

tran 5p 5u

wrdata results/CLKBUF2_transient.dat v(A) v(Y)

*plot v(A) v(Y)
plot v(A)
plot v(Y)
.endc


