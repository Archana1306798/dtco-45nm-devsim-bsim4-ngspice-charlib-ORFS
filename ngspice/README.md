# ngspice Circuit Simulation – 45 nm Technology

## 1. Overview

This directory contains circuit-level simulations and validation of the custom 45 nm CMOS technology using ngspice.

The BSIM4 NMOS and PMOS compact models developed using DEVSIM-extracted device characteristics are used for transistor-level circuit simulations.

The primary objective is to validate the compact models and evaluate the electrical behaviour of basic CMOS circuits before proceeding to standard-cell characterization.

## 2. Technology Details

| Parameter | Value |
|---|---|
| Technology node | 45 nm |
| Channel length (L) | 45 nm |
| Device width (W) | 90 nm |
| Supply voltage (VDD) | 1.0 V |
| Compact model | BSIM4 |
| BSIM version | 4.81 |
| SPICE model level | 14 |
| Circuit simulator | ngspice |

## 3. Directory Structure

```text
ngspice/
├── README.md
├── bsim4/
│   ├── bsim4_nmos.model
│   ├── bsim4_pmos.model
├── standard_cells/
│   ├── inverter/
│   ├── nand/
│   ├── nor/
│   ├── and/
│   ├── or/
│   ├── mux/
│   └── buffer/
|   |__ xor/
|   |__ xnor/
|   |__ and-or-inverter/
|   |__ adder/
|   |__ flipflops/
├── scripts/
└── results/
    ├── csv_files/
    ├── plots/
```

## 4. BSIM4 Model Integration

The calibrated BSIM4 NMOS and PMOS compact models are used for circuit-level simulation.

The model files are maintained in the `bsim4/` directory:

- `bsim4/bsim4_nmos.model`
- `bsim4/bsim4_pmos.model`

The ngspice netlists reference these models for transistor-level simulations.

## 5. Device-Level Model Validation

The NMOS and PMOS models are evaluated independently using ngspice.

The simulated results are compared with the corresponding DEVSIM reference characteristics wherever applicable.

## 6. Basic CMOS Circuit Simulations

The validated BSIM4 models are used to construct and simulate basic CMOS circuits.

The circuits include:

- CMOS inverter
- NAND gates
- NOR gates
- AND gates
- OR gates
- XOR gates
- XNOR gates
- AOI and OAI gates
- Adders
- Multiplexer
- Buffer
- Flipflops

The simulations are used to evaluate the functionality and electrical behaviour of the circuits.

## 7. Simulation Analysis

The circuit simulations are performed using different ngspice analyses:

### DC Analysis
Used to evaluate operating points, voltage transfer characteristics and static current behaviour.

### Transient Analysis
Used to evaluate switching behaviour, propagation delay, rise time and fall time.

## 8. Results and Validation

Simulation outputs are maintained in the `results/` directory.

The results may include:

- Voltage and current plots
- Transient response waveforms
- DC sweep data
- CSV files
- Comparison plots

These results provide the basis for validating the circuit behaviour of the custom 45 nm technology.

Note: Since CSV abd DAT files are too large, only first 100 lines are uploaded.

## 9. Integration with the DTCO Flow

ngspice acts as the circuit-level simulation stage in the DTCO workflow.

The intended flow is:

1. Extract device characteristics using DEVSIM.
2. Develop and calibrate BSIM4 compact models.
3. Validate the NMOS and PMOS models using ngspice.
4. Simulate basic CMOS circuits using the calibrated models.
5. Characterize standard cells using CharLib.
6. Generate timing and power libraries.
7. Proceed to digital implementation using OpenROAD.

## 10. Tools Used

- DEVSIM – Device-level simulation
- BSIM4 – Compact transistor modelling
- ngspice – Circuit-level simulation
- Python – Simulation data processing and plotting

## 11. Project Status

The calibrated BSIM4 NMOS and PMOS models are used for circuit-level simulation and validation.

The basic CMOS circuit simulations provide the foundation for subsequent standard-cell characterization and digital implementation.
