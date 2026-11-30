# Fixed-parameter Hartree–Fock kinetic-energy counterexample

[Read the complete manuscript (PDF).](Hartree_Fock_explicit_counterexample.pdf) Part I supplies the explicit potential and its certificate. Part II reproduces the [v3 supporting proof](../Hartree_Fock_kinetic_counterexample_proof.pdf); the older statement that no tuple was fixed applies only to v3.

For two electrons in three dimensions with standard unit Coulomb repulsion, define

```text
g(y) = 1 + 2^(-256) exp(-2^95 |y|^2) cos(2^560 y_1)
v(y) = 2^191 |y|^2 + Δg(y)/(2 g(y))
```

The manuscript proves `T_HF - T_exact > 2^498` for this confining local potential, minimizing Hartree–Fock over all normalized single determinants of complex spin orbitals. The potential is **not** of finite positive-nucleus Coulomb form, and the extreme scale is not a claim of experimental realizability. The manuscript is not peer reviewed or formalized in Lean.

## Reproduce

From this directory, with Python 3 (standard library only):

```sh
sha256sum -c SHA256SUMS.txt
python3 verify_hf_explicit_counterexample.py --json /tmp/hf-explicit-certificate.json
cmp certificate.json /tmp/hf-explicit-certificate.json
python3 verify_laguerre_independently.py
```

The main verifier checks 24 exact arithmetic statements. The independent check evaluates the finite coefficients using the closed-form Laguerre coefficients instead of the main verifier's recurrence, and compares the full fractions. The continuum conclusion also relies on the mathematical proofs of the spectral tail, analytic remainder, and global minimization and amplification estimates in the manuscript. These scripts do not verify those proofs in a proof assistant.

To rebuild Part I and the Part II divider, run `pdflatex -halt-on-error explicit_certificate.tex` twice. The complete manuscript appends the v3 PDF from the repository root. Part I notes the v3 cross-reference correction at equation (2.49).
