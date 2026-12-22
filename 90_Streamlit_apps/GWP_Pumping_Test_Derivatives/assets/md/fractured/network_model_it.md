<!-- equations -->
L’acquifero confinato è omogeneo alla scala della prova. Il pozzo di pompaggio attraversa l’intero spessore dell’acquifero ed estrae acqua a portata costante e positiva. La matrice alimenta localmente la rete di fratture. Il flusso regionale avviene solo attraverso le fratture. Questa approssimazione richiede un volume rappresentativo che contenga molte fratture. Per un’unica via di flusso dominante occorre una geometria diversa.

La trasmissività è

$$
T=Kb
$$

dove $K$ è la conducibilità idraulica efficace della rete di fratture. I coefficienti di immagazzinamento specifico $S_{s,f}$ e $S_{s,m}$ si esprimono in m$^{-1}$. Moltiplicandoli per lo spessore saturo $b$ si ottengono i coefficienti di immagazzinamento adimensionali $S_{\rm fr}$ e $S_m$. Indicando con $a$ il raggio o il semispessore del blocco e con $K_m$ la conducibilità idraulica della matrice, si definiscono

$$
\tau=\frac{a^2 S_{s,m}}{K_m},\qquad z=\sqrt{p\tau}
$$

dove $p$ è la variabile di Laplace in s$^{-1}$. Il fattore di skin adimensionale della frattura $s_f$ rallenta lo scambio all’interfaccia. Secondo la convenzione di Moench

$$
s_f=K_m\delta/(K_{\rm skin}a)
$$

per uno strato superficiale di spessore $\delta$ e conducibilità idraulica $K_{\rm skin}$. Inserite direttamente $s_f$. Al filtro del pozzo agisce un fattore di skin distinto $S_F$.

Per le sfere equivalenti si pone

$$
n=3,\qquad v=z\coth z-1
$$

Per le lastre si pone

$$
n=1,\qquad v=z\tanh z
$$

Il rapporto tra la risposta media della matrice e quella delle fratture è

$$
H(p)=\frac{nv}{z^2(1+s_f v)}
$$



$$
\lambda^2=\frac{p}{T}\left[S_{\rm fr}+S_mH(p)\right]
$$

Per un pozzo lineare in un acquifero infinito si ha

$$
\bar s(r,p)=QK_0(\lambda r)/(2\pi T p)
$$

Qui $K_0$ e $K_1$ sono le funzioni di Bessel modificate di seconda specie. Per un pozzo di raggio finito si definiscono

$$
A(r)=\frac{K_0(\lambda r)}{\lambda r_w K_1(\lambda r_w)}
$$



$$
W_p=A(r_w)+S_F
$$

Per un piezometro si usa

$$
G=A(r)
$$

Per il pozzo di pompaggio si usa

$$
G=W_p
$$

Il coefficiente di immagazzinamento nella tubazione è

$$
C_w=\pi r_c^2
$$

e la risposta a un gradino di portata è

$$
\bar s(p)=\frac{Q}{2\pi T p}\frac{G}{1+pC_w W_p/(2\pi T)}
$$

L’applicazione calcola numericamente le antitrasformate di Laplace di $\bar s$ e $p\bar s$ e moltiplica il secondo risultato per il tempo per ottenere $d$. In questo modo si evita di derivare curve del modello campionate in pochi punti. Negli esempi della guida si può anche scegliere una finestra logaritmica di ampiezza finita per osservare come l’elaborazione modifichi il minimo visibile.

**Come influiscono i parametri?** Un aumento di $S_m$ accresce il volume d’acqua che la matrice può cedere e, a parità di geometria e conducibilità, allunga il tempo di diffusione. Una riduzione di $K_m$ o un aumento del fattore di skin della frattura ritarda lo scambio. Una resistenza elevata può separare due intervalli di flusso radiale. Nel caso limite di blocchi completamente sigillati, la risposta dell’acquifero dipende solo dall’immagazzinamento delle fratture. Un pozzo di raggio finito può comunque ritardare il segnale. Quando lo scambio diventa molto rapido, i due sistemi agiscono insieme. Diverse combinazioni di dimensioni dei blocchi, conducibilità e immagazzinamento possono dare lo stesso valore di $\tau$.

<!-- boundaries -->
**Limite interno.** Se la tubazione del pozzo di pompaggio immagazzina acqua, nella fase iniziale la cede con un abbassamento approssimativamente pari a

