# 45nm Standard Cell Characterization Using CharLib

## Overview

This section contains the standard-cell characterization setup and results for a custom 45nm technology library using **CharLib**.

The characterization process uses custom standard-cell SPICE netlists and extracted BSIM4 NMOS and PMOS transistor models developed in the earlier stages of this project.

The primary objective is to generate a Liberty (`.lib`) timing and power characterization library that can be used in digital synthesis and physical design workflows.

## Technology and Simulation Parameters

| Parameter | Value |
|---|---|
| Technology node | 45 nm |
| Channel length | 45 nm |
| Supply voltage (VDD) | 1.0 V |
| Ground voltage (VSS) | 0 V |
| NMOS model | Custom BSIM4 |
| PMOS model | Custom BSIM4 |
| Characterization tool | CharLib |
| Circuit simulator | ngspice |
| Output format | Liberty (.lib) |

*Note: Individual characterization parameters, including slew, load and timing thresholds, are defined in the YAML configuration file.*

## Directory Structure

```text
charlib/
│
├── README.md
│
├── charlib_projects/
│   └── my_std_cells/
│       ├── netlists/
│       │   └── Standard-cell SPICE netlists
│       │
│       ├── models/
│       │   ├── bsim4_nmos.model
│       │   └── bsim4_pmos.model
│       │
│       ├── config/
│       │   └── custom_45nm_config.yaml
│       │
│       ├── results/
│       │   ├── custom_45.lib
│
└── docs/
    └── characterization_notes.md
```

## Characterization Methodology

The standard-cell characterization follows these steps:

1. Develop transistor-level SPICE netlists for the standard cells.
2. Integrate the extracted BSIM4 NMOS and PMOS models.
3. Configure characterization parameters using the custom YAML configuration.
4. Execute CharLib with the ngspice simulation backend.
5. Perform timing and power characterization across specified input slew and output load conditions.
6. Generate Liberty-format characterization data.
7. Validate the generated library and document characterization results.

## Standard Cells

The characterization setup includes the following cell categories:

**Combinational Cells**
- Inverters (INVX1, INVX2, INVX4, INVX6)
- Buffers (BUFX1, BUFX2, BUFX4)
- CLKBUF1
- CLKBUF2
- CLKBUF3
- AND2X1
- OR (2X1, 2X2)
- NAND (2X1, 2X2, 2X3)
- NAND (3X1, 3X2)
- NOR (2X1, 2X2, 2X3)
- NOR (3X1, 3X2)
- MUX2X1
- OAI21X1
- OAI22X1
- AOI21X1
- AOI22X1
- XOR2X1
- XNOR2X1

**Sequential Cells**
- Positive-edge-triggered D Flip-Flop (DFFPOSX1)
- Negative-edge-triggered D Flip-Flop (DFFNEGX1)
- Set/Reset D Flip-Flop (DFFSR)

**Arithmetic Cells**
- Full Adder (FAX1)
- Half Adder (HAX1)

## Configuration

The characterization parameters are defined in:

`charlib_projects/my_std_cells/config/custom_45nm_config.yaml`

The configuration specifies:
- Supply and ground voltages.
- Logic threshold levels.
- Input transition times.
- Output capacitive loads.
- Simulator settings.
- Cell-specific characterization definitions.

## Results

The characterization outputs are stored in:

`charlib_projects/my_std_cells/results/`

The primary output is:

`custom_45.lib`

This Liberty file contains the characterized timing and power information for successfully characterized standard cells.

Execution logs and additional reports are maintained alongside the generated library for traceability and debugging.

Only successfully characterized cells should be considered validated library entries.

## Known Limitations

Some sequential and complex combinational cells may require additional characterization and debugging due to simulation convergence, timing-boundary detection and metastability-related issues.

Characterization status is documented separately, and incomplete cells should not be treated as fully characterized.

## Role in the Overall DTCO Flow

This CharLib stage connects the transistor-level device models and circuit simulations to standard-cell timing and power characterization.

The overall project flow is:

```text
DEVSIM Device Simulation
          |
          v
BSIM4 Model Extraction
          |
          v
ngspice Circuit Validation
          |
          v
CharLib Standard Cell Characterization
          |
          v
Liberty (.lib) Generation
          |
          v
Digital Synthesis and Physical Design
```

The generated Liberty library is intended for integration into the subsequent OpenROAD-based digital implementation flow.

## Project Objective

The long-term objective is to establish a reproducible, simulation-driven 45nm DTCO research platform that connects device-level characteristics, compact modeling, circuit-level validation and standard-cell performance characterization.
