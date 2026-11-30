
********* Include NAND gate *********
* 2-input CMOS NAND gate

.subckt NAND2 A B Y VDD VSS

* Parallel PMOS
M1 Y A VDD VDD pmos_devsim W=90n L=45n
M2 Y B VDD VDD pmos_devsim W=90n L=45n

* Series NMOS
M3 Y A n1 VSS nmos_devsim W=90n L=45n
M4 n1 B VSS VSS nmos_devsim W=90n L=45n

.ends NAND2


********* Inverter using NAND *********

.subckt INV A Y VDD VSS

X0 A VDD Y VDD VSS NAND2

.ends INV


********* D-Latch using NAND gates *********

.subckt D_LATCH D EN Q_D VDD VSS

* Generate complementary data
*XINV_D D D_BAR VDD VSS INV

* Input gating
*X1 D     EN S_BAR VDD VSS NAND2
*X2 D_BAR EN R_BAR VDD VSS NAND2

* Cross-coupled NAND gates
*X3 S_BAR Q_BAR Q_D VDD VSS NAND2
*X4 R_BAR Q_D   Q_BAR VDD VSS NAND2

X1 D  EN n1 VDD VSS NAND2
X2 n1 EN n2 VDD VSS NAND2
X3 n1 n4 Q_D VDD VSS NAND2
X4 n2 Q_D n4 VDD VSS NAND2

.ends D_LATCH


********* Negative-edge D Flip-Flop *********

.subckt DFFNEGX1 D CLK Q VDD VSS

* Clock inverter
XINV CLK CLK_INV VDD VSS INV

* Master latch: enabled when CLK = 1
XMASTER D CLK QM VDD VSS D_LATCH

* Slave latch: enabled when CLK = 0
XSLAVE QM CLK_INV Q_D VDD VSS D_LATCH

* Output buffer
XBUF1 Q_D Y_INV VDD VSS INV
XBUF2 Y_INV Q VDD VSS INV

.ends DFFNEGX1

