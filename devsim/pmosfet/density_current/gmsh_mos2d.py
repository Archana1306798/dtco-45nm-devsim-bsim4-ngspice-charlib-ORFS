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
    get_node_model_values,
    get_node_model_list,
    edge_average_model,
    get_node_model_values,
    get_edge_model_values,
    get_edge_model_list,
    get_equation_list,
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

import matplotlib.pyplot as plt
import numpy as np

for region in silicon_regions:
    x = get_node_model_values(device=device, region=region, name="x")
    y = get_node_model_values(device=device, region=region, name="y")

# Fields to visualize (Electrons, Holes, Donors, Acceptors)
fields = ("Electrons", "Holes", "Donors", "Acceptors")

for field in fields:
    if field in get_node_model_list(device=device, region=region):
        z = get_node_model_values(device=device, region=region, name=field)
        plt.figure()
        plt.tricontourf(x, y, z, levels=100)
        plt.title(f"{field} in region {region}")
        plt.colorbar(label=f"{field} (#/cm^3)")
        plt.xlabel("x (cm)")
        plt.ylabel("y (cm)")
        plt.axis("equal")
        plt.savefig(f"{field}_{region}.png")
        plt.close()
    
print("2D density plots saved for:", ", ".join(fields))

from PIL import Image
#img = Image.open("Electrons_bulk.png")
#img.show()

#img = Image.open("Holes_bulk.png")
#img.show()

#img = Image.open("Acceptors_bulk.png")
#img.show()

#img = Image.open("Donors_bulk.png")
#img.show()


for region in silicon_regions:
    edge_average_model(device=device, region=region, node_model="x", edge_model="xmid")
    edge_average_model(device=device, region=region, node_model="y", edge_model="ymid")

    xmid = get_edge_model_values(device=device, region=region, name="xmid")
    ymid = get_edge_model_values(device=device, region=region, name="ymid")

    current_fields = ("ElectronCurrent", "HoleCurrent")

    for field in current_fields:
        if field in get_edge_model_list(device=device, region=region):
            j = get_edge_model_values(device=device, region=region, name=field)
            plt.figure()
            plt.tricontourf(xmid, ymid, j, levels=50)
            plt.colorbar(label=f"{field} (A/cm^2)")
            plt.xlabel("x (cm)")
            plt.ylabel("y (cm)")
            plt.title(f"{field} in {region}")
            plt.savefig(f"{field.lower()}_{region}.png", dpi=75)
            plt.close()
        else:
            print(f"{field} not found in region {region}")

print("2D current plots saved for:", ", ".join(current_fields))

#img = Image.open("electroncurrent_gate.png")
#img.show()

#img = Image.open("holecurrent_bulk.png")
#img.show()

#img = Image.open("holecurrent_gate.png")
#img.show()

#img = Image.open("electroncurrent_bulk.png")
#img.show()

# Electrostatic Potential
values = get_node_model_values(device=device, region=region, name="Electrons")
x_vals = get_node_model_values(device=device, region=region, name="x")
y_vals = get_node_model_values(device=device, region=region, name="y")

potential = get_node_model_values(device=device, region=region, name="Potential")

plt.figure()
sc = plt.tricontourf(x_vals, y_vals, potential, levels=100)
plt.title("Electrostatic Potential in bulk")
plt.xlabel("x (cm)")
plt.ylabel("y (cm)")
plt.colorbar(sc, label="Potential (V)")
plt.gca().invert_yaxis()
plt.savefig("potential_plot.png", dpi=75)
plt.close()

print("2D potential plot saved for:", region)

print(get_region_list(device="mos2d"))
#print(get_element_node_list(device="mos2d", region="oxide"))
print("Available contacts:", contacts)
print(get_equation_list(device="mos2d", region="bulk"))

write_devices(file="gmsh_mos2d_dd.dat", type="tecplot")


