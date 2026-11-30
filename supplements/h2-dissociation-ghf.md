# Hartree–Fock kinetic-energy reversal in dissociating hydrogen

A continuum note on the global spinor Hartree–Fock problem. This result uses a different variational mechanism from the symmetry-preserving three-center construction in this repository.

## Statement

Let $E(R)$ and $E_{\mathrm{GHF}}(R)$ be the exact and global spinor Hartree–Fock ground energies of the nonrelativistic clamped-nuclei hydrogen molecule, both including proton repulsion. For every sufficiently large proton separation $R$, every minimizing determinant satisfies
```math
T_{\mathrm{GHF}}(R)-T_\mathrm{exact}(R)=5C_6R^{-6}+O(R^{-7})>0,
\qquad C_6>0.
```
Here $C_6$ is the exact hydrogen dispersion coefficient in Hartree atomic units. The error bound is uniform over all minimizing determinants at each $R$. The GHF minimizers necessarily break spin-rotation symmetry, so this result does not contradict the symmetry-preserving formulation in [Crisostomo, Levy and Burke (2022)](https://dft.uci.edu/pubs/CLB22.pdf). It gives no certified numerical value of the threshold separation.

## 1. Projection and atomic/coercive gap

In atomic units write
H_R = Σ_i [−Δ_i/2−1/|x_i−A|−1/|x_i−B|] + 1/|x_1−x_2| + 1/R,
with |A−B|=R. Use normalized translates φ_A,φ_B of the hydrogen 1s orbital cut off by a radial smooth cutoff equal to one through R/16 and zero outside R/8. Supports are disjoint. Since the uncut orbital is π^−1/2 exp(−r), normalization error and ||(h_A+1/2)φ_A||₂, and likewise for B, are ≤Ce^−cR by the elementary cutoff commutator, with constants independent of large R. Spin basis fixed. Let K be the four-dimensional one-electron span of φ_A and φ_B each with both spins. Let P be the projection onto the four-dimensional neutral subspace K_A∧K_B, and Q=1−P. There exists g>0 such that as a form Q(H_R+1)Q≥gQ for all large R.

Detailed justification of the last assertion: use a real square partition j_A²+j_B²+j_0²=1, with j_A=1 on the ball of radius R/8, supported within radius R/3, j_B the analogous translate, and j_0 supported at distance at least R/8 from both nuclei. These can be made smooth by sine/cosine square partitions on the disjoint balls with derivatives O(R^−1). Localize both electronic coordinates independently by J_ab(x₁,x₂)=j_a(x₁)j_b(x₂), with IMS form error ≤C/R². Work with the full tensor product on individual labeled pieces; antisymmetry is needed only to identify orthogonality to P. On AB and BA pieces, other-center attractions are O(1/R), repulsion may be discarded, and h_A(1)+h_B(2)+1≥(3/8)(1−P^raw_AB) by the exact hydrogen one-atom spectral gap. For Q vectors, overlaps onto raw tensor atomic 1s products after localization are exponentially small: the localized j_A times uncut 1s differs in L² from φ_A by O(e^−cR), and the neutral product overlap itself is zero because its antisymmetrization belongs to P. Same for BA. On AA and BB pieces the isolated H⁻ operator on the full distinguishable space has infimum strictly greater than −1; other-center attractions are O(1/R). To see the strict gap without numerical H⁻ data, h_A(1)+h_A(2)≥−1 with a scalar spatial product eigenspace and a 3/8 gap. A sequence tending to −1 for H⁻ must converge in spatial-ground projection norm, with the repulsion expectation tending to zero, contradicting its strictly positive expectation on the 1s product. More explicitly, bound the repulsion from below by the bounded positive multiplication min(1,1/r₁₂); expectations of that bounded operator converge after projecting to the fixed product spatial state, irrespective of the finite spin vector. On pieces containing label 0, that electron's attractions are uniformly O(1/R) and its kinetic is nonnegative; the other electron has atomic lower bound −1/2−O(1/R) or is also distant. Therefore a positive uniform gap survives summation and the IMS error. Adding 1/R does not weaken any of these lower bounds.

## 2. Exact neutral-shell cancellation

On AB write H_R+1 = (h_A(1)+1/2)+(h_B(2)+1/2)+W_AB with W_AB=1/R−1/|x₁−B|−1/|x₂−A|+1/|x₁−x₂|; on BA use its swapped version. Applying to a neutral vector p=PΨ gives (H_R+1)p = Ep+Wp, with ||Ep||≤Ce^−cR||p|| from the cutoff commutator. Wp is supported only on AB∪BA and ||Wp||≤C/R||p||. Importantly, Wp lies in the two-electron space $\bigwedge^2(K^\perp)$ (both electrons outside K). To see this, partially contract its AB component against any K vector in either coordinate. Wrong-center vectors give zero by disjoint support, wrong-spin terms give zero by spin. Same-center partial contraction in x₂ gives φ_A(x₁) times the average of W_AB against |φ_B(x₂)|². Newton's shell theorem for the normalized radial density gives precisely ∫|φ_B|²/|x₂−A|=1/R and ∫|φ_B|²/|x₂−x₁|=1/|x₁−B| whenever x₁ lies in A's support. They cancel the remaining terms. Contracting in x₁ is analogous; swapping for BA leaves the result unchanged. Thus this property is exact, not a formal multipole expansion or a small-exchange assumption. Also ⟨p,Wp⟩=0.

## 3. Quadratic determinant constraint yields the global exponential lower estimate

For any normalized determinant Ψ=u₁∧u₂ with orthonormal spinors, diagonalize the 2×2 compression of the one-particle projection onto K^⊥ on its occupied space by a unitary change of orbitals. Denote its eigenvalues λ₁,λ₂∈[0,1]. If P₂ projects onto $\bigwedge^2(K^\perp)$, then ||P₂Ψ||=√(λ₁λ₂)≤(λ₁+λ₂)/2, using the Gram determinant. Also λ₁+λ₂=⟨Ψ,N_{K^⊥}Ψ⟩≤2||QΨ||² because N_{K^⊥} annihilates P and has operator norm 2. So the double-excitation amplitude is quadratic in distance to the neutral space for every determinant, not just near an assumed HF solution.

Decompose Ψ=p+q. The form of H_R+1 is ≥g||q||²−Ce^−cR−2(C/R)||q||², using Step 2, ⟨p,Wp⟩=0, and |⟨q,Wp⟩|≤(C/R)||P₂Ψ||||p||. For large R this is ≥(g/2)||q||²−Ce^−cR. Choosing one occupied cutoff orbital on each proton gives the upper bound E_HF+1≤Ce^−cR by Step 2. Therefore E_HF(R)=−1+O(e^−cR) globally over all complex spinors, and every minimizing Ψ has ||QΨ||²=O(e^−cR). Existence for neutral Coulomb systems is [Lieb–Simon, DOI 10.1007/BF01609845](https://doi.org/10.1007/BF01609845), in the full spin-orbital formulation; equivalently use the standard HF compactness theorem in this class. A rank-two occupied projector invariant under global SU(2) has the restricted double-occupancy form |u⟩⟨u|⊗I₂, by the irreducibility of the two-dimensional spin factor. Its neutral projection squared is 2|⟨φ_A,u⟩|² |⟨φ_B,u⟩|²≤1/2, by Bessel and AM–GM. This contradicts the prior bound for all sufficiently large R, so the global HF minimizers here do break full spin rotation symmetry.


## 4. Kinetic identities and pointwise sign

For the exact ground-state attainment at large $R$, the HVZ ionization threshold is at least $-1/2-O(R^{-1})$: the one-electron two-proton ground energy has this lower bound by the one-coordinate version of the localization in §1 and the nonnegative proton constant can be kept. A neutral cutoff trial has energy $-1+O(e^{-cR})$, strictly below that threshold. The positive scalar spatial ground state is simple and exchange symmetric, and its lift with the spin singlet is the fermionic ground state.

For either variational class, scale the two electronic coordinates to a unit proton separation. Then $F(R)=R^2 E_a(R)$ is the infimum of the affine functions $T_{\rm unit}(\Psi)+R V_{\rm unit}(\Psi)$, over the class in question; $V_{\rm unit}$ includes proton repulsion. The form domains and the variational classes are preserved by scaling. Thus $F$ is finite, locally absolutely continuous and concave for $R>0$. The line of any minimizing state is an upper supporting line, with slope $s=V_{\rm unit}(\Psi)$. Its physical kinetic energy equals $(F(R)-R s)/R^2$. At differentiability this is $-E_a(R)-R E_a'(R)$, with no assumption of a differentiable minimizing branch.

For GHF we need not assume differentiability. Each supporting slope is between the right and left secant slopes at $R$ with step $h=e^{-cR/2}$, where $c$ is from the uniform exponential energy estimate. Because $F_{\rm GHF}(R)=-R^2+O(R^2e^{-cR})$, those two secants both equal $-2R+O(h+R^2e^{-cR}/h)$. The kinetic energy of every GHF minimizer is therefore $1+O(e^{-c'R})$ for some $c'>0$.

For the exact energy use [Anapolitanos, Lewin and Roth, equation (1.16) and Remark 7](https://arxiv.org/html/1902.06683#Thmremark7). Remark 7 explicitly extends the derivative expansion to physical spinful H₂, not just the generic spinless case. The authors use kinetic coefficient 1 instead of $1/2$; if $E_s$ is their energy, electronic scaling gives $E(R)=2E_s(2R)$, so $C_6$ here is their dispersion coefficient divided by 32. Their estimates give
```math
E(R)=-1-C_6R^{-6}+O(R^{-7}),\qquad E'(R)=6C_6R^{-7}+O(R^{-8}).
```
Consequently $T_\mathrm{exact}=1-5C_6R^{-6}+O(R^{-7})$, giving the stated pointwise strict inequality. We do not differentiate an energy remainder.

For an independent weaker consequence, the energy expansion alone suffices: put $\Delta=E_\mathrm{GHF}-E$ and integrate the almost-everywhere kinetic identity. For large $L$ this gives
```math
\int_L^{2L}(T_\mathrm{GHF}-T_\mathrm{exact})\,dR
= L\Delta(L)-2L\Delta(2L)
= \frac{31}{32}C_6 L^{-5}+o(L^{-5})>0.
```
This yields a positive-measure set in every sufficiently large interval $[L,2L]$ even without the derivative expansion.

## Scope

This note does not prove a symmetry-preserving counterexample in ordinary hydrogen, a reversal at equilibrium, an experimental observation, or a rigorous finite-separation numerical certificate. Numerical calculations are not a premise. The dispersion asymptotics for the exact problem are established prior work; the argument here uses a separate uniform continuum bound on the global GHF energy and converts it into the kinetic comparison.

