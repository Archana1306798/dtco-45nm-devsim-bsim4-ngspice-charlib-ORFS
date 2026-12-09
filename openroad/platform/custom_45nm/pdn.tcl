add_global_connection -net {VDD} -inst_pattern {.*} -pin_pattern {^VDD$} -power
add_global_connection -net {VSS} -inst_pattern {.*} -pin_pattern {^VSS$} -ground

global_connect

set_voltage_domain -name {CORE} -power {VDD} -ground {VSS}

define_pdn_grid -name {grid} -voltage_domains {CORE}
add_pdn_stripe -grid {grid} -layer {metal1} -width {0.100} -followpins
add_pdn_stripe -grid {grid} -layer {metal4} -width {0.400} -pitch {10.0} -offset {2.0} -spacing {2.0}
add_pdn_stripe -grid {grid} -layer {metal5} -width {0.400} -pitch {10.0} -offset {2.0} -spacing {2.0}
add_pdn_stripe -grid {grid} -layer {metal6} -width {0.400} -pitch {10.0} -offset {2.0} -spacing {2.0}

add_pdn_connect -grid {grid} -layers {metal1 metal4}
add_pdn_connect -grid {grid} -layers {metal4 metal5}
add_pdn_connect -grid {grid} -layers {metal5 metal6}
