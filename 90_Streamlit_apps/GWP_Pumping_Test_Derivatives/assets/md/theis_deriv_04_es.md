La solución de Theis describe el flujo radial transitorio hacia un pozo que bombea a caudal constante $Q$ en un acuífero confinado. Constituye la base de muchos métodos de análisis de ensayos de bombeo y sirve de referencia para comprender las derivadas del descenso.

El descenso a una distancia $r$ y en el instante $t$ se expresa como

$$
s(r,t) = \frac{Q}{4\pi T} W(u)
$$

donde $T$ es la transmisividad, $S$ es el coeficiente de almacenamiento y

$$
u = \frac{r^2 S}{4 T t}
$$

es el parámetro adimensional de tiempo.

Al derivar el descenso con respecto al logaritmo natural del tiempo se obtiene

$$
\frac{\partial s}{\partial \ln(t)}
=
t \frac{\partial s}{\partial t}
=
\frac{Q}{4\pi T} e^{-u}
$$

Al principio, la derivada cambia a medida que se desarrolla el cono de depresión alrededor del pozo. A tiempos largos, el parámetro $u$ se hace pequeño y $e^{-u}$ tiende a la unidad. La derivada se aproxima así al valor constante

$$
d = \frac{Q}{4\pi T}
$$

Esta meseta de la derivada caracteriza el flujo radial sin influencia de los límites. Es una de las señales más útiles para interpretar un ensayo de bombeo porque su nivel permite estimar la transmisividad si se conoce el caudal.
