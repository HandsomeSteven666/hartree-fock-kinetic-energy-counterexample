# Hartree–Fock kinetic-energy counterexamples

[Citable preprint on Zenodo (DOI: 10.5281/zenodo.24720823)](https://doi.org/10.5281/zenodo.24720823)

## Preprint

**Xiuzhi Yang**, *Hartree–Fock Kinetic Energy Can Exceed the Exact Value for Three Clamped Coulomb Nuclei* (December 2026).

[PDF](hf-three-clamped-coulomb-nuclei.pdf) · [LaTeX source](hf-three-clamped-coulomb-nuclei-source.zip) · [Companion materials](hf-three-clamped-coulomb-nuclei-support.zip)

The preprint gives a continuum existence theorem for three positive integer point charges and a symmetry-preserving global Hartree–Fock minimum. It does not certify a numerical geometry. ChatGPT assisted with the derivations; the manuscript has not been peer reviewed.

## Results and scope

Analytical results for two electrons in the continuum with standard electron–electron Coulomb repulsion.

| Result | Status and scope |
| --- | --- |
| [Pure nuclear Coulomb counterexample](nuclear-coulomb/) | Analytic existence theorem for three positive integer nuclei, with a unique symmetry-preserving global spinor HF minimizer. |
| [Distinct unit-charge extension](physical-candidates/) | Appendix A of the candidate report: analytic existence via splitting into closely spaced unit nuclei, preserving the global closed-shell minimum. |
| [Ordinary H₂ at large separation](supplements/h2-dissociation-ghf.md) | Analytic global spinor HF reversal for all sufficiently large separations. Its HF minimizers break spin symmetry, outside the symmetry-preserving conjecture. |
| [Fixed explicit confining potential](explicit-counterexample/) | Analytic fixed-parameter example preserving the Hamiltonian's symmetries, with rational certificate. |
| [Rotationally invariant confining potential](supplements/spherical-fixed-potential.md) | Radial analytic example at the same certified parameters, with full rotational symmetry. |
| [He/H and Li/He finite-basis results](physical-candidates/) | Numerical leads only. Neither continuum kinetic errors nor global HF minimality are certified at the tabulated geometries. |
| [Criteria for certifying a named geometry](supplements/continuum-certification.md) | Sufficient continuum energy and residual tests; not yet evaluated for the named candidates. |

The pure-nuclear and confining examples use clamped nuclei or an imposed external potential as specified, without a claim of equilibrium, experiment or peer review. For scope, see the original [Crisostomo–Levy–Burke paper](https://dft.uci.edu/pubs/CLB22.pdf).

[Earlier confining-potential existence construction (v3, 30 November 2026)](Hartree_Fock_kinetic_counterexample_proof.pdf).

## Source and verification

- `paper.tex` is the LaTeX entry point. `global_hf.tex`, `seed.tex` and `transform.tex` contain the proof components, and `adversarial_audit.tex` contains the manuscript's audit appendix.
- `verify_algebra.py` runs the selected exact checks and writes `verification_results.json`. `build.py` compiles the manuscript and appends a page summarizing these checks.
- `SHA256SUMS.txt` records the artifacts in this snapshot. Check it against the committed files before rebuilding; different LaTeX or PDF tooling may generate different PDF bytes.

Run from the repository root:

```sh
sha256sum -c SHA256SUMS.txt
python -m pip install sympy reportlab pypdf
python verify_algebra.py
python build.py
```

The final command also requires `pdflatex` and the LaTeX packages used in `paper.tex` (including Latin Modern, AMS packages, mathtools and hyperref).

## Background

- S. Crisostomo, M. Levy and K. Burke, [Can the Hartree–Fock kinetic energy exceed the exact kinetic energy?](https://doi.org/10.1063/5.0105684), *J. Chem. Phys.* **157**, 154106 (2022).
- S. Crisostomo et al., [Seven useful questions in density functional theory](https://doi.org/10.1007/s11005-023-01665-z), *Lett. Math. Phys.* **113**, 42 (2023).

When referencing this version, cite the manuscript title, version and immutable Git commit.

