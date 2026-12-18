# spinal-fusion-beam-fea

A 2D beam-chain finite element model of a fused spine, built in Python.
Planned extensions: a simple neural network surrogate and an uncertainty and sensitivity
analysis of bone stiffness.

**Status:** Phase 1 in progress. 

## Motivation

Spinal fusion surgery for scoliosis attaches a stiff titanium rod (E ≈ 110 GPa) to much more softer bone compared to titanium. A trabecular bone(soft bon) ranges from about 0.1 to 2 GPa, and cortical bone is around 15 to 20 GPa. After surgery and once the fusion heals, the metal rod and bone stretch and bend as one entity, and the stiffer rod takes most of the load(bending load). This leads to mainly two problems. 1) The underloaded bone can gradually weaken from stress shielding , while 2) adjacent vertebrae bone take on extra stress to make up for the motion the fused segment lost .

In this project, I try to look at how the load splits between the bone and the rod at a fused level and how much that load split changes with bone stiffness. However, bone stiffness varies across patients depending on their age, bone density, and conditions like osteoporosis(weak and brittle bones) , so running one simulation with a single stiffness value misses a lot of context and details. 

I model the spine as a chain of 2D beam elements with a slight sideways curve, placing two elements in parallel at the fused level for the bone and the rod.

The model itself is very simplified, with linear elastic material and basic geometry. I built it to work through the full pipeline of FEA, surrogate modeling, and uncertainty analysis, so of course not for clinical prediction.


## Plan

### Phase 1: Beam-chain FEA (current)
Compare a flexible (prefusion) spine chain with a fused one, where the fused level of the spine
are modeled as parallel bone and rod elements, and then check how load splits between
the two paths.

- [x] Local 6x6 Euler-Bernoulli beam stiffness matrix, tested against the
      cantilever benchmark
- [x] Rotate the local matrix into global coordinates
- [x] Assemble the global stiffness matrix from a list of elements
- [x] Boundary conditions and solve
- [x] Curved spine chain
- [ ] Fused segment (parallel bone and rod elements)
- [ ] Sanity check against a two-spring-in-parallel calculation

### Phase 2: Surrogate model (planned)
Small neural network trained on FEA results.

### Phase 3: Uncertainty analysis (planned)

## Model and assumptions

- 2d euler-bernoulli beam elements, 3 degrees of freedom per node
- linear elastic materials
- static loading
- simplified geometry 

## Verification

Single element, clamped at one end (`test_cantilever.py`):
- tip deflection matches PL^3/3EI
- tip rotation matches PL^2/2EI
- axial extension matches FL/EA
- matrix is symmetric and has exactly 3 rigid-body modes (zero eigenvalues)

## results


## limitations


## references

