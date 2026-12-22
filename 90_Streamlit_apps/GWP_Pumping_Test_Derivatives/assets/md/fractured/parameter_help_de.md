<!-- f_skin -->
Dimensionsloser Widerstand an der Grenzfläche zwischen Matrix und Kluft. Größere Werte verzögern die Matrixentwässerung. Null bedeutet ungehinderten Austausch. Der Brunnenskin $S_F$ wirkt an einer anderen Stelle.

<!-- km -->
Hydraulische Durchlässigkeit der Matrix $K_m$ in m/s. Der Regler zeigt den Zehnerlogarithmus, also bedeutet −5 einen Wert von $10^{-5}$ m/s. Größeres $K_m$ verkürzt die Diffusionszeit $a^2S_{s,m}/K_m$.

<!-- ssm -->
Spezifischer Speicherkoeffizient der Matrix $S_{s,m}$ in m⁻¹, als Zehnerlogarithmus eingegeben. Es gilt $S_m=bS_{s,m}$. Größere Werte erhöhen bei sonst gleichen Parametern das Speichervermögen und die Diffusionszeit.

<!-- Q -->
Konstante Förderrate in L/s, für die Berechnung in m³/s umgerechnet. Absenkung und Ableitung nehmen proportional zu $Q$ zu.

<!-- b -->
Gesättigte Mächtigkeit in m. Der Brunnen erschließt den Grundwasserleiter vollständig. Es gelten $T=Kb$, $S_{\rm fr}=bS_{s,f}$ und $S_m=bS_{s,m}$.

<!-- size -->
Volle Blockgröße $2a$ in m. Für Kugeln den Durchmesser, für Platten die Dicke eingeben. Verdoppeln vervierfacht die Diffusionszeit bei festem $K_m$ und $S_{s,m}$.

<!-- K -->
Effektive Durchlässigkeit des verbundenen Kluftnetzes in m/s, als Zehnerlogarithmus eingegeben. Sie bestimmt $T=Kb$. Bei festem $Q$ und $b$ senkt größeres $K$ das radiale Plateau ohne Randeinfluss.

<!-- ssf -->
Spezifischer Kluftspeicherkoeffizient in m⁻¹, als Zehnerlogarithmus eingegeben. Es gilt $S_{\rm fr}=bS_{s,f}$. Er beeinflusst die frühe Reaktion vor Einsetzen eines wesentlichen Matrixzustroms.

<!-- blocks -->
Äquivalente Diffusionsgeometrie der Matrix. Kugeln verwenden den Radius $a$, Platten die halbe Dicke $a$. In beiden Fällen trägt das Kluftnetz die regionale Strömung.

<!-- location -->
Ort der Absenkungsmessung. Im Förderbrunnen gilt der Radius $r_w$ und Brunnenskin kann die Absenkung erhöhen. Für eine Messstelle den Abstand zum Förderbrunnen angeben.

<!-- boundary -->
Eine geradlinige äußere Grenze. Ein undurchlässiger Rand kann die späte Ableitung verdoppeln. Ein Festpotenzialrand kann sie gegen null führen. Ohne Rand ist der Grundwasserleiter seitlich unbegrenzt.

<!-- r -->
Radialer Abstand vom Mittelpunkt des Förderbrunnens in m. Bei endlichem Radius muss die Messstelle außerhalb des Filters liegen. Zwischen Brunnen und Rand muss der Abstand kleiner als $D$ sein.

<!-- position -->
Lage zur geradlinigen Grenze. Der Abstand zum Spiegelbrunnen beträgt je nach Auswahl $2D-r$, $2D+r$ oder $\sqrt{4D^2+r^2}$. Der schematische Schnitt zeigt die seitliche Grenze nicht.

<!-- finite -->
Endlichen Filterradius und optionale Brunnenspeicherung berücksichtigen. Ausgeschaltet gilt eine ideale Liniensenke ohne Brunnenspeicherung und Brunnenskin.

<!-- rw -->
Filterradius $r_w$ in m. Es ist der halbe Durchmesser. Er definiert den Kontakt zum Grundwasserleiter und den Auswertungspunkt für die Absenkung im Förderbrunnen.

<!-- rc -->
Wirksamer Speicherradius des Brunnenrohrs in m. Der Brunnenspeicherkoeffizient ist $C_w=\pi r_c^2$ in m². Null schaltet die Speicherung aus. Ein größerer Radius kann die frühe Speicherphase verlängern.

