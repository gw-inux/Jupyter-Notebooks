<!-- equations -->
Der gespannte Grundwasserleiter ist im Maßstab des Pumpversuchs homogen. Der Förderbrunnen erschließt die gesamte Mächtigkeit und fördert mit konstanter, positiver Rate. Die Matrix gibt lokal Wasser an das Kluftsystem ab. Die regionale Strömung erfolgt ausschließlich über die Klüfte. Diese Näherung setzt ein repräsentatives Volumen mit vielen Klüften voraus. Für einen einzelnen dominierenden Fließweg ist eine andere Modellgeometrie erforderlich.

Für die Transmissivität gilt

$$
T=Kb
$$

Dabei ist $K$ die effektive hydraulische Durchlässigkeit des Kluftnetzwerks. Die spezifischen Speicherkoeffizienten $S_{s,f}$ und $S_{s,m}$ haben die Einheit m$^{-1}$. Die Multiplikation mit der gesättigten Mächtigkeit $b$ ergibt die dimensionslosen Speicherkoeffizienten $S_{\rm fr}$ und $S_m$. Mit dem Kugelradius bzw. der halben Plattendicke $a$ und der hydraulischen Durchlässigkeit der Matrix $K_m$ definieren wir

$$
\tau=\frac{a^2 S_{s,m}}{K_m},\qquad z=\sqrt{p\tau}
$$

wobei $p$ die Laplace-Variable in s$^{-1}$ ist. Der dimensionslose Kluftskinfaktor $s_f$ beschreibt die Verzögerung des Austauschs an der Grenzfläche. Nach Moench gilt

$$
s_f=K_m\delta/(K_{\rm skin}a)
$$

mit der Dicke $\delta$ und der hydraulischen Durchlässigkeit $K_{\rm skin}$ der Skinschicht. Geben Sie $s_f$ direkt ein. Am Brunnenfilter wirkt ein eigener Brunnenskin mit dem Faktor $S_F$.

Für äquivalente Kugeln gelten

$$
n=3,\qquad v=z\coth z-1
$$

Für Platten gelten

$$
n=1,\qquad v=z\tanh z
$$

Die mittlere Reaktion der Matrix bezogen auf die Reaktion der Klüfte ergibt sich aus

$$
H(p)=\frac{nv}{z^2(1+s_f v)}
$$



$$
\lambda^2=\frac{p}{T}\left[S_{\rm fr}+S_mH(p)\right]
$$

Für eine Liniensenke im unendlich ausgedehnten Grundwasserleiter gilt

$$
\bar s(r,p)=QK_0(\lambda r)/(2\pi T p)
$$

Dabei bezeichnen $K_0$ und $K_1$ modifizierte Besselfunktionen zweiter Art. Für einen Brunnen mit endlichem Radius definieren wir

$$
A(r)=\frac{K_0(\lambda r)}{\lambda r_w K_1(\lambda r_w)}
$$



$$
W_p=A(r_w)+S_F
$$

Für eine Beobachtungsmessstelle setzen wir

$$
G=A(r)
$$

und für den Förderbrunnen

$$
G=W_p
$$

Mit dem Brunnenspeicherkoeffizienten

$$
C_w=\pi r_c^2
$$

ergibt sich für die Sprungantwort

$$
\bar s(p)=\frac{Q}{2\pi T p}\frac{G}{1+pC_w W_p/(2\pi T)}
$$

Die Anwendung transformiert $\bar s$ und $p\bar s$ numerisch in den Zeitbereich zurück und multipliziert das zweite Ergebnis mit der Zeit, um $d$ zu erhalten. So entfällt die Differentiation von Modellkurven mit wenigen Stützstellen. Bei den Beispielen aus dem Leitfaden lässt sich zusätzlich ein endliches logarithmisches Zeitfenster wählen. Damit können Sie den Einfluss der Datenverarbeitung auf das sichtbare Minimum untersuchen.

**Wie wirken sich die Parameter aus?** Mit steigendem $S_m$ nimmt die verfügbare Wassermenge zu. Bei unveränderter Geometrie und Durchlässigkeit verlängert sich zugleich die Diffusionszeit. Ein kleineres $K_m$ oder ein größerer Kluftskinfaktor verzögert den Austausch. Bei hohem Übertrittswiderstand können zwei getrennte radiale Fließphasen auftreten. Im Grenzfall hydraulisch vollständig isolierter Blöcke trägt nur der Kluftspeicher zur Reaktion des Grundwasserleiters bei. Ein endlicher Brunnenradius kann das Signal weiterhin verzögern. Bei sehr schnellem Austausch reagieren beide Speicher gemeinsam. Verschiedene Kombinationen aus Blockgröße, Durchlässigkeit und Speichervermögen können denselben Wert für $\tau$ ergeben.

<!-- boundaries -->
**Innere Randbedingung.** Wenn das geförderte Wasser zunächst aus dem Brunnenspeicher stammt, gilt für die Absenkung näherungsweise

$$
s=Qt/(\pi r_c^2)
$$

