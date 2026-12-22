<!-- equations -->
The confined aquifer is homogeneous at the scale of the test. The pumping well fully penetrates it and withdraws at a constant positive rate. The matrix supplies the fracture system locally. Only the fracture system carries regional flow. This approximation requires a representative volume containing many fractures. A single dominant pathway needs a different geometry.

The transmissivity is

$$
T=Kb
$$

where $K$ is the effective hydraulic conductivity of the fracture network. The specific storages $S_{s,f}$ and $S_{s,m}$ have units of m$^{-1}$. Multiplication by saturated thickness $b$ gives the dimensionless storativities $S_{\rm fr}$ and $S_m$. With block radius or half-thickness $a$ and matrix conductivity $K_m$, define

$$
\tau=\frac{a^2 S_{s,m}}{K_m},\qquad z=\sqrt{p\tau}
$$

where $p$ is the Laplace variable in s$^{-1}$. The dimensionless fracture skin $s_f$ retards exchange at the interface. In the Moench convention

$$
s_f=K_m\delta/(K_{\rm skin}a)
$$

for skin thickness $\delta$ and layer conductivity $K_{\rm skin}$. Enter $s_f$ directly. A separate well skin $S_F$ acts at the screen.

For equivalent spheres let

$$
n=3,\qquad v=z\coth z-1
$$

For slabs let

$$
n=1,\qquad v=z\tanh z
$$

The mean matrix response relative to the fractures is

$$
H(p)=\frac{nv}{z^2(1+s_f v)}
$$



$$
\lambda^2=\frac{p}{T}\left[S_{\rm fr}+S_mH(p)\right]
$$

For a line source in an infinite aquifer

$$
\bar s(r,p)=QK_0(\lambda r)/(2\pi T p)
$$

Here $K_0$ and $K_1$ denote modified Bessel functions of the second kind. For a finite well, define

$$
A(r)=\frac{K_0(\lambda r)}{\lambda r_w K_1(\lambda r_w)}
$$



$$
W_p=A(r_w)+S_F
$$

For an observation well use

$$
G=A(r)
$$

For the pumping well use

$$
G=W_p
$$

The casing storage coefficient is

$$
C_w=\pi r_c^2
$$

and the step response is

$$
\bar s(p)=\frac{Q}{2\pi T p}\frac{G}{1+pC_w W_p/(2\pi T)}
$$

The app numerically inverts $\bar s$ and $p\bar s$ and multiplies the second result by time to obtain $d$. This avoids differentiation of sparsely sampled model curves. The guide examples also offer a finite logarithmic window to show how processing changes the visible minimum.

**What changes with the parameters?** Increasing $S_m$ increases the water available for release and, at fixed geometry and conductivity, lengthens the diffusion time. Decreasing $K_m$ or increasing fracture skin delays exchange. High resistance may separate two radial-flow intervals. In the limit of completely sealed blocks, the aquifer responds with fracture storage alone. A finite well can still delay the signal. As exchange becomes very fast the two stores act together. Several combinations of block size, conductivity and storage can yield the same $\tau$.

<!-- boundaries -->
**Inner boundary.** A pumping well with casing storage first releases water at approximately

$$
s=Qt/(\pi r_c^2)
$$

so

$$
d\approx s
$$

At the pumping well a steady skin alone adds

$$
Q S_F/(2\pi T)
$$

to drawdown. It leaves the derivative unchanged. With storage, the same resistance changes the timing of inflow and can also affect the observation well.

**Outer boundary.** The models allow one straight boundary in a half-plane. The pump lies a perpendicular distance $D$ from it. Add a mirror source of the same sign at a barrier, or of opposite sign at a specified-head boundary. For a point between the pump and boundary the image distance is

$$
2D-r
$$

It is

$$
2D+r
$$

on the opposite side and

$$
\sqrt{4D^2+r^2}
$$

along the boundary. The single-fracture model reflects the entire segment, including its orientation.

For the network, the image term enters the aquifer response at the observer and the pumping-well impedance before applying the casing water balance. The line-source image is exact under the stated assumptions. The finite-well implementation assumes the reflected head is nearly uniform across the screen and restricts $D$ to at least ten screen radii. This geometric precaution does not establish a numerical error bound.

**Check the plateau.** Long after the boundary is felt, the derivative tends to $2d_\infty$ at a barrier and to zero at a specified-head boundary. Applying the infinite-aquifer formula to the doubled plateau would halve the inferred transmissivity. Closely spaced regimes can conceal the unbounded plateau entirely.

<!-- guide -->
**How the guide was interpreted.** Figure 15 shows a 10 m aquifer, block dimension 0.5 m, fracture conductivity 0.01 m/s, fracture specific storage $10^{-6}$ m$^{-1}$ and an observation point 10 m from the pump. The pumping rate is 2 L/s. The screen and casing radii are 0.1 m. The plots use $T=0.1$ m²/s and $S_{\rm fr}=10^{-5}$. The default matrix properties are $K_m=10^{-5}$ m/s and $S_{s,m}=0.01$ m$^{-1}$. This gives $S_m=0.1$ and $\tau=62.5$ s.

- The schematic shows square blocks. Equivalent spherical diffusion with radius 0.25 m closely reproduces the plotted drawdowns. This geometry is inferred. The network experiment also offers slabs.
- Figure 17 labels the storage values per metre. The calculations therefore use **specific storage** for the figure inputs.
- The guide uses similar symbols for fracture storage, fracture skin and pumping-well skin. Equation 55 and Moench use different length and conductivity conventions. The examples take the dimensionless interface-skin values directly from the legends.
- The Figure 16 caption includes $S_F=10$. Zero **well** skin gives closer agreement with the plotted curves. Compare both settings. The ideal Theis reference omits well storage, whereas the sealed-block curve retains it.
- The model derivative and a centred slope over ±0.40 log cycles are available. The latter approximates the appearance of the draft plots. The draft does not specify that exact processing window.
