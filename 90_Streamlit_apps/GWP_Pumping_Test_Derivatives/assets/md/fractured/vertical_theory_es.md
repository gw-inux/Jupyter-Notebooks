**Supuestos.** La fractura atraviesa todo el espesor de un acuífero confinado homogéneo, isótropo, inicialmente en reposo y de extensión lateral infinita. El bombeo comienza en $t=0$ con un caudal constante $Q$. Se desprecian el almacenamiento en el pozo y el efecto piel del pozo. El caudal de entrada por unidad de longitud $Q/(2L')$ es uniforme. La carga hidráulica puede variar a lo largo de la fractura. Una fractura ideal de conductividad infinita tendría una carga uniforme y, en general, una entrada de agua no uniforme.

El pozo está en el origen y el eje $x$ sigue el rumbo de la fractura. Para un punto de observación a distancia $r$ y ángulo $\theta$ respecto al rumbo, con un sumidero en $\xi$ sobre la fractura, se define

$$
x=r\cos\theta,\qquad y=r\sin\theta
$$



$$
u(\xi)=\frac{S[(x-\xi)^2+y^2]}{4Tt},\qquad d_\infty=\frac{Q}{4\pi T}
$$

La integración de las soluciones de Theis a lo largo de la fractura da el descenso y su derivada para un tiempo de bombeo $t$

$$
s=\frac{d_\infty}{2L'}\int_{-L'}^{L'} E_1(u)\,d\xi
$$



$$
d=\frac{\partial s}{\partial\ln t}=\frac{d_\infty}{2L'}\int_{-L'}^{L'} e^{-u}\,d\xi
$$

**En el pozo de bombeo** ($r=0$), la solución se simplifica al definir

$$
u_f=\frac{Tt}{S(L')^2}
$$



$$
d_w=d_\infty\sqrt{\pi u_f}\,\mathrm{erf}\!\left(\frac{1}{2\sqrt{u_f}}\right)
$$



$$
s_w=2d_w + d_\infty E_1\!\left(\frac{1}{4u_f}\right)
$$

Para $u_f\ll 1$

$$
s_w\approx 2d_w
$$

y ambas curvas tienen pendiente $1/2$ en ejes logarítmicos. Para $u_f\gg 1$

$$
d_w\to d_\infty
$$

Puede persistir una diferencia constante entre dos curvas de descenso cuando sus derivadas alcanzan la misma meseta.

**Comprobación de la ecuación.** El límite inferior cero en la Ec. 80 del borrador del 30 de septiembre de 2025 produce una integral divergente. La integración a lo largo de la fractura da

$$
E_1(z)=\int_z^\infty e^{-v}\,dv/v
$$

con

$$
z=1/(4u_f)
$$

El resultado concuerda con las Ecs. 82–84 para tiempos cortos y con la solución isótropa de [Gringarten & Witherspoon (1972) · AQTESOLV (1)](https://www.aqtesolv.com/grinv.htm).