<!-- well_skin -->
Dimensionsloser Widerstand am Brunnenfilter. Bei konstantem Zustrom erhöht er die Absenkung im Förderbrunnen um $QS_F/(2\pi T)$. Mit Brunnenspeicherung verändert er auch den zeitlichen Zustrom.

<!-- D -->
Senkrechter Abstand vom Förderbrunnen zum Rand in m. Für einen Brunnen mit endlichem Radius mindestens $10r_w$ verwenden. Liegt die Messstelle zwischen Brunnen und Rand, muss zusätzlich $D>r$ gelten.

<!-- reference -->
Vergleich mit Theis bei Kluft- oder Gesamtspeicherung oder mit demselben Kluftnetz ohne Rand. Theis enthält keine Brunnenspeicherung und keinen Brunnenskin. Das unbegrenzte Kluftnetz behält die Brunneneinstellungen bei.

<!-- semilog -->
Lineare vertikale Achse bei logarithmischer Zeit. Dies ändert nur die Darstellung. Eine logarithmische Vertikalachse hebt frühe Reaktionen hervor, kann aber keine Werte kleiner oder gleich null zeigen.

<!-- end -->
Zeit seit Pumpbeginn in s. Ein längeres Darstellungsintervall kann Matrixausgleich oder Randeinflüsse sichtbar machen. Es ändert keine hydraulischen Parameter.

<!-- series -->
Wählen, welche Matrixeigenschaft zwischen den Leitfadenkurven variiert. Alle anderen Werte stehen im Modell-Expander. Matrixspeicherung bezeichnet hier den spezifischen Speicherkoeffizienten in m⁻¹.

<!-- derivative_window -->
Modell berechnet $ds/d\ln t$ direkt. ±0,40 Dekaden verwendet eine zentrierte Steigung über insgesamt 0,80 logarithmische Dekaden und glättet Merkmale. Das Fenster dient der Veranschaulichung, da der Leitfaden seine genaue Breite nicht nennt.

<!-- guide_skin -->
Brunnenskin $S_F$ wirkt getrennt vom Kluftskin $s_f$. Die Bildunterschrift nennt 10, null passt besser zu den dargestellten Kurven. Beide Fälle berücksichtigen die Brunnenspeicherung. Vergleichen Sie die frühe Reaktion.

<!-- cases -->
Eine oder mehrere Kurven wählen. Die ausgewählten Werte stehen beim Modellbild. Abgedichtet bedeutet keinen Matrixaustausch, entsprechend $s_f\to\infty$. Die Theis-Referenz bleibt sichtbar.

<!-- vf_location -->
W liegt in der Kluftmitte, A in Streichrichtung, B senkrecht dazu. Eigene Geometrie erlaubt variablen Abstand und Winkel. Alle Fälle setzen gleichmäßigen Zustrom je Kluftlänge voraus.

