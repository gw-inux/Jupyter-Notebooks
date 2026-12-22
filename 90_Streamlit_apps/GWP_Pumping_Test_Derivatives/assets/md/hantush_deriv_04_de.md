Die Hantush-Jacob-Lösung beschreibt die instationäre radiale Strömung zu einem Brunnen, der mit konstanter Rate $Q$ aus einem halbgespannten Grundwasserleiter fördert. In der hier verwendeten Form bleibt die Speicherung in der gering durchlässigen Schicht unberücksichtigt.

Für die Absenkung gilt

$$
s(r,t) = \frac{Q}{4\pi T} W(u, r/B)
$$

mit dem dimensionslosen Zeitparameter

$$
u = \frac{r^2 S}{4 T t}
$$

und dem Leakage-Faktor

$$
B = \sqrt{\frac{T b'}{K'}}
$$

Dabei ist $b'$ die Mächtigkeit der gering durchlässigen Schicht und $K'$ ihre vertikale hydraulische Durchlässigkeit.

Der Parameter

$$
\frac{r}{B}
$$

bestimmt, wie stark sich die Zusickerung auf die Reaktion des Grundwasserleiters auswirkt. Bei kleinen Werten von $r/B$ ist ihr Einfluss gering und die Kurven ähneln der Theis-Lösung. Bei größeren Werten macht sich die Zusickerung stärker bemerkbar.

Die Brunnenfunktion nach Hantush und Jacob ist definiert als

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

Die Ableitung der Absenkung nach dem natürlichen Logarithmus der Zeit lautet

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

Für $r/B = 0$ geht die Hantush-Jacob-Lösung in die Theis-Lösung über. Die Ableitung nähert sich dem charakteristischen Plateau der radialen Strömung. Für $r/B > 0$ deckt die Zusickerung einen wachsenden Anteil der Förderung. Dadurch sinkt die Ableitung zu späten Zeiten unter das Theis-Plateau.

Dieser charakteristische Rückgang ist ein wichtiger Hinweis auf halbgespannte Verhältnisse.
