# LibreCell Layout Generation – Custom 45 nm Technology

## 1. Overview

This directory documents the standard-cell layout generation stage of the custom 45 nm DTCO project using LibreCell (`lclayout`).

The calibrated BSIM4 transistor models, transistor-level standard-cell designs, and technology-specific layout information form the foundation for generating physical layouts of the standard-cell library.

Using LibreCell, physical layouts were generated for all 35 standard cells in the custom 45 nm standard-cell library.

The generated layouts were exported in GDSII (`.gds`) and OASIS (`.oas`) formats for subsequent physical-design integration and post-layout analysis.

## 2. Technology Details

| Parameter | Value |
|---|---|
| Technology node | 45 nm |
| Channel length | 45 nm |
| Supply voltage | 1.0 V |
| Standard-cell library | Custom 45 nm |
| Layout-generation tool | LibreCell (`lclayout`) |
| Number of standard cells | 35 |
| Layout output formats | GDSII and OASIS |

## 3. Layout Generation

LibreCell (`lclayout`) was used to generate physical layouts for the custom 45 nm standard-cell library.

The layout-generation process uses the available circuit and technology information to create physical representations of the standard cells.

The generated layouts include the standard-cell structures required for subsequent physical-design integration.

## 4. Standard-Cell Library

Physical layouts were generated for all 35 cells in the custom standard-cell library.

The library includes combinational and sequential standard cells, including:

- Inverters
- Buffers
- NAND gates
- NOR gates
- AND gates
- OR gates
- Multiplexers
- Flip-flops
- Other supported logic cells

The complete cell list is maintained in the corresponding standard-cell library documentation.

## 5. Layout Output Formats

The generated physical layouts are exported in two formats:

### GDSII (`.gds`)

GDSII is used as the physical layout exchange format for IC design and physical verification workflows.

### OASIS (`.oas`)

OASIS is a more compact layout database format that can be used as an alternative to GDSII.

Both formats were generated for the standard-cell layouts.

## 6. Repository Organization

This directory contains the layout-generation documentation, selected source/configuration files, and representative layout examples.

The complete set of generated GDSII and OASIS files for all 35 standard cells is maintained separately and is not duplicated in this repository.

Selected examples are provided to demonstrate the layout-generation process and output structure.

## 7. Physical Design Integration

The generated standard-cell layouts form the physical implementation basis for the custom 45 nm standard-cell library.

They are intended for integration with the corresponding technology and cell abstracts used by the OpenROAD physical-design flow.

The overall integration involves:

- Standard-cell physical layouts
- Technology LEF
- Standard-cell macro LEF
- Liberty timing and power models
- Cell connectivity information

## 8. DTCO Workflow Integration

LibreCell layout generation is part of the physical-design preparation stage of the custom 45 nm DTCO flow.

The overall workflow is:

1. Device simulation and parameter extraction using DEVSIM.
2. Compact model development using BSIM4.
3. Circuit-level validation using ngspice.
4. Standard-cell characterization using CharLib.
5. Standard-cell physical layout generation using LibreCell (`lclayout`).
6. Physical-design integration and RTL-to-GDSII implementation using OpenROAD.

## 9. Tools Used

- LibreCell (`lclayout`) – Standard-cell layout generation
- ngspice – Circuit-level simulation
- BSIM4 – Compact transistor modelling
- CharLib – Standard-cell characterization
- OpenROAD – Physical-design implementation

## 10. Project Status

Physical layouts in GDSII and OASIS formats have been generated for all 35 standard cells using LibreCell (`lclayout`).

## 11. Physical Verification Using KLayout

The physical layouts generated using LibreCell (`lclayout`) were verified using KLayout.

Both Design Rule Checking (DRC) and Layout Versus Schematic (LVS) were performed on the complete set of 35 standard cells.

All 35 cells successfully passed both DRC and LVS verification.

The verification results, supporting rule files, reports and selected screenshots are documented in:

`verification/klayout/`

The complete GDSII and OASIS files are maintained separately and are not duplicated in this repository.

Selected layout examples and supporting documentation are maintained in this repository. The complete generated layout set is maintained separately.
