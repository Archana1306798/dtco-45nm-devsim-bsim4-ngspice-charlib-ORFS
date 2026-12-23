# KLayout Physical Verification – Custom 45 nm Standard-Cell Library

## 1. Overview

This directory documents the physical verification of the custom 45 nm standard-cell layouts generated using LibreCell (`lclayout`).

KLayout was used to perform Design Rule Checking (DRC) and Layout Versus Schematic (LVS) verification.

All 35 standard-cell layouts in the custom library have successfully passed both DRC and LVS verification.

## 2. Verification Tool

| Parameter | Description |
|---|---|
| Verification tool | KLayout |
| Layout-generation tool | LibreCell (`lclayout`) |
| Technology | Custom 45 nm |
| Number of standard cells | 35 |
| Verification checks | DRC and LVS |
| Layout formats | GDSII and OASIS |

## 3. Design Rule Checking (DRC)

DRC was performed using the custom 45 nm technology design rules implemented in KLayout.

The purpose of DRC is to check the generated layouts against the defined physical design constraints.

The verification covers the applicable layout rules defined in the custom technology rule deck.

**Result:** All 35 standard-cell layouts passed DRC.

## 4. Layout Versus Schematic (LVS)

LVS was performed to verify the correspondence between the physical layouts and their reference circuit netlists.

The purpose of LVS is to check that the layout connectivity and device-level structure correspond to the intended circuit implementation.

**Result:** All 35 standard-cell layouts passed LVS.

## 5. Verification Results

The verification summary is maintained in:

`summary/verification_summary.csv`

The summary records the DRC and LVS status for each standard cell.

| Verification | Result |
|---|---|
| Total standard cells | 35 |
| DRC clean | 35 |
| LVS clean | 35 |
| DRC failures | 0 |
| LVS failures | 0 |

## 6. Repository Organization

- `drc/` – DRC rule files and documentation.
- `lvs/` – LVS scripts, configuration and supporting reference files.
- `reports/` – DRC and LVS verification reports.
- `summary/` – Consolidated verification results for all 35 cells.
- `screenshots/` – Selected KLayout verification screenshots.

The complete GDSII and OASIS layout files are maintained separately and are not duplicated in this repository.

## 7. Integration with the DTCO Flow

Physical verification is an important step between standard-cell layout generation and physical-design integration.

The verification flow is:

1. Generate standard-cell layouts using LibreCell (`lclayout`).
2. Perform DRC using KLayout.
3. Perform LVS using KLayout.
4. Record the verification results.
5. Integrate the verified layouts with the corresponding technology LEF, macro LEF and Liberty files.
6. Proceed with physical implementation using OpenROAD.

## 8. Project Status

All 35 standard-cell layouts generated for the custom 45 nm technology have passed DRC and LVS verification using KLayout.

The verification summary and selected supporting evidence are maintained in this repository.
