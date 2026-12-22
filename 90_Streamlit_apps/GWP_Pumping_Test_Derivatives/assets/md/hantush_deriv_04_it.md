La soluzione di Hantush–Jacob descrive il flusso radiale transitorio verso un pozzo che estrae acqua a portata costante $Q$ in un acquifero semiconfinato. La formulazione utilizzata qui trascura l’immagazzinamento nell’acquitardo.

L’abbassamento è dato da

$$
s(r,t) = \frac{Q}{4\pi T} W(u, r/B)
$$

dove

$$
u = \frac{r^2 S}{4 T t}
$$

e

$$
B = \sqrt{\frac{T b'}{K'}}
$$

è il fattore di drenanza. Qui $b'$ è lo spessore dell’acquitardo e $K'$ la sua conducibilità idraulica verticale.

Il parametro

$$
\frac{r}{B}
$$

determina l’influenza della drenanza sulla risposta al pompaggio. Per valori piccoli di $r/B$ l’effetto è debole e la risposta è vicina a quella di Theis. A valori più elevati corrisponde un effetto più marcato della drenanza.

La funzione di pozzo di Hantush–Jacob è definita da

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

La derivata dell’abbassamento rispetto al logaritmo naturale del tempo è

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

Per $r/B = 0$ la soluzione di Hantush–Jacob si riduce a quella di Theis e la derivata tende al plateau caratteristico del flusso radiale. Per $r/B > 0$ la drenanza fornisce un apporto crescente di acqua all’acquifero pompato e a tempi lunghi la derivata scende al di sotto del plateau di Theis.

Questo calo è uno dei principali segnali diagnostici di un acquifero semiconfinato.
