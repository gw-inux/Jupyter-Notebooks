La solución de Hantush–Jacob describe el flujo radial transitorio hacia un pozo que bombea a caudal constante $Q$ en un acuífero semiconfinado. La formulación utilizada aquí supone que el almacenamiento de la capa semiconfinante es despreciable.

El descenso se expresa como

$$
s(r,t) = \frac{Q}{4\pi T} W(u, r/B)
$$

donde

$$
u = \frac{r^2 S}{4 T t}
$$

y

$$
B = \sqrt{\frac{T b'}{K'}}
$$

es el factor de drenancia. Aquí, $b'$ es el espesor de la capa semiconfinante y $K'$ es su conductividad hidráulica vertical.

El parámetro

$$
\frac{r}{B}
$$

controla la influencia de la drenancia en la respuesta al bombeo. Con valores pequeños de $r/B$, el efecto de la drenancia es débil y la respuesta se aproxima a la solución de Theis. Con valores mayores, su efecto es más acusado.

La función de pozo de Hantush–Jacob se define como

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

La derivada del descenso con respecto al logaritmo natural del tiempo es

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

Para $r/B = 0$, la solución de Hantush–Jacob se reduce a la de Theis y la derivada se aproxima a la meseta característica del flujo radial. Para $r/B > 0$, el aporte por drenancia al acuífero bombeado aumenta con el tiempo y la derivada cae por debajo de la meseta de Theis.

Esta disminución tardía de la derivada es una de las señales más útiles para reconocer el comportamiento de un acuífero semiconfinado.
