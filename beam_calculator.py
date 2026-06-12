import numpy as np
import matplotlib.pyplot as plt
# INPUT SECTION
L = float(input("Enter beam length (m): "))
n = int(input("Enter number of point loads: "))

point_loads = []
for i in range(n):
    P = float(input(f"Enter magnitude of load {i+1} (kN): "))
    a = float(input(f"Enter position of load {i+1} from left (m): "))
    point_loads.append((P, a))
# UDL INPUT
udl = []
use_udl = input("Is there a UDL? (yes/no): ").lower()

if use_udl == "yes":
    n_udl = int(input("How many UDL regions? "))

    for i in range(n_udl):
        print(f"\nUDL {i+1}:")
        start = float(input("Start position (m): "))
        end = float(input("End position (m): "))
        w = float(input("Intensity (kN/m): "))
        udl.append((start, end, w))
# REACTION CALCULATION
total_point_load = sum(P for P, a in point_loads)

total_udl_load = 0
moment_about_A = 0

for start, end, w in udl:
    length = end - start
    load = w * length
    total_udl_load += load

    centroid = (start + end) / 2
    moment_about_A += load * centroid

for P, a in point_loads:
    moment_about_A += P * a

RB = moment_about_A / L
RA = total_point_load + total_udl_load - RB
# SFD & BMD
x = np.linspace(0, L, 500)

V = np.zeros_like(x)
M = np.zeros_like(x)
# Shear Force Calculation
for i in range(len(x)):
    xi = x[i]
    shear = RA

    for P, a in point_loads:
        if xi >= a:
            shear -= P

    for start, end, w in udl:
        if xi > start:
            effective_end = min(xi, end)
            if effective_end > start:
                shear -= w * (effective_end - start)

    V[i] = shear
# Bending Moment Calculation
for i in range(1, len(x)):
    dx = x[i] - x[i - 1]
    M[i] = M[i - 1] + V[i - 1] * dx

# RESULTS
print("\n===== RESULTS =====")
print(f"Reaction at A (RA): {RA:.2f} kN")
print(f"Reaction at B (RB): {RB:.2f} kN")
print(f"Maximum Bending Moment: {max(M):.2f} kN·m")
# IMPORTANT LOCATIONS FOR ANNOTATION

important_points = []

# Point Loads
for load, pos in point_loads:
    important_points.append(("PL", pos))

# Uniformly Distributed Loads

for w, start, end in udl:
    important_points.append(("UDL Start", start))
    important_points.append(("UDL End", end))

# Remove duplicates and sort
important_points = sorted(
    list(set(important_points)),
    key=lambda item: item[1]
)
# PLOTTING
plt.figure(figsize=(14, 6))
# SHEAR FORCE DIAGRAM
plt.subplot(1, 2, 1)
plt.plot(x, V, label="Shear Force")
plt.axhline(0, color='black')
# Max / Min Shear Force
V_max_idx = np.argmax(V)
V_min_idx = np.argmin(V)

plt.scatter(x[V_max_idx], V[V_max_idx], color='red', zorder=5)
plt.scatter(x[V_min_idx], V[V_min_idx], color='red', zorder=5)

plt.annotate(f"({x[V_max_idx]:.2f}, {V[V_max_idx]:.2f})",
             (x[V_max_idx], V[V_max_idx]),
             xytext=(10,5), textcoords="offset points")

plt.annotate(f"({x[V_min_idx]:.2f}, {V[V_min_idx]:.2f})",
             (x[V_min_idx], V[V_min_idx]),
             xytext=(5,-12), textcoords="offset points")

# Zero crossings (Shear)
V_zero_idx = np.where(np.diff(np.sign(V)))[0]

for i in V_zero_idx:
    x0 = x[i]
    plt.scatter(x0, 0, color='green')
    plt.axvline(x0, linestyle='--', alpha=0.4)
    # =====================================
# ANNOTATE POINT LOADS & UDL LOCATIONS
# =====================================

for _, xp in important_points:

    idx = np.argmin(np.abs(x - xp))

    plt.scatter(x[idx], V[idx], color='magenta', s=40, zorder=5)

    plt.annotate(
        f"({x[idx]:.2f}, {V[idx]:.2f})",
        (x[idx], V[idx]),
        xytext=(5, 5),
        textcoords="offset points",
        fontsize=8
    )

