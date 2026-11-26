* Inverter using your NMOS and PMOS models
.include '../bsim4/bsim4_nmos.model'
.include '../bsim4/bsim4_pmos.model'

VDD VDD 0 1.0
VSS VSS 0 0
VIN A 0 PULSE(0 1 0n 100p 100p 400n 800n)

M1 Y A 0 0 nmos_devsim W=360n L=45n
M2 Y A VDD VDD pmos_devsim W=360n L=45n

Cload Y 0 0.5f
.control

set wr_singlescale
set wr_vecnames

run
dc VIN 0 1.0 0.01
setplot dc1
plot v(A) v(Y)

reset
tran 5p 5u 

wrdata results/INVX4_transient.dat v(A) v(Y)

setplot tran1
plot v(A) 
plot v(Y)
.endc


