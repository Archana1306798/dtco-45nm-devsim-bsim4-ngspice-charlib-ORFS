# BSIM4 Compact Model Development – 45 nm Technology

## 1. Overview

This directory contains the BSIM4 compact model development and parameter calibration for the custom 45 nm CMOS technology.

The electrical characteristics and device parameters extracted from DEVSIM are used as the reference for developing and tuning the BSIM4 NMOS and PMOS models.

The calibrated compact models are intended for circuit-level simulation using ngspice and subsequent standard-cell characterization using CharLib.

## 2. Technology Details

| Parameter | Value |
|---|---|
| Technology node | 45 nm |
| Channel length (L) | 45 nm |
| Device width (W) | 90 nm |
| Gate oxide thickness | 4.5 Å (0.45 nm) |
| Supply voltage (VDD) | 1.0 V |
| Compact model | BSIM4 |
| BSIM version | 4.81 |
| SPICE model level | 14 |

## 3. Directory Structure

```text
bsim4/
├── README.md
├── nmosfet/
│   └── bsim4_nmos.model
└── pmosfet/
    └── bsim4_pmos.model
```

Additional simulation scripts, parameter extraction results, and validation plots can be organized into the respective device directories if maintained separately.

## 4. NMOS Compact Model

The NMOS BSIM4 model is developed using the electrical characteristics and extracted parameters obtained from the DEVSIM NMOS simulations.

The model parameters are calibrated to reproduce the device behaviour, including:

- Threshold voltage (VTH0)
- Drain-induced barrier lowering (DIBL)
- Subthreshold characteristics
- Drain current versus gate voltage (ID–VG)
- Drain current versus drain voltage (ID–VD)
- Channel-length modulation
- Output resistance
- Gate and terminal capacitances
- Series resistance and mobility-related effects

**Model file:** `nmosfet/bsim4_nmos.model`

## 5. PMOS Compact Model

The PMOS BSIM4 model is developed using the corresponding PMOS electrical characteristics and extracted device parameters from DEVSIM.

The model is calibrated to reproduce PMOS threshold voltage, current characteristics, short-channel effects, and other relevant electrical properties.

**Model file:** `pmosfet/bsim4_pmos.model`

## 6. Model Validation

The calibrated NMOS and PMOS models are evaluated using ngspice.

The validation includes:

- Transfer characteristics
- Output characteristics
- Threshold voltage behaviour
- Subthreshold behaviour
- Capacitance characteristics
- Comparison of BSIM4 model behaviour with DEVSIM reference characteristics

## 7. Integration with the DTCO Flow

The BSIM4 compact models serve as the link between device-level simulation and circuit-level design.

The intended workflow is:

1. Extract device characteristics and parameters using DEVSIM.
2. Develop and calibrate the BSIM4 NMOS and PMOS models.
3. Validate the compact models using ngspice.
4. Use the validated models for standard-cell circuit simulation.
5. Characterize standard cells using CharLib.
6. Generate timing and power libraries for the subsequent digital implementation flow.

## 8. Tools Used

- DEVSIM – Device-level simulation and parameter extraction
- BSIM4 – Compact transistor modelling
- ngspice – Circuit-level simulation and model validation

## 9. Project Status

The BSIM4 NMOS and PMOS compact model files are maintained in their respective directories. Model calibration and validation are based on the extracted DEVSIM characteristics.
