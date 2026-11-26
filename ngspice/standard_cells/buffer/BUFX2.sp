* Buffer using your NMOS and PMOS models
.include '../bsim4/bsim4_nmos.model'
.include '../bsim4/bsim4_pmos.model'

VDD VDD 0 1
VSS VSS 0 0
VIN A 0 PULSE(0 1 0n 100p 100p 200n 400n)

* First inverter part
M1 Y_1 A 0 0 nmos_devsim W=180n L=45n
M2 Y_1 A VDD VDD pmos_devsim W=180n L=45n 

* Second inverter part
M3 Y Y_1 0 0 nmos_devsim W=180n L=45n
M4 Y Y_1 VDD VDD pmos_devsim W=180n L=45n

Cload Y 0 0.5f
.control

set wr_singlescale
set wr_vecnames

run
dc VIN 0 1.0 0.01
setplot dc1
plot v(A) v(Y)

reset

tran 5p 2u  

wrdata results/BUFX2_transient.dat v(A) v(Y)

setplot tran1
plot v(A) 
plot v(Y)
.endc



