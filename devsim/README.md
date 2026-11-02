# DEVSIM – 45 nm MOSFET Device Simulation

## 1. Overview

This directory contains the DEVSIM-based device simulation work for a custom 45 nm MOSFET technology development project.

The objective is to simulate NMOS and PMOS device characteristics, investigate device behavior under different bias conditions, and extract electrical parameters for developing corresponding BSIM4 compact models.

The device simulation workflow uses DEVSIM for semiconductor device simulation and Gmsh for 2D geometry and mesh generation.

## 2. Project Objectives

- Develop 2D NMOS and PMOS device structures.
- Generate device geometries and meshes using Gmsh.
- Simulate MOSFET transfer and output characteristics.
- Investigate carrier density, current density and electrostatic potential distributions.
- Study the influence of drain and body bias on device characteristics.
- Perform capacitance simulations.
- Extract electrical parameters required for BSIM4 compact model development.

## 3. Technology and Device Specifications

| Parameter | Value |
|---|---:|
| Target technology | 45 nm |
| Gate length | 4.5 × 10⁻⁶ cm |
| Device width | 9.0 × 10⁻⁶ cm |
| Gate oxide thickness | 0.045 × 10⁻⁶ cm |
| Device types | NMOS and PMOS |
| Device simulation | DEVSIM |
| Geometry and mesh generation | Gmsh |

The device geometry, doping profiles and simulation conditions are defined in the corresponding Python and Gmsh files.

## 4. Directory Organization

```text
devsim/
│
├── nmosfet/
│   ├── geometry/
│   ├── transfer_char/
│   ├── output_char/
│   ├── density_current/
│   ├── biasing/
│   └── capacitance/
│
├── pmosfet/
│   ├── geometry/
│   ├── transfer_char/
│   ├── output_char/
│   ├── density_current/
│   ├── biasing/
│   └── capacitance/
│
└── README.md
```

## 5. Device Simulation Studies

### 5.1 Geometry and Mesh Generation

Two-dimensional MOSFET geometries are created using Gmsh.

Python scripts are used to generate and process the device geometry and mesh for subsequent DEVSIM simulations.

### 5.2 Transfer Characteristics

Transfer characteristics (ID–VG) are simulated to investigate the relationship between gate voltage and drain current.

These simulations provide data for threshold voltage, subthreshold behavior and other device parameter investigations.

### 5.3 Output Characteristics

Output characteristics (ID–VD) are simulated at different gate-bias conditions.

The results are used to investigate drain-current behavior, output resistance and short-channel effects.

### 5.4 Carrier Density and Current Distribution

Carrier density and current distributions are investigated to understand the internal behavior of the MOSFET under different operating conditions.

### 5.5 Biasing Studies

Drain-bias and body-bias investigations are performed to study the influence of terminal voltages on device characteristics and extracted parameters.

### 5.6 Capacitance Simulations

Capacitance simulations include intrinsic and junction capacitance studies.

These results support the investigation of MOSFET terminal capacitances and their relevance to compact model development.

## 6. BSIM4 Parameter Extraction

Electrical characteristics obtained from DEVSIM simulations are used for BSIM4 parameter extraction and fitting.

The parameter investigations include:

- Threshold voltage (VTH0)
- Subthreshold swing factor (NFACTOR)
- Drain-induced barrier lowering (ETA0)
- Sheet resistance (RSH)
- Drain/source resistance (RDSW)
- Gate-bias-dependent resistance parameters (PRWG and PRWB)
- Channel-length modulation (PCLM)
- Drain-induced barrier lowering parameters (PDIBLC)
- Output resistance parameters (DROUT)
- Carrier saturation velocity (VSAT)

NMOS and PMOS parameters are investigated separately.

## 7. BSIM4 Compact Model Development

The extracted parameters are used to develop custom BSIM4 model cards for NMOS and PMOS devices.

The resulting model cards are maintained separately in the `bsim4/` directory of the project repository.

The model cards are subsequently used for SPICE simulation and standard-cell characterization.

## 8. Tools and Software

- DEVSIM – Semiconductor device simulation
- Gmsh – Geometry and mesh generation
- Python – Simulation automation, data processing and parameter extraction
- ngspice – Compact model and circuit simulation

## 9. Project Workflow

```text
Gmsh Geometry and Mesh Generation
              |
              v
       DEVSIM Device Simulation
              |
              v
 Transfer and Output Characteristics
              |
              v
   Electrical Parameter Extraction
              |
              v
       BSIM4 Model Development
              |
              v
        ngspice Validation
              |
              v
   Standard-Cell Characterization
```

## 10. Reproducibility

The Python scripts and Gmsh geometry files are organized by device type and simulation study.

Simulation results, plots and extracted data are maintained separately where appropriate.

Execution instructions, dependencies and simulation conditions will be documented alongside the corresponding experiments as the project is organized.

---

**Project:** Custom 45 nm DTCO Research  
**Device Simulation:** DEVSIM  
**Compact Model:** BSIM4  
**Circuit Simulation:** ngspice
