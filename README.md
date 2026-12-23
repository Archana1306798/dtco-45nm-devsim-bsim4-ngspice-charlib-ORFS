# dtco-45nm-devsim-bsim4-ngspice-charlib-ORFS
45 nm DTCO flow using DEVSIM, BSIM4, ngspice, CharLib for standard-cell characterization and ORFS for RTL to GDSII
# 45 nm DTCO: DEVSIM → BSIM4 → ngspice → CharLib

A research-oriented 45 nm Design Technology Co-Optimization (DTCO) project covering device simulation, electrical parameter extraction, BSIM4 compact modeling, SPICE validation, and standard-cell characterization.

## Project Overview

This project explores a device-to-circuit DTCO flow using open-source tools.

The current flow is:

```text
DEVSIM
   │
   ▼
45 nm MOSFET Device Simulation
   │
   ▼
Electrical Parameter Extraction
   │
   ├── Threshold Voltage (VTH)
   ├── Mobility
   ├── Subthreshold Characteristics
   ├── Series Resistance
   ├── Short-Channel Effects
   ├── Velocity Saturation
   └── Capacitance
   │
   ▼
BSIM4 Compact Model
   │
   ▼
ngspice
   │
   ├── NMOS Validation
   ├── PMOS Validation
   ├── Inverter
   └── Standard Cells
   │
   ▼
CharLib
   │
   ▼
Standard-Cell Characterization
   │
   ▼
Liberty Library
```

## Tools

| Tool    | Purpose                                        |
| ------- | ---------------------------------------------- |
| DEVSIM  | Semiconductor device simulation                |
| BSIM4   | Compact transistor modeling                    |
| ngspice | SPICE circuit simulation                       |
| CharLib | Standard-cell characterization                 |
| LibreCell| Generating GDS                                |
| KLayout | Verification                                   |
| Python  | Simulation and parameter-extraction automation |
| Docker  | Reproducible simulation environment            |
| ORFS    | RTL to GDSII                                   |

## Technology

* Technology node: 45 nm
* Device types: NMOS and PMOS
* Compact model: BSIM4
* Circuit simulator: ngspice
* Cell characterization: CharLib

## Current Progress

### Device Simulation

* [x] NMOS device simulation
* [x] PMOS device simulation
* [x] Id-Vgs characteristics
* [x] Id-Vds characteristics
* [x] Threshold-voltage extraction
* [x] Mobility analysis
* [x] Resistance extraction
* [x] Short-channel parameter extraction
* [x] Subthreshold parameter extraction
* [x] Capacitance extraction

### BSIM4 Modeling

* [x] NMOS BSIM4 model
* [x] PMOS BSIM4 model
* [x] Parameter extraction and tuning
* [x] Model validation using ngspice

### Circuit Simulation

* [x] NMOS/PMOS SPICE validation
* [x] Inverter
* [x] AND2X1
* [x] Additional standard cells

### Standard-Cell Characterization

* [x] CharLib environment
* [x] Standard-cell SPICE netlists
* [x] CharLib configuration
* [x] Complete characterization run
* [x] Connect the library to ORFS

## Current Status

The liberty file is generated. Next is to connect the generated standard-cell library to an actual digital implementation flow using OpenROAD.

The repository will be updated with the final characterization results after the current CharLib run is completed and verified.

## Planned Work

### Standard-Cell Library

* Complete characterization
* Generate Liberty timing tables
* Validate timing and transition data
* Expand the standard-cell library

### DTCO

* Study transistor sizing versus performance
* Analyze delay, power and area
* Investigate technology/design trade-offs
* Connect device-level parameters with circuit-level performance

### Future Direction

The longer-term goal is to extend this work toward an open-source ASIC/tapeout flow and investigate the possibility of taking a selected design toward silicon using an appropriate open-source PDK and Tiny Tapeout.

## Repository Structure

```text
devsim/
    Device simulation

extraction/
    Electrical parameter extraction

bsim4/
    BSIM4 compact models and validation

spice/
    ngspice netlists and testbenches

charlib/
    Standard-cell characterization

results/
    Simulation and characterization results

docs/
    Project methodology and documentation
```

## Reproducibility

The project is being developed in a containerized environment to make the simulation and characterization flow reproducible.

Detailed environment and execution instructions will be added as the project develops.

## Status

This project is an ongoing research and learning project.

More detailed results, plots, characterization data, and documentation will be added progressively.
