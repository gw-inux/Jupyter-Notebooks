<!-- orientation -->
Un pozzo in roccia fratturata può emungere acqua da molte fratture interconnesse oppure da una sola frattura dominante. In entrambi i casi la derivata può tendere allo stesso valore costante nel regime di flusso radiale. Nelle fasi iniziali e intermedie, però, le risposte possono essere molto diverse.

#### 💡 Motivazione – Da dove proviene l’acqua?

Immaginate che la curva di abbassamento si appiattisca mentre il pompaggio prosegue a portata costante. L’acqua immagazzinata nella matrice rocciosa potrebbe aver iniziato a defluire verso le fratture. Anche un fiume vicino potrebbe rallentare l’abbassamento. Quale tratto della curva della derivata vi aiuterebbe a distinguere i due meccanismi?

#### 🎯 Obiettivi di apprendimento

Al termine di questa sezione dovreste essere in grado di

- distinguere il minimo dovuto allo scambio con la matrice dal tratto con pendenza 1/2 associato al flusso lineare verso una frattura verticale,
- prevedere come la conducibilità idraulica e l’immagazzinamento specifico della matrice e la resistenza sulla superficie delle fratture influenzino la derivata,
- riconoscere un intervallo di flusso radiale adatto a stimare la trasmissività e spiegare come una condizione al contorno possa alterare la stima.

#### 💧 Come raggiungeremo questi obiettivi?

Variate una proprietà alla volta nella rete di fratture e confrontate gli esempi ricalcolati a partire dal *PV Leitfaden*. Spostate poi un piezometro attorno a una singola frattura verticale. Usate come riferimento la curva di Theis alla stessa distanza.

<!-- intro -->
La derivata logaritmica

$$
d=\mathrm{d}s/\mathrm{d}\ln t
$$

misura la variazione dell’abbassamento $s$ per unità di logaritmo naturale del tempo. In un acquifero confinato con portata di pompaggio costante $Q$, il flusso radiale produce un plateau pari a

$$
d_\infty=Q/(4\pi T)
$$

Prima di rispondere alle domande iniziali, riflettete su quali aspetti di questo risultato dipendano dalla geometria del flusso.

<!-- principles -->
**Fratture interconnesse.** La rete di fratture convoglia l’acqua verso il pozzo. All’inizio cede l’acqua immagazzinata nelle fratture stesse. Man mano che il carico idraulico nelle fratture diminuisce, i blocchi di matrice meno permeabili iniziano a cedere acqua. L’abbassamento aumenta più lentamente e la derivata può attraversare un minimo. Una volta raggiunto l’equilibrio, entrambi i sistemi contribuiscono al rilascio d’acqua. In assenza di effetti dei limiti dell’acquifero, la derivata torna al plateau del flusso radiale.

**Una singola frattura verticale.** In prossimità di una frattura lunga, l’acqua può raggiungerne le pareti lungo percorsi quasi paralleli. Nel punto medio della frattura, l’abbassamento iniziale è proporzionale a $\sqrt{t}$. Su un grafico bilogaritmico, l’abbassamento e la derivata hanno quindi pendenza $1/2$, con

$$
d=s/2
$$

Il flusso diventa radiale quando la lunghezza della frattura è piccola rispetto alla distanza raggiunta dalla perturbazione di pressione.

Un minimo da solo non basta a identificare una rete di fratture. Il drenaggio ritardato in un acquifero libero può produrre una curva simile. Verificate le condizioni geologiche, le caratteristiche costruttive del pozzo e la risposta negli altri punti di osservazione.

<!-- progress -->
Prima di modificare i parametri, prevedete come cambierà il minimo se la matrice cede acqua più lentamente.

<!-- application -->
Per analizzare la vostra prova di pompaggio, andate a **Derivate con dati misurati**.

<!-- closing -->
Confrontate le due geometrie e valutate in quali condizioni un limite dell’acquifero potrebbe mascherare il plateau del flusso radiale. Usate le spiegazioni delle risposte per verificare il vostro ragionamento.

<!-- exchange_caption -->
Schema: l’acqua drena dai blocchi attraverso lo skin d’interfaccia nelle fratture connesse e poi verso W. La dimensione del blocco è 2a. Skin di frattura e di pozzo agiscono su interfacce diverse; le frecce sono concettuali.

<!-- boundary_caption -->
A sinistra: il pompaggio combina afflusso dall’acquifero e rilascio dall’accumulo nel pozzo; lo skin agisce al filtro. A destra: il pozzo immagine ha lo stesso segno al limite impermeabile e segno opposto al limite a carico imposto. O è tra pozzo e limite. Non in scala.