plt.title("Shear Force Diagram")
plt.xlabel("Length (m)")
plt.ylabel("Shear Force (kN)")
plt.grid()

# BENDING MOMENT DIAGRAM
plt.subplot(1, 2, 2)
plt.plot(x, M, label="Bending Moment")
plt.axhline(0, color='black')
# Max / Min Moment
M_max_idx = np.argmax(M)

plt.scatter(x[M_max_idx], M[M_max_idx], color='red', zorder=5)

plt.annotate(f"Max({x[M_max_idx]:.2f}, {M[M_max_idx]:.2f})",
             (x[M_max_idx], M[M_max_idx]),
             xytext=(10, 8), textcoords="offset points")

# Zero crossings (Moment)
M_zero_idx = np.where(np.diff(np.sign(M)))[0]

for i in M_zero_idx:
    x0 = x[i]
    plt.scatter(x0, 0, color='green')
    plt.axvline(x0, linestyle='--', alpha=0.4)
    # =====================================
# ANNOTATE POINT LOADS & UDL LOCATIONS
for _, xp in important_points:

    idx = np.argmin(np.abs(x - xp))

    plt.scatter(x[idx], M[idx], color='magenta', s=40, zorder=5)

    plt.annotate(
        f"({x[idx]:.2f}, {M[idx]:.2f})",
        (x[idx], M[idx]),
        xytext=(1,1),
        textcoords="offset points",
        fontsize=8
    )

plt.title("Bending Moment Diagram")
plt.xlabel("Length (m)")
plt.ylabel("Moment (kN·m)")
plt.grid()

plt.tight_layout()
plt.savefig("SFD_BMD.png", dpi=300)

# LOAD DIAGRAM
plt.figure(figsize=(12, 5))

# beam line
plt.hlines(0, 0, L, colors='black', linewidth=3)
# SMART POSITION MARKING
positions = set()

# supports
positions.add(round(0, 2))
positions.add(round(L, 2))

# point loads
for P, a in point_loads:
    positions.add(round(a, 2))

# UDL boundaries
for start, end, w in udl:
    positions.add(round(start, 2))
    positions.add(round(end, 2))

# sort positions
positions = sorted(positions)

# plot only these positions
for pos in positions:
    plt.vlines(pos, -0.05, 0.05, colors='black', linewidth=1)
    plt.text(pos, -0.15, f"{pos}", ha='center', fontsize=10)

# REACTION FORCES 
plt.annotate(
    "",
    xy=(0, 0),        # tip on beam
    xytext=(0, 0.9),  # start in air
    arrowprops=dict(arrowstyle="<-", color='green', lw=2)
)
plt.text(0, 1.0, f"RA = {RA:.2f} kN", ha='center', color='green')

# RB at B (right support)
plt.annotate(
    "",
    xy=(L, 0),
    xytext=(L, 0.9),
    arrowprops=dict(arrowstyle="<-", color='green', lw=2)
)
plt.text(L, 1.0, f"RB = {RB:.2f} kN", ha='center', color='green')

# POINT LOADS

for P, a in point_loads:
    plt.annotate(
        "",
        xy=(a, 0),
        xytext=(a, 0.8),
        arrowprops=dict(arrowstyle="->", color='red', lw=2)
    )

    plt.text(a, 0.9, f"{P} kN", ha='center')

# UDL REGIONS
for start, end, w in udl:

    plt.hlines(0.3, start, end, colors='blue', linewidth=4)

    x_udl = np.linspace(start, end, 6)

    for x0 in x_udl:
        plt.annotate(
            "",
            xy=(x0, 0),
            xytext=(x0, 0.3),
            arrowprops=dict(arrowstyle="->", color='blue', lw=1.5)
        )

    plt.text((start + end)/2, 0.4,
             f"{w} kN/m",
             ha='center',
             color='blue')

# TITLE
plt.text(L/2, -0.6,
         "LOAD DISTRIBUTION DIAGRAM",
         ha='center',
         fontsize=14,
         fontweight='bold')

plt.ylim(-1, 1.2)
plt.axis('off')
plt.tight_layout()
plt.savefig("Load distribution.png", dpi=300)

plt.show()