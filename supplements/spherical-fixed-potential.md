# A rotationally invariant fixed-parameter Hartree–Fock counterexample

The [fixed-parameter Cartesian example](../explicit-counterexample/) also has a radial counterpart at the same parameters. In atomic units set
```math
g(y)=1+2^{-256}\exp(-2^{95}|y|^2)\cos(2^{560}|y|),\qquad
v(y)=2^{191}|y|^2+\frac{\Delta g(y)}{2g(y)}.
```
For two electrons with ordinary Coulomb repulsion, the exact ground state and global spinor Hartree–Fock occupied projector are unique (up to phase for the exact state). The HF minimizer is closed-shell and rotationally invariant, and the kinetic difference satisfies $T_{\mathrm{HF}}-T_\mathrm{exact}>2^{498}$. This remains an analytic confining potential, not a nuclear Coulomb potential.

## Transfer of the fixed certificate

Use the same auxiliary parameters $\lambda=2^{-48}$, $k=2^{512}$ and Gaussian $b(x)=e^{-|x|^2/2}$ as in the [fixed Cartesian proof](../explicit-counterexample/explicit_certificate.tex). Replace the multiplier by $f_k(x)=1+k^{-1/2}b(x)\cos(k|x|)$. It is analytic at the origin: the radial cosine has an entire power series in $|x|^2$. The derivative-based correction is smooth and rapidly decaying at infinity at each fixed $k$, and $f_k$ is uniformly bounded away from zero. The form, norm and density comparisons in the [ground-state transform](../transform.tex) use only the multiplier's uniform proximity to one and the inherited reference gap. They are unchanged. The density seed, its Gaussian envelope and the exact arithmetic certificate are also unchanged.

The new integration-by-parts identity is for the weighted reference density $h=b^2 n$, where $r=|x|$ and $e_r=x/r$:
```math
\nabla\cdot(e_r\sin(2kr))=2k\cos(2kr)+(2/r)\sin(2kr).
```
The vector field is smooth at the origin, since $\sin(2kr)/r$ has an even power series. A large-radius smooth cutoff justifies the identity on $h\in W^{1,1}$. Marginal Cauchy–Schwarz for any normalized two-electron state gives $\|\nabla n\|_1\le 4\sqrt T$, and Hardy on each electron coordinate gives $\int n/r\le 4\sqrt T$. The reference kinetic energies satisfy $T\le4$; hence $\|\nabla h\|_1\le16$ and $\int h/r\le8$. Therefore $|\int h\cos(2kr)|\le16/k$, and the error in replacing $\tfrac12\int h\sin^2(kr)$ by $\tfrac14\int h$ is at most $4/k$.

In the local gradient bound, $\partial_1 b$ is replaced by $e_r\cdot\nabla b$ and $|\nabla r|=1$ off a null set. The remaining slow and cross terms obey the same bounds as in the Cartesian proof. The resulting normalized remainder for either state is bounded by
```math
\tfrac12\|n_{j,k}-n_j\|_1+27k^{-1/2}+20/k+8/k^2 .
```
The Cartesian comparison had $18/k$ instead of $20/k$. With the original density estimates the new bounds are at most $405 k^{-1/4}$ for HF and $120 k^{-1/4}$ for the exact state. Both are below the common $1000k^{-1/4}$ used to fix the strict gap. The same dilation and exact arithmetic therefore retain the stated physical parameters and kinetic bound.

For an explicit formula, with $a=2^{95}$ and $B=2^{560}$, the Laplacian of $e^{-ar^2}\cos(Br)$ is
```math
e^{-ar^2}\big[(4a^2r^2-6a-B^2)\cos(Br)+(4aBr-2B/r)\sin(Br)\big],
```
with limiting value $-6a-3B^2$ at zero. The Hamiltonian is invariant under the full orthogonal group. Uniqueness of the occupied projector makes it invariant under these spatial symmetries.
