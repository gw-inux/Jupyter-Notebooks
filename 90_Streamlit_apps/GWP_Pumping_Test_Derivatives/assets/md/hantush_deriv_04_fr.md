La solution de Hantush–Jacob décrit l’écoulement radial en régime transitoire vers un puits pompant à débit constant $Q$ dans un aquifère semi-captif. La formulation retenue ici néglige l’emmagasinement dans la couche semi-perméable.

Le rabattement s’écrit

$$
s(r,t) = \frac{Q}{4\pi T} W(u, r/B)
$$

avec

$$
u = \frac{r^2 S}{4 T t}
$$

et

$$
B = \sqrt{\frac{T b'}{K'}}
$$

le facteur de drainance. Ici, $b'$ représente l’épaisseur de la couche semi-perméable et $K'$ sa conductivité hydraulique verticale.

Le rapport

$$
\frac{r}{B}
$$

détermine l’influence de la drainance sur la réponse au pompage. Pour de faibles valeurs de $r/B$, les effets de la drainance sont limités et la réponse est proche de celle de Theis. Ces effets s’accentuent lorsque le rapport augmente.

La fonction de puits de Hantush–Jacob est définie par

$$
W(u,r/B)
=
\int_u^\infty
\frac{
\exp\left(
-x-\frac{(r/B)^2}{4x}
\right)
}{x}
\,dx
$$

La dérivée du rabattement par rapport au logarithme naturel du temps s’écrit

$$
\frac{\partial s}{\partial \ln(t)}
=
t \frac{\partial s}{\partial t}
=
\frac{Q}{4\pi T}
\exp\left(
-u-\frac{(r/B)^2}{4u}
\right)
$$

Pour $r/B = 0$, la solution de Hantush–Jacob se réduit à celle de Theis et la dérivée tend vers le plateau caractéristique de l’écoulement radial. Pour $r/B > 0$, la drainance contribue de plus en plus à l’alimentation de l’aquifère pompé. La dérivée passe alors sous le plateau de Theis aux temps longs.

Cette baisse caractéristique est un indice important pour reconnaître un aquifère semi-captif.
