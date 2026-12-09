export DESIGN_NICKNAME = gcd
export DESIGN_NAME     = gcd
export PLATFORM        = custom_45nm

export VERILOG_FILES = $(sort $(wildcard $(DESIGN_HOME)/src/$(DESIGN_NICKNAME)/*.v))
export SDC_FILE      = $(DESIGN_HOME)/$(PLATFORM)/$(DESIGN_NICKNAME)/constraint.sdc

# Conservative floorplan & density settings for initial 35-cell DTCO bring-up
export CORE_UTILIZATION  = 25
export CORE_ASPECT_RATIO = 1
export CORE_MARGIN       = 2
export PLACE_DENSITY     = 0.50
