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

# Id-Vg curve for multiple Vds

import devsim as ds
import matplotlib.pyplot as plt
import csv
import numpy as np

vg_values = []
vd_values_list = []
id_values_list = []

# Drain voltage sweep range
vd_sweep_values = [-0.05, -0.10, -0.15, -0.20, -0.25, -0.30, -0.35, -0.40, -0.45, -0.50, -0.60, -0.70, -0.80, -0.90, -1.00, -1.10, -1.20]

def capture_transfer_characteristics(device, vd):
    local_vg_values = []
    local_id_values = []

    def capture_currents_vg(device):
        vg = ds.get_parameter(device=device, name=GetContactBiasName("gate"))
        electron_current = ds.get_contact_current(device=device, contact="drain", equation="ElectronContinuityEquation")
        hole_current = ds.get_contact_current(device=device, contact="drain", equation="HoleContinuityEquation")
        total_current = electron_current + hole_current

        local_vg_values.append(vg)
        local_id_values.append(total_current)

        # Optional: Print each data point
        print(f"Vd={vd:.2f} V, Vg={vg:.3f} V, Id={total_current:.3e} A")

    # Set drain voltage
    set_parameter(device=device, name=GetContactBiasName("drain"), value=vd)
    set_parameter(device=device, name=GetContactBiasName("gate"), value=-0.2)

    # Initial solve before sweep
    solve(type="dc", absolute_error=1e-12, relative_error=1e-10, maximum_iterations=100)

    # Sweep gate voltage for this drain voltage
    #rampbias(device, "gate", -1.0, 0.02, 0.0001, 250, 1e-10, 1e-6, capture_currents_vg) 
    rampbias(device, "gate", 1.0, 0.05, 0.0001, 250, 1e-10, 1e-6, capture_currents_vg)


    # Store the data for this Vd
    vg_values.append(local_vg_values)
    id_values_list.append(local_id_values)
    vd_values_list.append(vd)

# Loop over each drain voltage
for vd in vd_sweep_values:
    capture_transfer_characteristics(device, vd)

# Save to CSV
with open ("transfer_characteristics_eta0_all.csv", mode="w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(["Vd", "Vg", "Id"]) #Header

    for i, vd in enumerate(vd_values_list):
        for vg, id_val in zip(vg_values[i], id_values_list[i]):
            writer.writerow([vd, vg, id_val])

print("Saved all transfer characteristics to transfer_characteristics_eta0_all.csv")

# Plotting the transfer characteristics
plt.figure(figsize=(8, 6))

for i, vd in enumerate(vd_values_list):
    plt.plot(vg_values[i], id_values_list[i], label=f"Vd = {vd} V")

plt.xlabel("Gate Voltage Vg (V)")
plt.ylabel("Drain Current Id (A/cm)")
plt.title("Transfer Characteristics of NMOS for ETA0")
plt.legend()
plt.grid(True)
plt.savefig("transfer_characteristics_eta0.png", dpi=75)
plt.close()

write_devices(file="gmsh_mos2d_dd.dat", type="tecplot")


    
