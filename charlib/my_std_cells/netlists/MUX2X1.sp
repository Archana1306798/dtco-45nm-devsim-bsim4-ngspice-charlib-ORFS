* MUX with BSIM4 nmos and pmos


.subckt MUX2X1 A B S Y VDD VSS

* Inverted select signal
M1 nS S VDD VDD pmos_devsim W=90n L=45n
M2 nS S VSS VSS nmos_devsim W=90n L=45n

* Transmission gate for A path (S = 0)
M3 Y_MUX S  A VDD pmos_devsim W=90n L=45n
M4 Y_MUX nS A VSS nmos_devsim W=90n L=45n

* Transmission gate for B path (S = 1)
M5 Y_MUX nS B VDD pmos_devsim W=90n L=45n
M6 Y_MUX S  B VSS nmos_devsim W=90n L=45n

* Two-stage output buffer
M7 Y_INV Y_MUX VDD VDD pmos_devsim W=90n L=45n
M8 Y_INV Y_MUX VSS VSS nmos_devsim W=90n L=45n

M9 Y Y_INV VDD VDD pmos_devsim W=90n L=45n
M10 Y Y_INV VSS VSS nmos_devsim W=90n L=45n

.ends MUX2X1

