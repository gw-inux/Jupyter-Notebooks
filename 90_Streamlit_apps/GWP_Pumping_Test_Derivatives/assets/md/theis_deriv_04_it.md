La soluzione di Theis descrive il flusso radiale transitorio verso un pozzo che estrae acqua a portata costante $Q$ in un acquifero confinato. È alla base di molti metodi di analisi delle prove di pompaggio e offre un riferimento per comprendere le derivate dell’abbassamento.

L’abbassamento alla distanza $r$ e al tempo $t$ è dato da

$$
s(r,t) = \frac{Q}{4\pi T} W(u)
$$

dove $T$ è la trasmissività, $S$ è il coefficiente di immagazzinamento e

$$
u = \frac{r^2 S}{4 T t}
$$

è il parametro temporale adimensionale.

Derivando l’abbassamento rispetto al logaritmo naturale del tempo si ottiene

$$
\frac{\partial s}{\partial \ln(t)}
=
t \frac{\partial s}{\partial t}
=
\frac{Q}{4\pi T} e^{-u}
$$

All’inizio la derivata varia mentre il cono di depressione si sviluppa attorno al pozzo. A tempi lunghi il parametro $u$ diventa piccolo e $e^{-u}$ tende a uno. La derivata tende quindi al valore costante

$$
d = \frac{Q}{4\pi T}
$$

Questo plateau della derivata è caratteristico del flusso radiale in assenza di effetti dei limiti idraulici. È un segnale diagnostico importante per l’interpretazione delle prove di pompaggio perché permette di stimare direttamente la trasmissività a portata nota.
