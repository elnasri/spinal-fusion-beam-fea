# spinal-fusion-beam-fea

A 2D beam-chain finite element model of a fused spine, built in Python.
Planned extensions: a simple neural network surrogate and an uncertainty and sensitivity
analysis of bone stiffness.

**Status:** Phase 1 in progress. 

## Motivation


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

