"""
test_cantilever.py

This checks one beam element, fixed at node 1, loaded at node 2.
Compare the FEA tip displacement with the textbook cantilever formulas.

    tip load P (transverse):  delta = P L^3 / (3 E I)
                              theta = P L^2 / (2 E I)
    tip load F (axial):       u     = F L / (E A)

"""

import numpy as np
from beam_element import beam_stiffness_local

# ----------  setup (lets say rectangular bar, SI units) ----------
E = 200e9            # Pa
b, h = 0.05, 0.10    # m, cross-section width and height
A = b * h            # m^2
I = b * h**3 / 12    # m^4 (bending about the axis perpendicular to the page)
L = 1.0              # m
P = 1000.0           # N, transverse tip load
F = 1000.0           # N, axial tip load

# ---------- Builds the element and applying boundary conditions ----------
k = beam_stiffness_local(E, A, I, L)

# DOF indices: [u1, v1, th1, u2, v2, th2] = [0, 1, 2, 3, 4, 5]
fixed = [0, 1, 2]    # node 1 is clamped
free = [3, 4, 5]     # node 2 is free

# Elimination method: keep only the rows/columns of the free DOFs
k_ff = k[np.ix_(free, free)]


def solve_tip(force_vector_free):
    """Solve K_ff * d = f for the free DOFs [u2, v2, th2]."""
    return np.linalg.solve(k_ff, force_vector_free)


# -------- Test 1: transverse tip load ----------
f_trans = np.array([0.0, P, 0.0])
u2, v2, th2 = solve_tip(f_trans)

delta_exact = P * L**3 / (3 * E * I)
theta_exact = P * L**2 / (2 * E * I)

print("Transverse tip load")
print(f"  tip deflection  FEA = {v2:.6e} m   exact = {delta_exact:.6e} m")
print(f"  tip rotation    FEA = {th2:.6e} rad exact = {theta_exact:.6e} rad")

assert np.isclose(v2, delta_exact, rtol=1e-10), "Tip deflection does not match PL^3/3EI"
assert np.isclose(th2, theta_exact, rtol=1e-10), "Tip rotation does not match PL^2/2EI"

# ---------- Test 2: axial tip load ----------
f_axial = np.array([F, 0.0, 0.0])
u2, v2, th2 = solve_tip(f_axial)
u_exact = F * L / (E * A)

print("Axial tip load")
print(f"  tip extension   FEA = {u2:.6e} m   exact = {u_exact:.6e} m")
assert np.isclose(u2, u_exact, rtol=1e-10), "Axial extension does not match FL/EA"

# ---------- Test 3: properties every stiffness matrix should have ----------
# Symmetric
assert np.allclose(k, k.T), "Stiffness matrix is not symmetric"

# Unconstrained element has exactly 3 rigid-body modes (2 translations + 1 rotation),
# so the full 6x6 matrix should have 3 (near-)zero eigenvalues.
eigvals = np.linalg.eigvalsh(k)
n_zero = np.sum(np.abs(eigvals) < 1e-8 * np.max(np.abs(eigvals)))
print(f"Zero eigenvalues (rigid-body modes): {n_zero} (expected 3)")
assert n_zero == 3, "Expected 3 rigid-body modes"

print("\nAll  checks passed.")