**Assumptions.** The fracture fully penetrates an initially undisturbed, homogeneous, isotropic, confined aquifer of infinite lateral extent. Pumping starts at $t=0$ at constant rate $Q$. Wellbore storage and well skin are negligible. Each unit of fracture length takes in the same discharge $Q/(2L')$. Under this *uniform-flux* assumption, head may vary along the fracture. An ideal fracture of infinite conductivity would have uniform head and generally nonuniform inflow.

Place the well at the origin and align the $x$ axis with the fracture. For a point at distance $r$ and angle $\theta$ from the strike, and a sink at $\xi$ along the fracture, define

$$
x=r\cos\theta,\qquad y=r\sin\theta
$$



$$
u(\xi)=\frac{S[(x-\xi)^2+y^2]}{4Tt},\qquad d_\infty=\frac{Q}{4\pi T}
$$

Integrating the Theis solutions along the fracture gives the drawdown and derivative at elapsed time $t$

$$
s=\frac{d_\infty}{2L'}\int_{-L'}^{L'} E_1(u)\,d\xi
$$



$$
d=\frac{\partial s}{\partial\ln t}=\frac{d_\infty}{2L'}\int_{-L'}^{L'} e^{-u}\,d\xi
$$

**At the pumping well** ($r=0$), the solution simplifies with

$$
u_f=\frac{Tt}{S(L')^2}
$$



$$
d_w=d_\infty\sqrt{\pi u_f}\,\mathrm{erf}\!\left(\frac{1}{2\sqrt{u_f}}\right)
$$



$$
s_w=2d_w + d_\infty E_1\!\left(\frac{1}{4u_f}\right)
$$

For $u_f\ll 1$

$$
s_w\approx 2d_w
$$

and both curves have a slope of $1/2$ on logarithmic axes. For $u_f\gg 1$

$$
d_w\to d_\infty
$$

Two drawdown curves may retain a constant offset after their derivatives reach the same plateau.

**Equation check.** The zero lower limit in Eq. 80 of the 30 September 2025 draft gives a divergent integral. Integration along the fracture yields

$$
E_1(z)=\int_z^\infty e^{-v}\,dv/v
$$

with

$$
z=1/(4u_f)
$$

This agrees with Eqs. 82–84 at early times and with the isotropic solution in [Gringarten & Witherspoon (1972) · AQTESOLV (1)](https://www.aqtesolv.com/grinv.htm).
