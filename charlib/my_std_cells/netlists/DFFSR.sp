
**********************************************************************
* DFFSR - Positive Edge Triggered D Flip-Flop with Asynchronous
*         Active-Low SET and RESET
*
* Technology : 45 nm
* Supply     : 1.0 V
* NMOS       : nmos_devsim
* PMOS       : pmos_devsim
* W          : 90 nm
* L          : 45 nm
*
* Pin order: D CLK S R Q VDD VSS
*
* CLK : Positive-edge triggered
* S    : Active-low asynchronous SET
* R    : Active-low asynchronous RESET
**********************************************************************


******************** CMOS INVERTER *******************************

.subckt INV A Y VDD VSS

MP1 Y A VDD VDD pmos_devsim W=90n L=45n
MN1 Y A VSS VSS nmos_devsim W=90n L=45n

.ends INV


******************** CMOS NAND2 **********************************

.subckt NAND2 A B Y VDD VSS

MP1 Y A VDD VDD pmos_devsim W=90n L=45n
MP2 Y B VDD VDD pmos_devsim W=90n L=45n

MN1 Y A n1 VSS nmos_devsim W=90n L=45n
MN2 n1 B VSS VSS nmos_devsim W=90n L=45n

.ends NAND2


******************** CMOS AND2 ***********************************

.subckt AND2 A B Y VDD VSS

XN1 A B nbar VDD VSS NAND2
XI1 nbar Y VDD VSS INV

.ends AND2


******************** OUTPUT BUFFER *******************************

.subckt BUF IN OUT VDD VSS

XI1 IN nbuf VDD VSS INV
XI2 nbuf OUT VDD VSS INV

.ends BUF


******************** D LATCH *************************************
* Active-high enable
* Transparent when EN = 1
* Stores data when EN = 0
*
* Pin order: D EN Q QB VDD VSS
******************************************************************

.subckt DLATCH D EN Q QB VDD VSS

* Input inversion
XINV D DB VDD VSS INV

* Data steering NAND gates
XN1 D  EN SB VDD VSS NAND2
XN2 DB EN RB VDD VSS NAND2

* Cross-coupled NAND latch
XN3 SB QB Q  VDD VSS NAND2
XN4 RB Q  QB VDD VSS NAND2

.ends DLATCH


******************** MASTER-SLAVE DFFSR *************************
*
* Master latch : Transparent when CLK = 0
* Slave latch  : Transparent when CLK = 1
*
* Asynchronous SET  : S = 0 forces Q = 1
* Asynchronous RESET: R = 0 forces Q = 0
*
* Pin order: D CLK S R Q VDD VSS
******************************************************************

.subckt DFFSR D CLK S R Q VDD VSS


******************** CLOCK INVERSION ****************************

XCLKINV CLK CLKB VDD VSS INV


******************** MASTER LATCH *******************************
* Master latch is enabled when CLK = 0

XMASTER D CLKB QM QMB VDD VSS DLATCH


******************** SLAVE LATCH DATA STEERING ******************
* Slave latch is enabled when CLK = 1

XSLAVE_D QM  CLK SS_DATA VDD VSS NAND2
XSLAVE_DB QMB CLK RS_DATA VDD VSS NAND2


******************** ASYNCHRONOUS SET/RESET *********************
* Active-low SET forces slave latch set input low.
* Active-low RESET forces slave latch reset input low.

XSET SS_DATA S SS VDD VSS AND2
XRESET RS_DATA R RR VDD VSS AND2


******************** SLAVE LATCH STORAGE ************************

XSLAVE_Q  SS QB_INT Q_INT  VDD VSS NAND2
XSLAVE_QB RR Q_INT  QB_INT VDD VSS NAND2

******************** OUTPUT BUFFER ******************************

XBUF Q_INT Q VDD VSS BUF


.ends DFFSR


**********************************************************************
* END OF DFFSR
**********************************************************************

