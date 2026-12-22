La solution de Theis décrit l’écoulement radial en régime transitoire vers un puits pompant à débit constant $Q$ dans un aquifère captif. Elle sert de base à de nombreuses méthodes d’interprétation des essais de pompage et constitue une référence pour comprendre les dérivées du rabattement.

À la distance $r$ et à l’instant $t$, le rabattement s’écrit

$$
s(r,t) = \frac{Q}{4\pi T} W(u)
$$

où $T$ désigne la transmissivité, $S$ le coefficient d’emmagasinement et

$$
u = \frac{r^2 S}{4 T t}
$$

le paramètre de temps adimensionnel.

La dérivation du rabattement par rapport au logarithme naturel du temps donne

$$
\frac{\partial s}{\partial \ln(t)}
=
t \frac{\partial s}{\partial t}
=
\frac{Q}{4\pi T} e^{-u}
$$

Aux temps courts, la dérivée évolue à mesure que le cône de rabattement se développe autour du puits. Aux temps longs, le paramètre $u$ devient petit et $e^{-u}$ tend vers l’unité. La dérivée tend donc vers la valeur constante

$$
d = \frac{Q}{4\pi T}
$$

Ce plateau caractérise l’écoulement radial sans influence des limites. Il constitue l’une des signatures les plus utiles pour interpréter les essais de pompage. Sa valeur dépend directement de la transmissivité et permet donc de l’estimer.
