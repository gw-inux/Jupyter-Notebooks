**Hypothèses.** La fracture traverse toute l’épaisseur d’un aquifère captif, homogène, isotrope, initialement au repos et d’extension latérale infinie. Le pompage commence à $t=0$ au débit constant $Q$. Le stockage dans le puits et l’effet de peau du puits sont négligeables. Le débit entrant par unité de longueur $Q/(2L')$ est uniforme. La charge hydraulique peut varier le long de la fracture. Une fracture idéale de conductivité infinie imposerait une charge uniforme et un apport d’eau généralement non uniforme.

Le puits est à l’origine et l’axe $x$ suit la direction de la fracture. Pour un point d’observation à distance $r$ et à un angle $\theta$ de cette direction, et pour un puits ponctuel en $\xi$ sur la fracture, on pose

$$
x=r\cos\theta,\qquad y=r\sin\theta
$$



$$
u(\xi)=\frac{S[(x-\xi)^2+y^2]}{4Tt},\qquad d_\infty=\frac{Q}{4\pi T}
$$

L’intégration des solutions de Theis le long de la fracture donne le rabattement et sa dérivée après une durée de pompage $t$

$$
s=\frac{d_\infty}{2L'}\int_{-L'}^{L'} E_1(u)\,d\xi
$$



$$
d=\frac{\partial s}{\partial\ln t}=\frac{d_\infty}{2L'}\int_{-L'}^{L'} e^{-u}\,d\xi
$$

**Au puits de pompage** ($r=0$), la solution se simplifie en posant

$$
u_f=\frac{Tt}{S(L')^2}
$$



$$
d_w=d_\infty\sqrt{\pi u_f}\,\mathrm{erf}\!\left(\frac{1}{2\sqrt{u_f}}\right)
$$



$$
s_w=2d_w + d_\infty E_1\!\left(\frac{1}{4u_f}\right)
$$

Pour $u_f\ll 1$

$$
s_w\approx 2d_w
$$

et les deux courbes ont une pente de $1/2$ en coordonnées logarithmiques. Pour $u_f\gg 1$

$$
d_w\to d_\infty
$$

Un écart constant peut persister entre deux courbes de rabattement lorsque leurs dérivées atteignent le même palier.

**Vérification de l’équation.** La borne inférieure nulle dans l’équation 80 de la version provisoire du 30 septembre 2025 donne une intégrale divergente. L’intégration le long de la fracture donne

$$
E_1(z)=\int_z^\infty e^{-v}\,dv/v
$$

avec

$$
z=1/(4u_f)
$$

Ce résultat concorde avec les équations 82–84 aux temps courts et avec la solution isotrope de [Gringarten & Witherspoon (1972) · AQTESOLV (1)](https://www.aqtesolv.com/grinv.htm).
