* NOR3X2 gate with BSIM4 nmoa and pmos

.include '../bsim4/bsim4_nmos.model'
.include '../bsim4/bsim4_pmos.model'

VDD VDD 0 1.0
VSS VSS 0 0

VA A 0 PULSE(0 1 0n 100p 100p 500n 1000n)
VB B 0 PULSE(0 1 0n 100p 100p 250n 500n)
VC C 0 PULSE(0 1 0n 100p 100p 3u 5u)

* Pull-up network (PMOS) - in series
MP1 Y A n1 VDD pmos_devsim W=180n L=45n
MP2 n1 B n2 VDD pmos_devsim W=180n L=45n
MP3 n2 C VDD VDD pmos_devsim W=180n L=45n

* Pull-down network (NMOS) - in parallel
MN1 Y A VSS VSS nmos_devsim W=180n L=45n
MN2 Y B VSS VSS nmos_devsim W=180n L=45n
MN3 Y C VSS VSS nmos_devsim W=180n L=45n

* Load
Cload Y 0 0.5f

.control

set wr_singlescale
set wr_vecnames

tran 5p 5u

wrdata results/NOR3X2_transient.dat v(A) v(B) v(C) v(Y)

*plot v(A) v(B) v(C) v(Y)
plot v(A)
plot v(B)
plot v(C)
plot v(Y)
.endc



