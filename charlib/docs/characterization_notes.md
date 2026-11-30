# 45nm Standard Cell Characterization – Technical Notes

## 1. Objective

This document records the characterization methodology, simulation conditions, configuration decisions, experimental observations and issues encountered during the characterization of a custom 45nm standard-cell library using CharLib and ngspice.

The objective is to generate timing and power characterization data in Liberty format using custom BSIM4 transistor models extracted from DEVSIM simulations.

---

## 2. Technology and Simulation Environment

| Parameter | Value |
|---|---|
| Technology node | 45 nm |
| Channel length (L) | 45 nm |
| Supply voltage (VDD) | 1.0 V |
| Ground voltage (VSS) | 0 V |
| NMOS model | Custom BSIM4 |
| PMOS model | Custom BSIM4 |
| Characterization tool | CharLib |
| Circuit simulator | ngspice |
| Operating system | Ubuntu 22.04.5 LTS |
| Python version | 3.12 (CharLib environment) |
| Output format | Liberty (.lib) |

### Simulation Backend

The CharLib characterization environment was configured to use ngspice.

A locally built ngspice 47 shared library was integrated with the Python environment for simulator compatibility.

---

## 3. Characterization Configuration

The primary configuration file is:

`charlib_projects/my_std_cells/custom_45nm_config.yaml`

The following parameters were configured:

| Parameter | Configuration |
|---|---|
| VDD | 1.0 V |
| VSS | 0 V |
| Logic low threshold | 0.3 |
| Logic high threshold | 0.7 |
| Data slew values | 0.05, 0.10, 0.20 |
| Output load values | 0.01, 0.03, 0.05 |
| Simulator | ngspice |

*Note: Slew and load values are configuration values used in the relevant characterization experiments. Refer to the YAML file for the exact units, additional settings and cell-specific configurations.*

---

## 4. Standard Cell Characterization

The library contains combinational, sequential and arithmetic standard cells.

### 4.1 Combinational Cells

The following cells were included in the characterization setup:

- INVX1
- BUF2X
- BUF4X
- AND2X1
- OR2X1
- NAND2X1
- NAND3X1
- MUX2X1
- OAI21X1
- OAI22X1

### 4.2 Sequential Cells

The sequential characterization setup includes:

- DFFPOSX1 – Positive-edge-triggered D Flip-Flop
- DFFNEGX1 – Negative-edge-triggered D Flip-Flop
- DFFSR – Set/Reset D Flip-Flop

### 4.3 Arithmetic Cells

- FAX1 – Full Adder

---

## 5. Characterization Methodology

The following procedure was used:

1. Prepare transistor-level SPICE netlists for individual standard cells.
2. Include the extracted BSIM4 NMOS and PMOS model cards.
3. Configure supply voltages, logic thresholds, input slews and output loads.
4. Configure CharLib to use the ngspice backend.
5. Execute characterization for the selected standard cells.
6. Extract timing and power information from transient simulations.
7. Generate Liberty-format characterization data.
8. Review simulation logs and troubleshoot unsuccessful characterization runs.

---

## 6. Experimental Observations and Configuration Decisions

### 6.1 Characterization Thresholds

Logic thresholds were configured as:

- Low threshold: 0.3
- High threshold: 0.7

These values represent normalized voltage thresholds relative to the configured supply voltage.

### 6.2 Input Slew and Output Load

Initial characterization experiments were performed using different input slew and output load combinations.

The following configuration was found useful during NAND2X1 characterization:

- Data slew: 0.05, 0.10, 0.20
- Output load: 0.01, 0.03, 0.05

These values were retained for subsequent experiments where appropriate.

### 6.3 Supply Voltage Configuration

The supply voltage was configured as 1.0 V.

For sequential-cell characterization, the VNW parameter was also adjusted from its default 3.3 V to 1.0 V to maintain consistency with the intended supply conditions.

---

## 7. Issues Encountered During Characterization

Several issues were encountered during the characterization process.

### 7.1 Timing Boundary Detection

Some cells encountered errors related to timing-boundary detection, including:

- Out-of-interval errors.
- Empty boundary point arrays.
- IndexError during timing extraction.

These errors indicate that the simulator did not always produce waveforms satisfying the expected timing-boundary conditions.

### 7.2 Sequential Cell Metastability

DFFSR characterization encountered metastability-related errors during certain simulation conditions.

The characterization process also encountered boundary-point detection problems.

### 7.3 DFFNEGX1 Characterization

DFFNEGX1 characterization encountered an IndexError during execution.

The issue requires further investigation of the netlist, internal inversion logic, clock polarity and timing-boundary conditions.

### 7.4 Simulator Convergence

Some simulations produced ngspice convergence warnings, including dynamic gmin stepping.

These warnings were monitored while debugging the affected cells.

### 7.5 Complex Combinational Cells

Certain complex combinational cells, including NAND3X1, MUX2X1, OAI21X1 and OAI22X1, required additional investigation when characterization did not complete successfully.

---

## 8. Characterization Results and Status

The generated Liberty file is:

`custom_45.lib`

The characterization status should be maintained based on the actual execution results.

| Cell | Status | Remarks |
|---|---|---|
| AND2X1 | Completed | Liberty characterization generated |
| INVX1 | To be verified | Check final characterization output |
| OR2X1 | To be verified | Check final characterization output |
| NAND2X1 | Completed | Characterization successful |
| NAND3X1 | To be verified | Additional investigation |
| MUX2X1 | To be verified | Additional investigation |
| OAI21X1 | To be verified | Additional investigation |
| OAI22X1 | To be verified | Additional investigation |
| DFFPOSX1 | Completed | Characterization successful |
| DFFNEGX1 | Pending | IndexError encountered |
| DFFSR | Incomplete | Metastability/boundary detection issue |
| FAX1 | To be verified | Check final characterization output |

**Note:** Update this table whenever a cell is successfully characterized or re-characterized. A cell should only be marked Completed after verifying its generated Liberty entry and characterization data.

---

## 9. Generated Outputs

The primary characterization output is:

`custom_45.lib`

Additional outputs may include:

- Characterization execution logs.
- Simulator debugging logs.
- Intermediate simulation results.
- Cell-specific characterization reports.

These files are maintained in the results directory.

---

## 10. Future Work

The following activities are planned:

1. Complete characterization of all combinational standard cells.
2. Resolve DFFNEGX1 timing-boundary detection issues.
3. Investigate metastability-related issues in DFFSR.
4. Validate timing and power tables for all successfully characterized cells.
5. Generate a consolidated Liberty library.
6. Validate Liberty compatibility with downstream digital implementation tools.
7. Integrate the characterized standard-cell library into the OpenROAD flow.
8. Study the relationship between BSIM4 transistor parameters and standard-cell timing and power.

---

## 11. Research Significance

This characterization stage establishes the connection between transistor-level compact models and standard-cell-level timing and power performance.

The generated Liberty data provides an important foundation for Design Technology Co-Optimization (DTCO) research.

Future work will focus on developing an automated, simulation-driven DTCO research framework capable of evaluating how transistor-level parameter variations influence circuit and standard-cell performance.
