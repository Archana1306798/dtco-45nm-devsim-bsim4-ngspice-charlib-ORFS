# Copyright 2013 DEVSIM LLC
#
# SPDX-License-Identifier: Apache-2.0

from devsim.python_packages.simple_physics import (
    GetContactBiasName,
    SetOxideParameters,
    SetSiliconParameters,
    CreateSiliconPotentialOnly,
    CreateSiliconPotentialOnlyContact,
    CreateSiliconDriftDiffusion,
    CreateSiliconDriftDiffusionAtContact,
    CreateOxidePotentialOnly,
    CreateSiliconOxideInterface,
    PrintCurrents,
)
from devsim.python_packages.ramp import rampbias, printAllCurrents
from devsim import (
    element_from_edge_model,
    get_contact_list,
    get_region_list,
    node_model,
    set_node_values,
    set_parameter,
    solve,
    write_devices,
)
from devsim.python_packages.model_create import CreateSolution

device = "mos2d"

import gmsh_mos2d_create  # noqa
gmsh_mos2d_create.load(device=device, infile="gmsh_mos2d.msh")

set_parameter(name = "extended_solver", value=True)
set_parameter(name = "extended_model", value=True)
set_parameter(name = "extended_equation", value=True)

#device = "mos2d"
silicon_regions = ("gate", "bulk")
oxide_regions = ("oxide",)
regions = ("gate", "bulk", "oxide")
interfaces = ("bulk_oxide", "gate_oxide")

for i in regions:
    CreateSolution(device, i, "Potential")

for i in silicon_regions:
    SetSiliconParameters(device, i, 300)
    CreateSiliconPotentialOnly(device, i)

for i in oxide_regions:
    SetOxideParameters(device, i, 300)
    CreateOxidePotentialOnly(device, i, "log_damp")

## decreased permittivity####
#set_parameter(device=device, region="oxide", name="Permittivity", value=100 * 8.85e-14)
#############

### Set up contacts
contacts = get_contact_list(device=device)
for i in contacts:
    tmp = get_region_list(device=device, contact=i)
    r = tmp[0]
    print("%s %s" % (r, i))
    CreateSiliconPotentialOnlyContact(device, r, i)
    set_parameter(device=device, name=GetContactBiasName(i), value=0.0)

for i in interfaces:
    CreateSiliconOxideInterface(device, i)

solve(type="dc", absolute_error=1.0e-13, relative_error=1e-12, maximum_iterations=30)
solve(type="dc", absolute_error=1.0e-13, relative_error=1e-12, maximum_iterations=30)

write_devices(file="gmsh_mos2d_potentialonly", type="vtk")

for i in silicon_regions:
    CreateSolution(device, i, "Electrons")
    CreateSolution(device, i, "Holes")
    set_node_values(
        device=device, region=i, name="Electrons", init_from="IntrinsicElectrons"
    )
    set_node_values(device=device, region=i, name="Holes", init_from="IntrinsicHoles")
    CreateSiliconDriftDiffusion(device, i, "mu_n", "mu_p")

for c in contacts:
    tmp = get_region_list(device=device, contact=c)
    r = tmp[0]
    CreateSiliconDriftDiffusionAtContact(device, r, c)

solve(type="dc", absolute_error=1.0e30, relative_error=1e-5, maximum_iterations=30)

for r in silicon_regions:
    node_model(
        device=device, region=r, name="logElectrons", equation="log(Electrons)/log(10)"
    )


for r in silicon_regions:
    element_from_edge_model(edge_model="ElectricField", device=device, region=r)
    element_from_edge_model(edge_model="ElectronCurrent", device=device, region=r)
    element_from_edge_model(edge_model="HoleCurrent", device=device, region=r)
#
#rampbias(device, "gate", 0.5, 0.5, 0.001, 100, 1e-10, 1e30, printAllCurrents)
#rampbias(device, "drain",1.5 , 0.1, 0.001, 100, 1e-10, 1e30, printAllCurrents)
#
#write_devices(file="gmsh_mos2d_dd.dat", type="tecplot")

# Output characteristics [Id vs Vd]

import devsim as ds
import matplotlib.pyplot as plt
import csv
import numpy as np

vd_values = []
vg_values_list = []
id_values_list = []

# Gate voltage sweep range (change as needed)
vg_sweep_values = [-0.8, -0.6, -0.4, -0.2, 0.0]

def capture_output_characteristics(device, vg):
    local_vd_values = []
    local_id_values = []

    def capture_currents_vd(device):
        vd = ds.get_parameter(device=device, name=GetContactBiasName("drain"))
        electron_current = ds.get_contact_current(device=device, contact="drain", equation="ElectronContinuityEquation")
        hole_current = ds.get_contact_current(device=device, contact="drain", equation="HoleContinuityEquation")
        total_current = electron_current + hole_current

        local_vd_values.append(vd)
        local_id_values.append(total_current)

        # Optional: Print each data point
        print(f"Vg={vg:.1f} V, Vd={vd:.3f} V, Id={total_current:.3e} A")

    # Set gate voltage
    set_parameter(device=device, name=GetContactBiasName("drain"), value=0.0)
    set_parameter(device=device, name=GetContactBiasName("gate"), value=vg)
    
    # Sweep drain voltage for this gate voltage
    rampbias(device, "drain", -1.2, 0.02, 0.001, 100, 1e-10, 1e30, capture_currents_vd)

    # Store the data for this Vg
    vd_values.append(local_vd_values)
    id_values_list.append(local_id_values)
    vg_values_list.append(vg)

# Loop over each gate voltage
for vg in vg_sweep_values:
    capture_output_characteristics(device, vg)

# Save to CSV
# Save all Vg-Vd-Id data into one file

with open("output_characteristics_all.csv", mode='w', newline='') as file:
    writer = csv.writer(file)
    writer.writerow(["Vg (V)", "Vd (V)", "Id (A)"])  # CSV header
    
    for i, vg in enumerate(vg_values_list):
        for vd, id_val in zip(vd_values[i], id_values_list[i]):
            writer.writerow([vg, vd, id_val])

print("Saved all output characteristics to output_characteristics_all.csv")


# Plotting the output characteristic
import matplotlib.pyplot as plt

plt.figure(figsize=(8, 6))

for i, vg in enumerate(vg_values_list):
    plt.plot(vd_values[i], id_values_list[i], label=f"Vg = {vg} V")

plt.xlabel("Drain Voltage Vd (V)")
plt.ylabel("Drain Current Id (A/cm)")
plt.title("Output Characteristics of NMOSFET")
plt.legend()
plt.grid(True)
plt.savefig("output_characteristics.png", dpi=75)
plt.close()

write_devices(file="gmsh_mos2d_dd.dat", type="tecplot")


