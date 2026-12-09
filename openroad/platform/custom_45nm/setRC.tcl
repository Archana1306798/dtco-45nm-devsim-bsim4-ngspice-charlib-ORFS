# Liberty units are pF, kOhm
set_layer_rc -layer metal1 -resistance 5.4286e-03 -capacitance 7.41819E-05
set_layer_rc -layer metal2 -resistance 3.70635E-03 -capacitance 8.33611E-05
set_layer_rc -layer metal3 -resistance 3.57728E-03 -capacitance 1.03981E-04
set_layer_rc -layer metal4 -resistance 1.47397E-03 -capacitance 1.19150E-04
set_layer_rc -layer metal5 -resistance 1.49065E-03 -capacitance 1.09256E-04
set_layer_rc -layer metal6 -resistance 1.50265E-03 -capacitance 1.14168E-04

set_wire_rc -signal -layer metal3
set_wire_rc -clock -layer metal5
