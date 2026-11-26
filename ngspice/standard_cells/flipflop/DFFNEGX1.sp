* DFFNEGX1 using NAND gates (master-slave configuration)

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

CL Q 0 0.5f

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

********* D-Latch using NAND gates *********
.subckt D_LATCH D EN Q_D VDD VSS
* Internals
X1 D  EN  n1 VDD VSS NAND2
X2 n1 EN   n2 VDD VSS NAND2
X3 n1 n4  Q_D  VDD VSS NAND2
X4 n2 Q_D   n4 VDD VSS NAND2
.ends

********* D Flip-Flop using Master-Slave *********
* CLK_INV = NOT(CLK)
XINV CLK CLK_INV VDD VSS INV

* Master latch (enabled when CLK = 0)
XMASTER D CLK QM VDD VSS D_LATCH

* Slave latch (enabled when CLK = 1)
XSLAVE QM CLK_INV Q_D VDD VSS D_LATCH

* BUF to strengthen
XBUF1 Q_D Y_INV VDD VSS INV
XBUF2 Y_INV Q VDD VSS INV
********* Control *********

.control

set wr_singlescale
set wr_vecnames

tran 5p 5u

wrdata results/DFFNEGX1_transient.dat v(D) v(CLK) v(Q)

run
plot v(D)
plot v(CLK)
plot v(Q)
.endc



