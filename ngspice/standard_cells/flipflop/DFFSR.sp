* DFFSR using NAND gates (master-slave configuration)

.include '../bsim4/bsim4_pmos.model'
.include '../bsim4/bsim4_nmos.model'

* CMOS D Flip-Flop using NAND gates (Master-Slave)

********* Supply *********
VDD VDD 0 DC 1.0
VSS VSS 0 DC 0

********* Inputs *********
* Clock: 1us period, 50% duty
VCLK CLK 0 PULSE(0 1 0n 100p 100p 500n 1u)

* Data: Toggles every 2us
VD D 0 PULSE(0 1 0n 100p 100p 1u 2u)

VS S 0 PULSE(1 0 0u 100p 100p 2u 4u)     
VR R 0 PULSE(1 0 1u 100p 100p 2u 4u)  

********* Include NAND gate *********
* 2-input CMOS NAND gate
.subckt NAND2 A B Y VDD VSS
M1 Y_NAND A VDD VDD pmos_devsim W=90n L=45n
M2 Y_NAND B VDD VDD pmos_devsim W=90n L=45n
M3 Y_NAND A n1 VSS nmos_devsim W=90n L=45n
M4 n1 B VSS VSS nmos_devsim W=90n L=45n
M5 Y_INV1 Y_NAND VDD VDD pmos_devsim W=90n L=45n
M6 Y_INV1 Y_NAND VSS VSS nmos_devsim W=90n L=45n
M7 Y Y_INV1 VDD VDD pmos_devsim W=90n L=45n
M8 Y Y_INV1 VSS VSS nmos_devsim W=90n L=45n
.ends

********* Inverter using NAND *********
.subckt INV A Y VDD VSS
X0 A VDD Y VDD VSS NAND2
.ends

* Buffer definition using 2 inverters (optional)
.subckt BUF IN OUT VDD VSS
XINV1 IN n1 VDD VSS INV
XINV2 n1 OUT VDD VSS INV
.ends

XINV D D_INV VDD VSS INV

X1 D CLK n1 VDD VSS NAND2
X2 D_INV CLK n2 VDD VSS NAND2
X3 n1 n3 Q_D VDD VSS NAND2
X4 Q_D n2 n3 VDD VSS NAND2

XBUF Q_D Q VDD VSS BUF

CL Q 0 0.5f


.control

set wr_singlescale
set wr_vecnames

tran 5p 5u

wrdata results/DFFSR_transient.dat v(D) v(CLK) v(S) v(R) v(Q)

plot V(D) 
plot V(CLK)
plot V(S)
plot V(R) 
plot V(Q)
.endc

  

 


