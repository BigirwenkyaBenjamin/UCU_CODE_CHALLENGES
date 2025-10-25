# PC Build Validator - Beginner OOP Version

# ----- CLASS DEFINITIONS -----
import sys
sys.stdin = open("input.txt", "r")


class Component:
    """A simple class to represent a computer component"""
    def __init__(self, cid, ctype, performance, cost, spec1, spec2):
        self.id = cid
        self.type = ctype
        self.performance = int(performance)
        self.cost = int(cost)
        self.spec1 = spec1
        self.spec2 = spec2


class PCBuild:
    """A class to represent and validate a full PC build"""
    def __init__(self, kit_id, cpu, mobo, gpu, ram, psu, budget):
        self.kit_id = kit_id
        self.cpu = cpu
        self.mobo = mobo
        self.gpu = gpu
        self.ram = ram
        self.psu = psu
        self.budget = budget

    def total_cost(self):
        """Add up the cost of all parts"""
        return (self.cpu.cost + self.mobo.cost +
                self.gpu.cost + self.ram.cost + self.psu.cost)

    def total_score(self):
        """Add up the performance scores"""
        return (self.cpu.performance + self.mobo.performance +
                self.gpu.performance + self.ram.performance + self.psu.performance)

    def is_compatible(self):
        """Check the 3 rules of compatibility"""

        # Rule 1: CPU and Motherboard socket must match
        socket_match = (self.cpu.spec1 == self.mobo.spec1)

        # Rule 2: RAM and Motherboard RAM type must match
        ram_match = (self.ram.spec1 == self.mobo.spec2)

        # Rule 3: PSU wattage must be enough for CPU + GPU + 50
        psu_wattage = int(self.psu.spec1)
        cpu_tdp = int(self.cpu.spec2)
        gpu_tdp = int(self.gpu.spec2)
        power_ok = psu_wattage >= (cpu_tdp + gpu_tdp + 50)

        return socket_match and ram_match and power_ok

    def is_under_budget(self):
        """Check if total cost is within the budget"""
        return self.total_cost() <= self.budget


# ----- MAIN PROGRAM -----

# Read input
budget = int(input())
num_components = int(input())

# Dictionary for quick lookups
inventory = {}

# Read all components
for i in range(num_components):
    data = input().split()
    cid, ctype, performance, cost, spec1, spec2 = data
    component = Component(cid, ctype, performance, cost, spec1, spec2)
    inventory[cid] = component

num_kits = int(input())

# Track best result
best_score = 0
best_build = "NONE"

for k in range(num_kits):
    parts = input().split()
    kit_id = parts[0]
    cpu_id, mobo_id, gpu_id, ram_id, psu_id = parts[1:]

    # Make sure all parts exist
    if (cpu_id not in inventory or mobo_id not in inventory or
        gpu_id not in inventory or ram_id not in inventory or psu_id not in inventory):
        continue  # skip if missing

    # Create a build object
    build = PCBuild(
        kit_id,
        inventory[cpu_id],
        inventory[mobo_id],
        inventory[gpu_id],
        inventory[ram_id],
        inventory[psu_id],
        budget
    )

    # Validate build
    if build.is_under_budget() and build.is_compatible():
        score = build.total_score()
        if score > best_score:
            best_score = score
            best_build = kit_id

# Output results
print("Maximum Score:", best_score)
print("Best Build:", best_build)
