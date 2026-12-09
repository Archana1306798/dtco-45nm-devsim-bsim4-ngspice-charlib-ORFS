# OpenROAD — Custom 45 nm DTCO

## Overview

This section documents the physical implementation of an experimental 45 nm standard-cell technology using OpenROAD-flow-scripts (ORFS).

The objective is to integrate device models, standard-cell characterization, and physical-design technology files into a reproducible RTL-to-physical-design flow.

## Technology

- Technology node: Experimental 45 nm
- Supply voltage: 1.0 V
- Standard-cell transistor channel length: 45 nm
- Standard-cell transistor width: 90 nm
- Routing layers: 6 metal layers
- Standard-cell library: Custom 45 nm
- Timing library: custom_45.lib

## DTCO Flow

1. DEVSIM device simulation
2. BSIM4 model extraction
3. ngspice device and standard-cell validation
4. CharLib standard-cell characterization
5. Liberty and LEF integration
6. RTL synthesis using ORFS
7. Floorplanning and placement
8. Clock-tree synthesis, if applicable
9. Global routing
10. Detailed routing

## Platform

The custom platform contains technology LEF, standard-cell LEF, Liberty, GDS, CDL, and ORFS configuration files.

## Design

The RTL design and timing constraints used for the implementation are stored under `designs/custom_45nm/`.

## Results

The repository contains selected synthesis, placement, timing, and routing reports from the completed run.

## Current Status

Pre-layout DTCO and ORFS implementation through routing have been completed.

The design is an experimental research platform and is not a foundry-qualified or signoff-ready PDK.

## Future Work

- Complete and validate standard-cell physical views
- Perform DRC and LVS
- Extract routed parasitics
- Run post-layout timing analysis
- Investigate device and cell-level DTCO optimization
