**Annahmen.** Die Kluft durchtrennt einen anfangs ungestörten, homogenen, isotropen, gespannten Grundwasserleiter über seine gesamte Mächtigkeit. Er ist lateral unbegrenzt. Ab $t=0$ wird mit konstanter Rate $Q$ gepumpt. Brunnenspeicherung und Brunnen-Skin sind vernachlässigbar. Der Zufluss je Längeneinheit $Q/(2L')$ ist über die Kluft gleichmäßig verteilt. Die hydraulische Höhe kann dabei entlang der Kluft variieren. Bei einer idealen, unendlich gut leitenden Kluft wäre die hydraulische Höhe einheitlich und der Zufluss im Allgemeinen ungleichmäßig verteilt.

Der Brunnen liegt im Ursprung, die $x$-Achse in Streichrichtung der Kluft. Für eine Messstelle im Abstand $r$ unter dem Winkel $\theta$ zur Streichrichtung und eine Senke an der Stelle $\xi$ auf der Kluft gilt

$$
x=r\cos\theta,\qquad y=r\sin\theta
$$



$$
u(\xi)=\frac{S[(x-\xi)^2+y^2]}{4Tt},\qquad d_\infty=\frac{Q}{4\pi T}
$$

Die Integration der Theis-Lösungen entlang der Kluft ergibt für die Pumpdauer $t$ die Absenkung und ihre Ableitung

$$
s=\frac{d_\infty}{2L'}\int_{-L'}^{L'} E_1(u)\,d\xi
$$



$$
d=\frac{\partial s}{\partial\ln t}=\frac{d_\infty}{2L'}\int_{-L'}^{L'} e^{-u}\,d\xi
$$

**Im Pumpbrunnen** ($r=0$) vereinfacht sich die Lösung mit

$$
u_f=\frac{Tt}{S(L')^2}
$$



$$
d_w=d_\infty\sqrt{\pi u_f}\,\mathrm{erf}\!\left(\frac{1}{2\sqrt{u_f}}\right)
$$



$$
s_w=2d_w + d_\infty E_1\!\left(\frac{1}{4u_f}\right)
$$

Für $u_f\ll 1$ gilt

$$
s_w\approx 2d_w
$$

Beide Kurven haben im doppeltlogarithmischen Diagramm die Steigung $1/2$. Für $u_f\gg 1$ gilt

$$
d_w\to d_\infty
$$

Auch bei gleichem Plateau der Ableitungen kann ein konstanter Versatz der Absenkungskurven verbleiben.

**Prüfung der Gleichung.** Die Untergrenze null in Gl. 80 im Entwurf vom 30. September 2025 führt zu einem divergenten Integral. Die Integration entlang der Kluft ergibt

$$
E_1(z)=\int_z^\infty e^{-v}\,dv/v
$$

mit

$$
z=1/(4u_f)
$$

Dies stimmt mit Gl. 82–84 für frühe Zeiten und mit der isotropen Lösung überein, siehe [Gringarten & Witherspoon (1972) · AQTESOLV (1)](https://www.aqtesolv.com/grinv.htm).
