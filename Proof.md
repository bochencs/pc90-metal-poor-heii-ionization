# The optimal left-rectangle bound for Markarian 1434

**Result.** For the grids admitted by PC-000090 the minimum upper-supply score is **−3405 mdex**. Among grids with that score the minimum rectangle count is **1,251**. If only energy bins are counted, the minimum is **406**. The last two statements concern computational cost, not additional official scoring criteria.

## 1. The cell functional

Use numerical energies in keV, $a=0.049$, $b=10$, and $K=10^{-12.68}/(1.602176634\times10^{-9})$. For an index cell $[l,h]$ put

$$
f(E)=\begin{cases}E^{-h}&E<1,\\ E^{-l}&E\ge1,\end{cases}
\qquad D(l,h)=\frac{1-0.5^{2-l}}{2-l}+\frac{10^{2-h}-1}{2-h}.
$$

The change of exponent follows from the sign of $\log E$. The function $f$ is the pointwise maximum of the photon shapes. The two pieces of $D$ use the pointwise minimum of the energy-flux shapes. Thus $D$ is positive, and a cell containing $[l,h]$ has no smaller photon heights or tail and no larger normalization lower bound. This inclusion property applies to **any** fixed energy partition.

The cell's exact-arithmetic upper supply is $K(I+\mathcal E)/D$, where

$$I=\int_a^\infty f(E)\,dE=\frac{a^{1-h}-1}{h-1}+\frac{1}{l-1},\qquad
\mathcal E=\sum_i\left[(E_{i+1}-E_i)f(E_i)-\int_{E_i}^{E_{i+1}} f(E)\,dE\right].$$

Only $[a,b]$ contributes quadrature error: the tail $b^{1-l}/(l-1)$ is included analytically. The checker rounds the cap and its logarithm outward, so every lower bound on this ideal functional also constrains the checker. Its objective is the ceiling of 1,000 times the base-ten logarithm of the largest supply cap.

## 2. A partition-independent quadrature penalty

Put $g=-f'$ away from the break. It is positive and decreasing on each side and jumps **down** from $h$ to $l$ at one. The spectrum is continuous there, so no atom enters the integral. On any bin $[u,v]$, including a bin straddling one,

$$
\mathcal E_i=\int_{u<t<w<v}g(t)\,dt\,dw
\ge \int_{u<t<w<v}\sqrt{g(t)g(w)}\,dt\,dw
=\frac{d_i^2}{2},\qquad d_i=\int_u^v\sqrt g\,dE.
$$

If there are at most $N$ bins, Cauchy–Schwarz yields

$$
\mathcal E\ge\frac{L^2}{2N},\qquad L=\sum_i d_i=
\frac{2\sqrt h}{h-1}(a^{(1-h)/2}-1)+
\frac{2\sqrt l}{l-1}(1-b^{(1-l)/2}). \tag{1}
$$

In particular one can take just the endpoint spectrum $l=h=1.7$. Its length coordinate is affine in $E^{-0.35}$, explaining the grid transform. A stronger obstruction uses the minimum tick width: the final cell contains $[1.699,1.700]$. With $N=512$, (1) gives a supply cap **greater than 0.00039283848**, whereas $10^{-3.406}<0.000392645$. Rounding the log up cannot yield −3406 or less. This argument already proves the global score floor, independently of the refinements below.

## 3. Attainment

For $N=417$ round the following to the nearest integer energy tick, for $i=0,\ldots,N$:

$$
\left[(1-i/N)\,49000^{-7/20}+(i/N)\,10000000^{-7/20}\right]^{-20/7}.
$$

The integer arrays, rather than this design rule, are the actual certificate. With index ticks $(1550,1682,1698,1700)$, the following are outward upper bounds on the cell caps:

| Index cell | Upper supply, photons cm⁻² s⁻¹ |
|---|---:|
| 1.550–1.682 | 0.000389411930 |
| 1.682–1.698 | 0.000392764858 |
| 1.698–1.700 | 0.000393547631 |

All three caps are below $0.000393550075 < 10^{-3.405}$. The official directed calculation attains −3405. Its physical conclusion uses the **tick-rounded** supply, not the smaller unquantized cap. With the registered line yield and wavelength,

$$
D_{\min}=\frac{10^{-15.15}(4.686\times10^{-5})}{0.23(6.62607015\times10^{-27})(29979245800)}
\ge 0.000726102138.
$$

Subtracting the reported supply $0.000393550076$ leaves at least $0.000332552062$ photons cm⁻² s⁻¹ in the common source-rate units $Q/(4\pi D_L^2)$. The photon envelope extends to infinity and starts below the redshifted threshold throughout the frozen range. This is a conditional failure of the single steady source model, not an inference about other spectra, epochs or sources.

