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

# Transfer characteristics [Id vs Vg]
import devsim as ds
import matplotlib.pyplot as plt
import csv
import numpy as np


# Store sweep data
vg_values = []
id_values = []

def capture_currents(device):    
    vg = ds.get_parameter(device=device, name=GetContactBiasName("gate"))
#    id_current = ds.get_contact_current(
    electron_current = ds.get_contact_current(
        device=device,
        contact="drain",
        equation="ElectronContinuityEquation"
    )
    hole_current = ds.get_contact_current(
        device=device,
        contact="drain",
        equation="HoleContinuityEquation"
    )
    total_current = electron_current + hole_current
    

    vg_values.append(vg)
#    id_values.append(id_current)
    id_values.append(total_current)

    # Optional: Also print it
    print(f"Vg = {vg:.3f} V, Id = {total_current:.3e} A")

#Sweep Vg from 0 to 1.2 V


set_parameter(device=device, name=GetContactBiasName("drain"), value = -0.05)
#set_parameter(device=device, name=GetContactBiasName("gate"), value = -4.5)

#rampbias(device, "drain", -0.05, 0.05, 0.001, 100, 1e-10, 1e30, capture_currents)
rampbias(device, "gate", -1, 0.01, 0.001, 100, 1e-10, 1e30, capture_currents)
rampbias(device, "gate", 1, 0.01, 0.001, 100, 1e-10, 1e30, capture_currents)

print("Vg values:", vg_values)
print("Id values:", id_values)

# Save to CSV
with open("vg_id_data.csv", mode="w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(["Vg", "Id"])  # Header
    for vg, id_val in zip(vg_values, id_values):
        writer.writerow([vg, id_val])

print("Data saved to vg_id_data.csv")

# -----------------------
# Plot Id vs Vg
# -----------------------

plt.plot(vg_values, id_values, marker='o')
plt.xlabel("Gate Voltage (V)")
plt.ylabel("Drain Current (A/cm)")
plt.title("Id vs Vg")
plt.grid(True)
x_ticks = np.arange(min(vg_values), max(vg_values) + 0.5, 0.5)
plt.xticks(x_ticks)
plt.savefig("transfer_characteristic_linear1.png", dpi=75)  # Save plot if needed
plt.close()


write_devices(file="gmsh_mos2d_dd.dat", type="tecplot")