und damit

$$
d\approx s
$$

Ein zeitlich konstanter Brunnenskin allein erhöht die Absenkung im Förderbrunnen um

$$
Q S_F/(2\pi T)
$$

Die Ableitung bleibt unverändert. In Verbindung mit der Brunnenspeicherung verändert derselbe Widerstand den zeitlichen Verlauf des Zustroms. Das kann sich auch an der Beobachtungsmessstelle bemerkbar machen.

**Äußere Randbedingung.** Die Modelle berücksichtigen eine geradlinige Grenze, die den Grundwasserleiter auf eine Halbebene beschränkt. Der Förderbrunnen hat den senkrechten Abstand $D$ zur Grenze. An einem undurchlässigen Rand wird ein Spiegelbrunnen mit gleichem Vorzeichen angesetzt, an einem Festpotenzialrand einer mit entgegengesetztem Vorzeichen. Für eine Messstelle zwischen Förderbrunnen und Grenze beträgt der Abstand zum Spiegelbrunnen

$$
2D-r
$$

Auf der gegenüberliegenden Seite beträgt er

$$
2D+r
$$

und parallel zur Grenze

$$
\sqrt{4D^2+r^2}
$$

Bei einer Einzelkluft wird das gesamte Kluftsegment einschließlich seiner Ausrichtung gespiegelt.

Im Kluftnetzwerk geht der Beitrag des Spiegelbrunnens sowohl in die Reaktion des Grundwasserleiters an der Messstelle als auch in die Impedanz des Förderbrunnens ein. Anschließend wird die Wasserbilanz im Brunnenrohr angesetzt. Die Spiegelung einer Liniensenke ist unter den genannten Annahmen exakt. Bei endlichem Brunnenradius setzt die Berechnung voraus, dass der Beitrag des Spiegelbrunnens zur Standrohrspiegelhöhe am gesamten Filter annähernd gleich ist. Deshalb muss $D$ mindestens zehn Filterradien betragen. Diese geometrische Vorgabe garantiert keine bestimmte Fehlergrenze.

**Prüfen Sie das Plateau.** Lange nach Einsetzen des Randeinflusses nähert sich die Ableitung an einem undurchlässigen Rand dem Wert $2d_\infty$ und an einem Festpotenzialrand dem Wert null. Wer auf das verdoppelte Plateau die Formel für den unbegrenzten Grundwasserleiter anwendet, erhält nur die Hälfte der tatsächlichen Transmissivität. Liegen die Fließphasen zeitlich dicht beieinander, kann das Plateau der unbeeinflussten radialen Strömung vollständig verdeckt sein.

<!-- guide -->
**Auslegung der Angaben im Leitfaden.** Abbildung 15 zeigt einen 10 m mächtigen Grundwasserleiter mit einer Blockgröße von 0,5 m. Die hydraulische Durchlässigkeit des Kluftsystems beträgt 0,01 m/s, sein spezifischer Speicherkoeffizient $10^{-6}$ m$^{-1}$. Die Messstelle liegt 10 m vom Förderbrunnen entfernt. Die Förderrate beträgt 2 L/s. Filterrohr und Vollrohr haben jeweils einen Radius von 0,1 m. Den Diagrammen liegen $T=0.1$ m²/s und $S_{\rm fr}=10^{-5}$ zugrunde. Für die Matrix sind $K_m=10^{-5}$ m/s und $S_{s,m}=0.01$ m$^{-1}$ voreingestellt. Daraus ergeben sich $S_m=0.1$ und $\tau=62.5$ s.

- Die Skizze zeigt quadratische Blöcke. Die Diffusion in äquivalenten Kugeln mit 0,25 m Radius bildet die dargestellten Absenkungen gut nach. Diese Geometrie ist eine aus den Kurven abgeleitete Annahme. Im interaktiven Kluftnetzwerk stehen auch Platten zur Wahl.
- In Abbildung 17 sind die Speicherwerte je Meter angegeben. Die Berechnung verwendet für diese Eingabewerte daher den **spezifischen Speicherkoeffizienten**.
- Der Leitfaden verwendet ähnliche Symbole für Kluftspeicherung, Kluftskin und Brunnenskin. Gleichung 55 und der Ansatz von Moench beziehen sich auf unterschiedliche Längen und Durchlässigkeiten. Die Beispiele übernehmen die dimensionslosen Kluftskinfaktoren direkt aus den Legenden.
- Die Bildunterschrift zu Abbildung 16 nennt $S_F=10$. Ein Skinfaktor von null am **Brunnen** ergibt eine bessere Übereinstimmung mit den Kurven. Vergleichen Sie beide Einstellungen. Die ideale Theis-Referenz vernachlässigt die Brunnenspeicherung. Die Kurve für isolierte Blöcke berücksichtigt sie.
- Zur Wahl stehen die Modellableitung und eine zentrierte Steigung über ±0,40 logarithmische Dekaden. Letztere nähert die Darstellung im Entwurf an. Der Entwurf nennt keine genaue Fensterbreite.
