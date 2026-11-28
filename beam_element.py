"""
beam_element.py

Local stiffness matrix for a 2D EulerBernoulli beam element
(axial + bending, no shear deformation).

Each element has 2 nodes. Each node has 3 degrees of freedom (DOF):
    u     axial displacement   (along the element's  axis)
    v     transverse displacement (perpendicular to the axis)
    theta rotation about the out-of-plane axis

Local DOF ordering for the element:
    [u1, v1, theta1, u2, v2, theta2]

This is the LOCAL matrix so it assumes the element lies along the local
x-axis. Rotation into global coordinates comes next

Units  SI
"""

import numpy as np


def beam_stiffness_local(E, A, I, L):
    """
    Return the 6x6 local stiffness matrix of a 2D beam element.

    Parameters
    ----------
    E : float   Youngs modulus                     [Pa]
    A : float   cross sectional area               [m^2]
    I : float   second moment of area (bending)    [m^4]
    L : float   element length                     [m]

    Returns
    -------
    k : (6, 6) ndarray
    """

    if L <= 0:
        raise ValueError("Element length L must be positive.")

    # Axial stiffness (a bar element)
    ax = E * A / L

    # Bending terms (standard Euler Bernoulli cubic-Hermite result)
    b1 = 12.0 * E * I / L**3
    b2 = 6.0 * E * I / L**2
    b3 = 4.0 * E * I / L
    b4 = 2.0 * E * I / L

    k = np.array([
        [ ax,   0,   0, -ax,   0,   0],
        [  0,  b1,  b2,   0, -b1,  b2],
        [  0,  b2,  b3,   0, -b2,  b4],
        [-ax,   0,   0,  ax,   0,   0],
        [  0, -b1, -b2,   0,  b1, -b2],
        [  0,  b2,  b4,   0, -b2,  b3],
    ], dtype=float)

    return k