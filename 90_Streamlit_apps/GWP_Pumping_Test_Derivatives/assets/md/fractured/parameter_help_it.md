<!-- f_skin -->
Resistenza adimensionale all’interfaccia matrice–frattura. Valori maggiori ritardano il drenaggio della matrice. Zero consente lo scambio senza resistenza. Lo skin del pozzo $S_F$ agisce altrove.

<!-- km -->
Conducibilità idraulica della matrice $K_m$ in m/s. Il cursore mostra il logaritmo in base 10, quindi −5 indica $10^{-5}$ m/s. Un aumento di $K_m$ riduce il tempo di diffusione $a^2S_{s,m}/K_m$.

<!-- ssm -->
Immagazzinamento specifico della matrice $S_{s,m}$ in m⁻¹, espresso come logaritmo decimale. Moltiplicando per lo spessore si ottiene $S_m=bS_{s,m}$. Valori maggiori aumentano immagazzinamento e tempo di diffusione, a parità degli altri parametri.

<!-- Q -->
Portata costante di estrazione in L/s, convertita in m³/s per il calcolo. Abbassamento e derivata aumentano proporzionalmente a $Q$.

<!-- b -->
Spessore saturo in m. Il pozzo penetra l’intero acquifero. Determina $T=Kb$, $S_{\rm fr}=bS_{s,f}$ e $S_m=bS_{s,m}$.

<!-- size -->
Dimensione totale del blocco $2a$ in m. Usare il diametro della sfera o lo spessore della lastra. Raddoppiarla quadruplica il tempo di diffusione a $K_m$ e $S_{s,m}$ fissi.

<!-- K -->
Conducibilità efficace della rete connessa in m/s, espressa come logaritmo decimale. Determina $T=Kb$. A $Q$ e $b$ fissi, aumentare $K$ abbassa il plateau radiale senza effetti dei limiti.

<!-- ssf -->
Immagazzinamento specifico delle fratture in m⁻¹, espresso come logaritmo decimale. Il coefficiente è $S_{\rm fr}=bS_{s,f}$. Influenza la risposta iniziale prima che il drenaggio della matrice diventi rilevante.

<!-- blocks -->
Geometria equivalente di diffusione della matrice. Le sfere usano il raggio $a$, le lastre il semispessore $a$. In entrambi i casi il flusso regionale passa nella rete.

<!-- location -->
Scegliere dove misurare l’abbassamento. Nel pozzo pompato si usa $r_w$ e lo skin può aumentare l’abbassamento. Per un piezometro indicare la distanza dal pozzo.

<!-- boundary -->
Un singolo limite rettilineo. Un limite impermeabile può raddoppiare la derivata tardiva. Un carico imposto può ridurla a zero. Senza limite l’acquifero ha estensione laterale infinita.

<!-- r -->
Distanza radiale dal centro del pozzo in m. Per un pozzo finito, il piezometro deve stare oltre il filtro. Tra pozzo e limite, la distanza deve essere inferiore a $D$.

<!-- position -->
Posizione rispetto al limite rettilineo. La distanza dal pozzo immagine è rispettivamente $2D-r$, $2D+r$ o $\sqrt{4D^2+r^2}$. Il limite laterale non compare nella sezione schematica.

<!-- finite -->
Includere il raggio finito del filtro e l’eventuale accumulo nel pozzo. Disattivando, si usa un pozzo ideale a raggio nullo senza accumulo o skin.

<!-- rw -->
Raggio del filtro $r_w$ in m, pari a metà diametro. Definisce il contatto con l’acquifero e il punto di calcolo dell’abbassamento nel pozzo.

<!-- rc -->
Raggio efficace di accumulo del rivestimento in m. Il coefficiente è $C_w=\pi r_c^2$ in m². Zero disattiva l’accumulo. Un raggio maggiore può prolungare la fase iniziale di accumulo.

<!-- well_skin -->
Resistenza adimensionale al filtro. A portata entrante costante aggiunge $QS_F/(2\pi T)$ all’abbassamento nel pozzo. Con accumulo nel pozzo modifica anche l’evoluzione dell’afflusso.

<!-- D -->
Distanza perpendicolare dal pozzo al limite in m. Per un pozzo finito usare almeno $10r_w$. Se il piezometro è tra pozzo e limite, occorre anche $D>r$.

<!-- reference -->
Confronto con Theis usando l’immagazzinamento delle fratture o totale, oppure con la stessa rete senza limite. Theis non include accumulo o skin del pozzo. La rete illimitata mantiene le impostazioni del pozzo.

<!-- semilog -->
Asse verticale lineare e tempo logaritmico. Cambia solo la visualizzazione. Gli assi verticali logaritmici evidenziano le risposte iniziali ma non mostrano valori nulli o negativi.

<!-- end -->
Tempo trascorso dall’inizio del pompaggio in s. Estendere l’intervallo può mostrare l’equilibrio della matrice o gli effetti dei limiti. Nessun parametro idraulico cambia.

<!-- series -->
Scegliere la proprietà della matrice variabile nelle curve della guida. Gli altri valori sono riportati nel pannello del modello. Qui l’immagazzinamento della matrice è quello specifico in m⁻¹.

<!-- derivative_window -->
Modello calcola direttamente $ds/d\ln t$. ±0,40 decadi usa una pendenza centrata su 0,80 decadi logaritmiche e smussa i dettagli. La finestra è illustrativa, poiché la guida non ne specifica l’ampiezza esatta.

<!-- guide_skin -->
Lo skin del pozzo $S_F$ è distinto dallo skin della frattura $s_f$. La didascalia indica 10, mentre zero riproduce meglio le curve. Entrambi includono l’accumulo nel pozzo. Confrontare la risposta iniziale.

