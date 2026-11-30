* NOR3X2 gate with BSIM4 nmoa and pmos

.subckt NOR3X2 A B C Y VDD VSS

* Pull-up network (PMOS) - in series
MP1 Y A n1 VDD pmos_devsim W=180n L=45n
MP2 n1 B n2 VDD pmos_devsim W=180n L=45n
MP3 n2 C VDD VDD pmos_devsim W=180n L=45n

* Pull-down network (NMOS) - in parallel
MN1 Y A VSS VSS nmos_devsim W=180n L=45n
MN2 Y B VSS VSS nmos_devsim W=180n L=45n
MN3 Y C VSS VSS nmos_devsim W=180n L=45n

.ends NOR3X2