<!-- lengths -->
Halbe Kluftlängen $L'$ in m wählen. Die Gesamtlänge ist $2L'$. In der Kluftmitte enthält die Zeitskala $S(L')^2/T$. Länge und Speicherkoeffizient lassen sich aus dieser Kurve allein nicht getrennt bestimmen.

<!-- L -->
Halbe Kluftlänge in m. Die Kluft reicht von $-L'$ bis $L'$. Bei A/B ändern sich alle Messabstände mit $L'$ bei festen Verhältnissen. Bei Eigene Geometrie wird der Abstand unabhängig eingegeben.

<!-- ratio -->
Abstand der Theis-Referenz wählen, $r=(r/L')L'$. Dies ändert nur die Referenzkurve. Vergleichen Sie mit der Kluftkurve beim selben Verhältnis.

<!-- vf_r -->
Abstand vom Förderbrunnen in der Kluftmitte in m. Die Theis-Referenz nutzt denselben Abstand. Bei Winkel null und $r\le L'$ liegt der Punkt auf der idealisierten Kluft.

<!-- angle -->
Winkel zur Streichrichtung der Kluft. Null liegt entlang der Kluft, 90° senkrecht dazu. Drehen bei festem Abstand ändert die Kluftreaktion, die Theis-Referenz bleibt gleich.

<!-- derived -->
**Abgeleitete Größen.** $T=Kb$ ist die Transmissivität des Kluftnetzes in m²/s. $S_{\rm fr}$ und $S_m$ sind die dimensionslosen Speicherkoeffizienten von Klüften und Matrix. $\tau=a^2S_{s,m}/K_m$ ist die Matrixdiffusionszeit in s. Sie entspricht nicht genau dem Zeitpunkt des Ableitungsminimums. $s(t)$ bezeichnet die Absenkung in m.

<!-- vertical_fixed -->
**Feste Leitfadenwerte.** $Q$ ist die Förderrate, $b$ die gesättigte Mächtigkeit, $T$ die Transmissivität und $K=T/b$ die hydraulische Durchlässigkeit. $S$ ist der dimensionslose Speicherkoeffizient. $r_w=0.1$ m gilt nur für die Theis-Referenz am Förderbrunnen. Das ideale Kluftmodell verwendet dort $r=0$ ohne Brunnenspeicherung und Brunnenskin. $s(t)$ ist die Absenkung.

<!-- show_s -->
Absenkung ein- oder ausblenden. Dies ändert nur die Darstellung.

<!-- show_d -->
Logarithmische Ableitung und Referenzplateau der radialen Strömung ein- oder ausblenden. Die Berechnung bleibt gleich.

<!-- vf_T -->
Transmissivität des Aquifers in m²/s als Zehnerlogarithmus. Sie beeinflusst Amplitude und zeitlichen Verlauf.

<!-- vf_S -->
Dimensionsloser Speicherkoeffizient als Zehnerlogarithmus. Höhere Werte verzögern die Reaktion bei gleicher Transmissivität und Geometrie.

<!-- vf_b -->
Gesättigte Mächtigkeit in m. Transmissivität und Speicherkoeffizient werden hier unabhängig eingegeben. Die Mächtigkeit ändert die angezeigte Durchlässigkeit T/b, bei festem T und S aber nicht die Reaktion.

<!-- vf_length -->
Halbe Kluftlänge in m; die Gesamtlänge ist doppelt so groß. Der Beobachtungsabstand ist unabhängig. Deaktiviert, wenn die Parameterstudie mehrere Längen vorgibt.

<!-- vf_rw -->
Radius ausschließlich für die Theis-Referenz am Förderbrunnen. Die Kluftantwort wird in der Mitte ohne Brunnenspeicherung oder Brunnenskin berechnet.

<!-- vf_reference -->
Theis dient als unbegrenzte radiale Referenz mit gleichem Q, T und S. Am Beobachtungspunkt gilt derselbe Abstand, am Förderbrunnen der angegebene Referenzradius.

<!-- vf_vary -->
Eine Größe variieren, die übrigen festhalten. Bei Variation der Kluftlänge bleibt der physische Beobachtungsabstand gleich. Abstandsstudien verwenden r/L′ bei fester halber Kluftlänge.

<!-- vf_ratios -->
Beobachtungsabstände als Vielfache der festen halben Kluftlänge auswählen. Der Theis-Vergleich nutzt den separat gewählten Referenzabstand.

<!-- vf_assumptions -->
**Kluft mit gleichmäßigem Zufluss.** Der Zufluss je Längeneinheit ist konstant; die Druckhöhe entlang der Kluft kann variieren. Brunnenspeicherung und Brunnenskin fehlen. Dies unterscheidet sich von der unendlich leitfähigen Kluft im AQTESOLV-Katalog. Die Mächtigkeit ergibt K = T/b; der Referenzradius beeinflusst nur Theis.


<!-- vf_boundary -->
Ein gerader Rand wird durch eine gespiegelte Kluft abgebildet. Gleichsinnige Entnahme ergibt einen undurchlässigen Rand; gegensinnige Einspeisung hält die Ausgangshöhe. Brunnenspeicherung und Skin bleiben ausgeschlossen.

<!-- vf_D -->
Senkrechter Abstand von W zum Rand [m]. Die gesamte Kluft und alle gewählten Beobachter müssen im Grundwasserleiter liegen. Ungültige Geometrie wird gemeldet und nicht stillschweigend geändert.

<!-- vf_normal -->
Winkel α der äußeren Randnormalen, gegen den Uhrzeigersinn ab dem Kluftstreichen. Bei 0° steht der Rand senkrecht zur Kluft, bei 90° parallel. Auch der Beobachtungswinkel θ wird ab dem Kluftstreichen gemessen.

<!-- vf_boundary_note -->
Der gewählte Rand gilt für alle Kluftkurven. Die graue Theis-Kurve und Q/(4πT) bleiben unbegrenzte Referenzen. Ein Sperrrand kann die späte Ableitung verdoppeln; am Festpotenzialrand geht sie gegen null.

<!-- vf_plan -->
Draufsicht des ersten gewählten Falls. Dicke Linie: Kluft; gestrichelte Linie: Rand. D wird entlang der äußeren Normalen gemessen. W ist der Pumpbrunnen, O der Beobachter.
