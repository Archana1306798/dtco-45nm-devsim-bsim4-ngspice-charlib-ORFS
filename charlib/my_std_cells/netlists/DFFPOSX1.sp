* DFFPOSX1 using NAND gates (master-slave configuration)

********* NAND2 *********
.subckt NAND2 A B Y VDD VSS
M1 Y A VDD VDD pmos_devsim W=90n L=45n
M2 Y B VDD VDD pmos_devsim W=90n L=45n
M3 Y A n1 VSS nmos_devsim W=90n L=45n
M4 n1 B VSS VSS nmos_devsim W=90n L=45n
.ends NAND2

********* Inverter *********
.subckt INV A Y VDD VSS
X0 A VDD Y VDD VSS NAND2
.ends INV

********* D-Latch *********
.subckt D_LATCH D EN Q_D VDD VSS
X1 D  EN n1 VDD VSS NAND2
X2 n1 EN n2 VDD VSS NAND2
X3 n1 n4 Q_D VDD VSS NAND2
X4 n2 Q_D n4 VDD VSS NAND2
.ends D_LATCH

********* Positive Edge DFF *********
.subckt DFFPOSX1 D CLK Q VDD VSS

XINV CLK CLK_INV VDD VSS INV

* Master latch: transparent when CLK = 0
XMASTER D CLK_INV QM VDD VSS D_LATCH

* Slave latch: transparent when CLK = 1
XSLAVE QM CLK Q_D VDD VSS D_LATCH

* Output buffer
XBUF1 Q_D Y_INV VDD VSS INV
XBUF2 Y_INV Q VDD VSS INV

.ends DFFPOSX1
