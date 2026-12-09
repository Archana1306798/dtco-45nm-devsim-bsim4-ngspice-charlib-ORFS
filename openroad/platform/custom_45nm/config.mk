export MAKE_TRACKS = $(PLATFORM_DIR)/make_tracks.tcl
export SET_RC_TCL  = $(PLATFORM_DIR)/setRC.tcl
export PDN_TCL     = $(PLATFORM_DIR)/pdn.tcl

export CDL_FILE = $(PLATFORM_DIR)/cdl/custom_45nm.cdl
export GDS_ALLOW_EMPTY = .*

export ABC_DRIVER_CELL = BUFX1
export ABC_LOAD_IN_FF  = 5.0
export MIN_BUF_CELL_AND_PORTS = BUFX1 A Y

export LIB_FILES = $(PLATFORM_DIR)/lib/custom_45.lib
export TECH_LEF = $(PLATFORM_DIR)/lef/custom_45nm_tech.lef
export SC_LEF   = $(PLATFORM_DIR)/lef/custom_45nm_macro.lef


#export TIEHI_CELL_AND_PORT =
#export TIELO_CELL_AND_PORT =

export PLACE_SITE = core
export FILL_CELLS = FILL1
export DONT_USE_CELLS = FILL1

export IO_PLACER_H = metal3
export IO_PLACER_V = metal2

export MIN_ROUTING_LAYER = metal2
export MIN_CLK_ROUTING_LAYER = metal4
export MAX_ROUTING_LAYER = metal6