$$
s=Qt/(\pi r_c^2)
$$

quindi

$$
d\approx s
$$

Nel pozzo di pompaggio, il solo effetto di uno skin costante aggiunge

$$
Q S_F/(2\pi T)
$$

all’abbassamento e lascia invariata la derivata. In presenza di immagazzinamento nel pozzo, la stessa resistenza modifica l’andamento temporale dell’afflusso e può influenzare anche la risposta nel piezometro.

**Limite esterno.** I modelli prevedono un unico limite rettilineo che delimita un semipiano. La distanza perpendicolare del pozzo di pompaggio dal limite è $D$. Si aggiunge un pozzo immagine con portata dello stesso segno per una barriera impermeabile o di segno opposto per un limite a carico imposto. Per un punto tra il pozzo e il limite, la distanza dal pozzo immagine è

$$
2D-r
$$

Sul lato opposto è

$$
2D+r
$$

e lungo una parallela al limite passante per il pozzo di pompaggio è

$$
\sqrt{4D^2+r^2}
$$

Il modello a frattura singola riflette l’intero segmento, compreso il suo orientamento.

Per la rete di fratture, il contributo del pozzo immagine entra nella risposta dell’acquifero al punto di osservazione e nell’impedenza del pozzo di pompaggio prima di applicare il bilancio idrico nella tubazione. Nelle ipotesi indicate, il metodo delle immagini è esatto per un pozzo lineare. Per un pozzo di raggio finito, il modello assume che il contributo del pozzo immagine al carico sia quasi uniforme sul filtro e richiede che $D$ sia almeno dieci volte il raggio del filtro. Questa precauzione geometrica non garantisce un limite superiore per l’errore numerico.

**Verificate il plateau.** A tempi lunghi, una volta che il limite influisce pienamente sulla risposta, la derivata tende a $2d_\infty$ per una barriera impermeabile e a zero per un limite a carico imposto. Applicando la formula dell’acquifero infinito al plateau raddoppiato si stimerebbe una trasmissività dimezzata. Regimi molto ravvicinati nel tempo possono mascherare completamente il plateau dell’acquifero illimitato.

<!-- guide -->
**Interpretazione della guida.** La figura 15 mostra un acquifero di 10 m di spessore, blocchi di 0,5 m, una conducibilità idraulica delle fratture di 0,01 m/s, un immagazzinamento specifico delle fratture di $10^{-6}$ m$^{-1}$ e un punto di osservazione a 10 m dal pozzo di pompaggio. La portata è di 2 L/s. Il filtro e la tubazione hanno entrambi un raggio di 0,1 m. I grafici usano $T=0.1$ m²/s e $S_{\rm fr}=10^{-5}$. I valori predefiniti per la matrice sono $K_m=10^{-5}$ m/s e $S_{s,m}=0.01$ m$^{-1}$. Si ottengono così $S_m=0.1$ e $\tau=62.5$ s.

- Lo schema mostra blocchi quadrati. La diffusione in sfere equivalenti di raggio 0,25 m riproduce bene gli abbassamenti riportati nei grafici. Questa geometria è stata dedotta. Nell’esperimento con la rete di fratture si possono scegliere anche le lastre.
- Nella figura 17 i valori di immagazzinamento sono espressi per metro. Per riprodurre la figura, i calcoli utilizzano quindi l’**immagazzinamento specifico**.
- La guida usa simboli simili per l’immagazzinamento delle fratture, lo skin della frattura e quello del pozzo di pompaggio. L’equazione 55 e la formulazione di Moench adottano convenzioni diverse per le lunghezze e le conducibilità. Gli esempi utilizzano direttamente i valori adimensionali dello skin all’interfaccia riportati nelle legende.
- La didascalia della figura 16 riporta $S_F=10$. Con un fattore di skin del **pozzo** nullo si ottiene un accordo migliore con le curve della figura. Confrontate le due impostazioni. La soluzione ideale di Theis trascura l’immagazzinamento nel pozzo, incluso invece nella curva dei blocchi sigillati.
- Si può scegliere la derivata del modello oppure una pendenza centrata su un intervallo di ±0,40 cicli logaritmici. Quest’ultima si avvicina all’aspetto dei grafici della bozza. La bozza non precisa l’ampiezza esatta della finestra di elaborazione.