## 4. Sharper quadrature lemma for the cost optimum

Only here restrict $1.698\le l<h\le1.700$ and $L<10$, the latter checked directly for each use. Change variables to $s(E)=\int_a^E\sqrt g\,dE$. On a smooth piece with exponent $p$ define

$$
H=-\frac{d\log\sqrt g}{ds}=\frac{p+1}{2\sqrt p} E^{(p-1)/2},\qquad
\frac{dH}{ds}=\frac{p^2-1}{4p}E^{p-1}.
$$

Here $0<H<3$, $0<H'<2$, and the change in $H$ at one is below $0.001$ in magnitude since $|(d/dp)((p+1)/(2\sqrt p))|<1/4$. Also

$$\int_0^L H\,ds\ge\frac{1+1.698}{2}\log(b/a)>6.5,$$

using $b/a>2^7$ and $\ln 2>2\sum_{j=0}^2 3^{-(2j+1)}/(2j+1)$. These estimates involve only the smooth parts. The downward jump of $\sqrt g$ increases the following ratio, so can be dropped.

Let $H_i$ be the infimum on bin $i$. In length coordinates $s<t$ the triangular error integrand becomes $\sqrt{g(E(s))/g(E(t))}\ge \exp(H_i(t-s))\ge1+H_i(t-s)$. Integrating gives

$$\mathcal E\ge\tfrac12\sum d_i^2+\tfrac16\sum H_i d_i^3.$$

Pad with zero lengths to $N$ if needed and set $m=L/N$, $\delta_i=d_i-m$, $S=\sum d_i^2$. If $S\ge0.21$, then $\mathcal E\ge0.105$. Otherwise $\sum H_i d_i\ge6.5-2S-0.001L$ by the derivative and jump estimates. Use $d_i^3\ge m^2d_i+2md_i\delta_i$ and complete the square in $\delta_i$:

$$
\begin{aligned}
\mathcal E&\ge\frac{L^2}{2N}+\frac{m^2}{6}\sum H_i d_i
 +\sum_i\left(\frac{\delta_i^2}{2}+\frac{mH_i d_i\delta_i}{3}\right)\\
&\ge\frac{L^2}{2N}+\frac{m^2}{6}\left(\sum H_i d_i-\tfrac13\sum H_i^2d_i^2\right).
\end{aligned}
$$

The parenthesis exceeds $6.5-5(0.21)-0.01=5.44$. Consequently the uniform bound used below is

$$\mathcal E\ge\min\left\{0.105,\frac{L^2}{2N}+\frac{5.4}{6}\left(\frac{L}{N}\right)^2\right\}. \tag{2}$$

## 5. Minimum grid sizes

Each row gives a subcell that forces a cap above $10^{-3.405}<0.000393550076$ at the indicated maximum number of energy bins. The last column rounds **down** for display. Inclusion extends each exclusion to every cell containing that subcell.

| Subcell (index ticks) | $N$ | Bound | Supply exceeds |
|---|---:|---|---:|
| 1550–1687 | 512 | (1) | 0.0003942594 |
| 1686–1700 | 512 | (1) | 0.0003940093 |
| 1550–1686 | 416 | (1) | 0.0003937601 |
| 1685–1699 | 416 | (1) | 0.0003935934 |
| 1698–1700 | 416 | (2) | 0.0003935507 |
| 1699–1700 | 405 | (2) | 0.0003935508 |

* With two index cells the split is either at least 1687 or at most 1686. The first two rows rule out both, and also rule out a single cell.
* With three cells and at most 416 bins, the first split must be at most 1685 and the second at least 1699 by rows three and five. The middle cell then contains 1685–1699, contradicting row four.
* Every final cell contains 1699–1700. The last row requires at least 406 bins, attained by the separate `min-energy` certificate. Four or more cells therefore cost at least $4\cdot406=1624$ rectangles. Three require at least $3\cdot417=1251$, attained by `submission`.

## 6. Exact numerical comparisons

`verify_optimality.py` takes a decimal proposal $k/S$ for a positive rational power $x^{p/q}$, $q>0$. Writing $x^p=A/B$, it requires $k^q B\le AS^q\le(k+1)^qB$. The integer inequalities certify both endpoints. All subsequent bounds use rational endpoints, including the two tick thresholds, with positive denominators. This avoids numerical logarithms in the proof. Only approximate console diagnostics use binary floats.

The definitions and frozen inputs come from the local PC-000090 `instruction.md`, “Flux and shortfall” and “Certificate and scoring”, with `tests/verifier/check.py` and `tests/verifier/records.json` fixing the rounding and baseline. The registered −2420 mdex reference is band-limited; the bound here uses the whole stipulated continuum.
