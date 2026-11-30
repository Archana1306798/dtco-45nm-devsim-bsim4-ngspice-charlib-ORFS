* Full Adder using BSIM4 nmos and pmos

.subckt FAX1 A B C YS YC VDD VSS
* Full Adder - FAX1
* Inputs: A, B, C
* Outputs: YS, YC

* Transistor-level XOR for A XOR B
M1 n1 A VSS VSS nmos_devsim L=45n W=90n
M2 n1 A VDD VDD pmos_devsim L=45n W=90n
M3 n2 B VSS VSS nmos_devsim L=45n W=90n
M4 n2 B VDD VDD pmos_devsim L=45n W=90n

M5 X1 A n2 VSS nmos_devsim L=45n W=90n
M6 X1 A B VDD pmos_devsim L=45n W=90n
M7 X1 n1 B VSS nmos_devsim L=45n W=90n
M8 X1 n1 n2 VDD pmos_devsim L=45n W=90n

* Second XOR: X1 XOR C
M9 n3 X1 VSS VSS nmos_devsim L=45n W=90n
M10 n3 X1 VDD VDD pmos_devsim L=45n W=90n
M11 n4 C VSS VSS nmos_devsim L=45n W=90n
M12 n4 C VDD VDD pmos_devsim L=45n W=90n

M13 YS X1 n4 VSS nmos_devsim L=45n W=90n
M14 YS X1 C VDD pmos_devsim L=45n W=90n
M15 YS n3 C VSS nmos_devsim L=45n W=90n
M16 YS n3 n4 VDD pmos_devsim L=45n W=90n

* AND1 A AND B
M17 Y_NAND1 A VDD VDD pmos_devsim L=45n W=90n
M18 Y_NAND1 B VDD VDD pmos_devsim L=45n W=90n
M19 Y_NAND1 A n5 VSS nmos_devsim L=45n W=90n
M20 n5 B VSS VSS nmos_devsim L=45n W=90n

M21 Y_AND1 Y_NAND1 VSS VSS nmos_devsim L=45n W=90n
M22 Y_AND1 Y_NAND1 VDD VDD pmos_devsim L=45n W=90n

* AND2 B AND C
M23 Y_NAND2 B VDD VDD pmos_devsim L=45n W=90n
M24 Y_NAND2 C VDD VDD pmos_devsim L=45n W=90n
M25 Y_NAND2 B n6 VSS nmos_devsim L=45n W=90n
M26 n6 C VSS VSS nmos_devsim L=45n W=90n

M27 Y_AND2 Y_NAND2 VSS VSS nmos_devsim L=45n W=90n
M28 Y_AND2 Y_NAND2 VDD VDD pmos_devsim L=45n W=90n

* AND3 A AND C
M29 Y_NAND3 A VDD VDD pmos_devsim L=45n W=90n
M30 Y_NAND3 C VDD VDD pmos_devsim L=45n W=90n
M31 Y_NAND3 A n7 VSS nmos_devsim L=45n W=90n
M32 n7 C VSS VSS nmos_devsim L=45n W=90n

M33 Y_AND3 Y_NAND3 VSS VSS nmos_devsim L=45n W=90n
M34 Y_AND3 Y_NAND3 VDD VDD pmos_devsim L=45n W=90n

* NOR AND1 | AND2 | AND3
M35 Y_NOR Y_AND1 n8 VDD pmos_devsim L=45n W=90n
M36 n8 Y_AND2 n9 VDD pmos_devsim L=45n W=90n
M37 n9 Y_AND3 VDD VDD pmos_devsim L=45n W=90n
M38 Y_NOR Y_AND1 VSS VSS nmos_devsim L=45n W=90n
M39 Y_NOR Y_AND2 VSS VSS nmos_devsim L=45n W=90n
M40 Y_NOR Y_AND3 VSS VSS nmos_devsim L=45n W=90n

* ~NOR = OR
M41 YC Y_NOR VDD VDD pmos_devsim L=45n W=90n
M42 YC Y_NOR VSS VSS nmos_devsim L=45n W=90n

.ends FAX1

