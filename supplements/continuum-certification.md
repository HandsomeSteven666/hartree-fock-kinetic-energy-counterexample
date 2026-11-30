# How to certify a named nuclear geometry in the continuum

Technical supplement, 30 November 2026. The criteria below are mathematical
sufficient conditions. **They have not been evaluated with rigorous continuum
enclosures for either named candidate.** In particular, the finite-basis He/H
and Li/He calculations in this repository are not promoted to certified
continuum or experimental counterexamples.

## Four energy enclosures suffice for the kinetic sign

Fix clamped nuclear positions $R$. At scale $s>0$, let $E_a(sR)$ be the
electronic ground energy in class $a$, either the full two-electron
antisymmetric space or all complex general-spinor Slater determinants.
Coulomb homogeneity and unitary coordinate dilation give
$$
F_a(s)=s^2 E_a(sR)=\inf_{\psi\in a,\,\|\psi\|=1}
  \big(\langle T\rangle_\psi+s\langle V_R\rangle_\psi\big).
$$
The choice to include the clamped nuclear–nuclear term throughout only adds a
term linear in $s$ to $F_a$, so it does not change the kinetic formula.
The trial classes are invariant under the dilation.

For any optimizer at $s=1$, its potential expectation $v_a$ is a supporting
slope of the concave $F_a$, and $T_a(1)=F_a(1)-v_a$. For $0<h<1$, comparing
the optimizer's line to the value function at $1\pm h$ gives
$$
\frac{F_a(1+h)-F_a(1)}h\le v_a\le
\frac{F_a(1)-F_a(1-h)}h.
$$
This holds for each optimizer separately, without uniqueness or differentiability.
Suppose $L_a(s)\le F_a(s)\le U_a(s)$ are *continuum* enclosures. Then
$$
T_{\rm HF}(1)-T_{\rm exact}(1)\ge
\frac{L_{\rm HF}(1-h)+L_{\rm exact}(1+h)
-(1-h)U_{\rm HF}(1)-(1+h)U_{\rm exact}(1)}{h}.
$$
A positive right side certifies reversal at the original geometry for every
pair of central optimizers, assuming both minima are attained. The two central
upper bounds are variational. The other two inputs are a lower bound for full
spinor HF at the compressed geometry and a lower bound for the full exact
problem at the expanded geometry. A finite-basis stationary energy supplies no
such lower bound. This test alone does not certify closed-shell symmetry or
uniqueness. Since the numerator is divided by $h$, the step and energy
precision must be chosen together.

## A sufficient global full-spinor HF lower bound

At the geometry where the HF lower enclosure is needed, let
$\Phi=\phi\uparrow\wedge\phi\downarrow$ be a normalized closed-shell reference
in the operator domain, let $e=\langle\Phi,H\Phi\rangle$, and let $Q_1,Q_2$
project onto its single and double excitation sectors. Write $r_j=Q_jH\Phi$.
For a normalized two-electron Slater determinant $\Psi$, write
$\Psi=a_0\Phi+q_1+q_2$ with $q_j=Q_j\Psi$. In occupied principal-angle
frames, with overlaps $c_i$ and complementary sines $s_i$, one has
$$
2|a_0|\|q_2\|=2c_1c_2s_1s_2
\le c_1^2s_2^2+c_2^2s_1^2=\|q_1\|^2.
$$
Thus the double residual costs at most $\|r_2\|\|q_1\|^2$ in a lower
estimate; the single residual costs at most $2\|r_1\|\|q_1\|$.

Let $h_0$ be the spatial one-electron Hamiltonian, $a=\langle\phi,h_0\phi\rangle$,
$b$ a lower form bound on the orthogonal complement of $\phi$, $d=\|(1-P_\phi)h_0\phi\|$,
and $J=\langle\Phi,W\Phi\rangle$ for the electron–electron repulsion $W$.
For the complement quadratic form, drop $W\ge0$ as a whole. The one-body
sum, shifted by $e=2a+J$, has sector diagonal lower bounds
$g_1=b-a-J$, $g_2=2(b-a)-J$. Its single-to-double off-diagonal block
has norm at most $\sqrt2 d$: projecting the action on each of the two
occupied slots contributes a wedge operator of norm at most $d$, and
Cauchy–Schwarz in the two slots gives the bound. The same conclusion holds
with a constant nuclear term included on both sides of the shift.

If the real symmetric matrix with diagonal $g_1-\|r_2\|,g_2$ and
off-diagonal $-\sqrt2d$ has smallest eigenvalue $\mu>0$, then for every
Slater determinant
$$
\langle\Psi,H\Psi\rangle\ge
e+\mu(\|q_1\|^2+\|q_2\|^2)-2\|r_1\|\|q_1\|
\ge e-\|r_1\|^2/\mu.
$$
Consequently $e-\|r_1\|^2/\mu\le E_{\rm HF}\le e$. If $r_1=0$,
the reference attains the minimum uniquely up to phase. Establishing this
last claim at the **central** geometry would certify global closed-shell
uniqueness there. Applying the lower bound at the compressed geometry
instead is enough for its contribution to the kinetic-sign test.

## A one-electron enclosure route for both lower bounds

Suppose the lowest two spatial one-electron spectral levels, counted with
multiplicity and with continuum thresholds included by min–max, have certified
lower bounds $L_1,L_2$, with $L_2>a$. The lowest orbital is simple. Its
squared component orthogonal to $\phi$ is at most
$(a-L_1)/(L_2-L_1)$, by decomposing the trial into the lowest orbital and its
orthogonal complement. The same number bounds the maximum squared overlap
with that orbital over all unit vectors in $\phi^\perp$. It follows that
$b\ge L_1+L_2-a$, which can be inserted above. The condition on $\mu$
is sufficient, not guaranteed by the one-body enclosure.

For the exact expanded system, repulsiveness $W\ge0$ and the spinful
noninteracting min–max principle give a second spectral level at least
$L_1+L_2$, adjusted by the same nuclear constant if included: there are
only two spin slots in the lowest spatial orbital. If a normalized
correlated trial has energy $e_*$ below this certified threshold $B$
and a rigorous continuum residual $\rho=\|(H-e_*)\Psi_*\|$, the
Temple bound $E_{\rm exact}\ge e_*-\rho^2/(B-e_*)$ supplies the other
lower enclosure. Multiply ordinary energy bounds by $s^2$ before
using them in the four-enclosure test.

The next numerical task is to obtain those certified spectral bounds and
continuum residual norms at the displaced geometries. Existing Gaussian
basis convergence is useful for picking a candidate and a step size, not
as a substitute for any of these enclosures.