<!-- cases -->
Scegliere una o più curve. I valori selezionati compaiono accanto allo schema. Sigillato indica assenza di scambio, limite $s_f\to\infty$. Il riferimento di Theis resta visibile.

<!-- vf_location -->
W è al centro della frattura, A lungo la direzione e B perpendicolare. Geometria libera consente di variare distanza e angolo. Tutti i casi assumono afflusso uniforme per unità di lunghezza.

<!-- lengths -->
Selezionare le semilunghezze $L'$ in m. La lunghezza totale è $2L'$. Al centro la scala temporale contiene $S(L')^2/T$, quindi la sola curva non distingue lunghezza e immagazzinamento.

<!-- L -->
Semilunghezza in m. La frattura va da $-L'$ a $L'$. Negli esempi A/B le distanze variano con $L'$ a rapporti fissi. In Geometria libera la distanza è indipendente.

<!-- ratio -->
Scegliere la distanza del riferimento di Theis, $r=(r/L')L'$. Cambia solo la curva di riferimento. Confrontarla con la curva di frattura allo stesso rapporto.

<!-- vf_r -->
Distanza dal pozzo al centro in m. Theis usa la stessa distanza. Ad angolo zero e $r\le L'$, il punto si trova sulla frattura ideale.

<!-- angle -->
Angolo rispetto alla direzione della frattura. Zero è lungo la frattura, 90° perpendicolare. Ruotare a distanza fissa cambia la risposta della frattura, mentre Theis resta uguale.

<!-- derived -->
**Parametri derivati.** $T=Kb$ è la trasmissività della rete in m²/s. $S_{\rm fr}$ e $S_m$ sono i coefficienti adimensionali di immagazzinamento delle fratture e della matrice. $\tau=a^2S_{s,m}/K_m$ è il tempo di diffusione in s. Non coincide necessariamente con il tempo del minimo della derivata. $s(t)$ indica l’abbassamento in m.

<!-- vertical_fixed -->
**Valori fissi della guida.** $Q$ è la portata, $b$ lo spessore saturo, $T$ la trasmissività e $K=T/b$ la conducibilità idraulica. $S$ è il coefficiente adimensionale di immagazzinamento. $r_w=0.1$ m serve solo per Theis al pozzo. Il modello ideale di frattura usa lì $r=0$ senza accumulo o skin del pozzo. $s(t)$ è l’abbassamento.

<!-- show_s -->
Mostra o nasconde l’abbassamento. Cambia solo il grafico.

<!-- show_d -->
Mostra o nasconde la derivata logaritmica e il plateau radiale di riferimento. Il calcolo non cambia.

<!-- vf_T -->
Trasmissività dell’acquifero in m²/s, come logaritmo in base 10. Influenza ampiezza e tempi della risposta.

<!-- vf_S -->
Coefficiente di immagazzinamento adimensionale, in logaritmo decimale. Aumentandolo si ritarda la risposta a trasmissività e geometria costanti.

<!-- vf_b -->
Spessore saturo in m. Trasmissività e immagazzinamento sono input indipendenti: lo spessore cambia la conducibilità visualizzata T/b, non la risposta a T e S costanti.

<!-- vf_length -->
Semilunghezza della frattura in m; la lunghezza totale è doppia. La distanza di osservazione è indipendente. Disabilitata quando lo studio fornisce più lunghezze.

<!-- vf_rw -->
Raggio usato solo per il riferimento di Theis al pozzo. La risposta della frattura è valutata al centro, senza accumulo nel pozzo né skin.

<!-- vf_reference -->
Theis è il riferimento radiale illimitato con gli stessi Q, T e S. Usa la stessa distanza per l’osservatore e il raggio indicato al pozzo.

<!-- vf_vary -->
Varia una proprietà mantenendo fisse le altre. Variando la lunghezza, la distanza fisica dell’osservatore resta costante. Gli studi di distanza usano r/L′ a semilunghezza fissa.

<!-- vf_ratios -->
Scegli distanze di osservazione come multipli della semilunghezza fissa. Il confronto di Theis usa la distanza di riferimento selezionata separatamente.

<!-- vf_assumptions -->
**Frattura a flusso uniforme.** L’afflusso per unità di lunghezza è costante; il carico può variare lungo la frattura. Accumulo e skin del pozzo sono esclusi. È diversa dalla frattura a conducibilità infinita del catalogo AQTESOLV. Lo spessore fornisce K = T/b; il raggio di riferimento modifica solo Theis.


<!-- vf_boundary -->
Un limite rettilineo è rappresentato da una frattura speculare. Un prelievo dello stesso segno impone flusso nullo; un’immissione opposta mantiene il carico iniziale. Stoccaggio nel pozzo e skin restano esclusi.

<!-- vf_D -->
Distanza perpendicolare da W al limite [m]. L’intera frattura e tutti gli osservatori scelti devono rimanere nell’acquifero. Una geometria non valida viene segnalata, non modificata automaticamente.

<!-- vf_normal -->
Angolo α della normale uscente, antiorario dalla direzione della frattura. A 0° il limite è perpendicolare alla frattura; a 90° è parallelo. Anche θ è misurato dalla direzione della frattura.

<!-- vf_boundary_note -->
Il limite scelto si applica a tutte le curve di frattura. La curva grigia di Theis e Q/(4πT) restano riferimenti illimitati. Una barriera può raddoppiare la derivata tardiva; un limite a carico imposto la porta verso zero.

<!-- vf_plan -->
Pianta del primo caso selezionato. Linea spessa: frattura; tratteggiata: limite. D segue la normale uscente. W è il pozzo di pompaggio e O l’osservatore.
