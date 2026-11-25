* Half Adder with BSIM4 nmos and pmos

.include '../bsim4/bsim4_nmos.model'
.include '../bsim4/bsim4_pmos.model'

VDD VDD 0 1.0
VSS VSS 0 0

VA A 0 PULSE(0 1 0n 100p 100p 500n 1000n)
VB B 0 PULSE(0 1 0n 100p 100p 250n 500n)

* Half Adder - HAX1
* Inputs: A, B
* Outputs: YS, YC

* SUM = A XOR B using 8-transistor XOR
M1 n1 A VSS VSS nmos_devsim L=45n W=90n
M2 n1 A VDD VDD pmos_devsim L=45n W=90n
M3 n2 B VSS VSS nmos_devsim L=45n W=90n
M4 n2 B VDD VDD pmos_devsim L=45n W=90n

M5 YS A n2 VSS nmos_devsim L=45n W=90n
M6 YS A B VDD pmos_devsim L=45n W=90n
M7 YS n1 B VSS nmos_devsim L=45n W=90n
M8 YS n1 n2 VDD pmos_devsim L=45n W=90n


* COUT = A AND B
* NAND part
M9 Y_NAND A VDD VDD pmos_devsim L=45n W=90n
M10 Y_NAND B VDD VDD pmos_devsim L=45n W=90n
M11 Y_NAND A n2 VSS nmos_devsim L=45n W=90n
M12 n2 B VSS VSS nmos_devsim L=45n W=90n

* Inverter part
M13 YC Y_NAND VSS VSS nmos_devsim L=45n W=90n
M14 YC Y_NAND VDD VDD pmos_devsim L=45n W=90n

* Load
Cload_S YS 0 0.5f
Cload_C YC 0 0.5f

.control

set wr_singlescale
set wr_vecnames

tran 5p 5u

wrdata results/HAX1_transient.dat v(A) v(B) v(YS) v(YC)

*plot v(A) v(B) v(YS) v(YC)
plot v(A)
plot v(B)
plot v(YS)
plot v(YC)
*gnuplot nandplot v(a) v(b) v(ys) v(yc)
.endc


