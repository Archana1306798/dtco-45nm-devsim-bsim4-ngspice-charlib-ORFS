### Delta Threshold Voltage (ΔVTH) Extraction

The threshold voltage variation (ΔVTH) is evaluated using the simulation data generated during the ETA0 extraction experiment.

The CSV data generated from the ETA0 simulation is reused as the input to the `deltavth_nmos.py` Python script to calculate the corresponding threshold voltage variation.

No separate DEVSIM simulation or duplicate CSV dataset is maintained for this extraction.

**Files and dependencies:**
- `deltavth_nmos.py` – Python script for ΔVTH calculation.
- Input CSV – Reused from the ETA0 extraction experiment.

**Note:** The input CSV is shared with the ETA0 experiment and is not duplicated in the ΔVTH directory.
