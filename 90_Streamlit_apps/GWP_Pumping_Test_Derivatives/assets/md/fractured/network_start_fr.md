<!-- orientation -->
Dans une roche fracturée, un puits peut capter l’eau d’un réseau de fractures interconnectées ou d’une seule fracture dominante. Dans les deux cas, la dérivée peut tendre vers le même plateau d’écoulement radial. Les réponses aux temps courts et intermédiaires peuvent pourtant être très différentes.

#### 💡 Motivation – D’où vient l’eau pompée ?

Imaginez que la courbe de rabattement s’aplatisse alors que le débit de pompage reste constant. L’eau emmagasinée dans la matrice rocheuse commence peut-être à alimenter les fractures. Un cours d’eau proche pourrait lui aussi ralentir le rabattement. Quelle partie de la courbe de la dérivée vous aiderait à départager ces deux hypothèses ?

#### 🎯 Objectifs d’apprentissage

À l’issue de cette section, vous devriez pouvoir

- distinguer un minimum dû aux échanges avec la matrice d’une pente de ½ caractéristique de l’écoulement linéaire vers une fracture verticale,
- prévoir comment la conductivité hydraulique et l’emmagasinement spécifique de la matrice ainsi que la résistance à l’interface des fractures influencent la dérivée,
- repérer une période d’écoulement radial permettant d’estimer la transmissivité et expliquer comment une limite hydraulique peut biaiser cette estimation.

#### 💧 Comment allons-nous atteindre ces objectifs ?

Modifiez une seule propriété du réseau de fractures à la fois, comparez les exemples recalculés à partir du *PV Leitfaden*, puis déplacez un piézomètre autour d’une fracture verticale isolée. Prenez pour référence la courbe de Theis à la même distance du puits de pompage.

<!-- intro -->
La dérivée logarithmique

$$
d=\mathrm{d}s/\mathrm{d}\ln t
$$

mesure la variation du rabattement $s$ par unité de variation du logarithme népérien du temps. Dans un aquifère captif pompé à débit constant $Q$, l’écoulement radial produit un plateau à

$$
d_\infty=Q/(4\pi T)
$$

Avant de répondre aux premières questions, réfléchissez aux aspects de ce résultat qui dépendent de la géométrie de l’écoulement.

<!-- principles -->
**Fractures interconnectées.** L’eau parvient au puits par le réseau de fractures. Elle provient d’abord des réserves du réseau lui-même. À mesure que la charge hydraulique baisse dans les fractures, les blocs de matrice moins perméables libèrent de l’eau. Le rabattement augmente plus lentement et sa dérivée peut passer par un minimum. Une fois l’équilibre atteint, les deux compartiments contribuent au débit. En l’absence d’effets de limite, la dérivée rejoint le plateau d’écoulement radial.

**Fracture verticale isolée.** Au voisinage d’une longue fracture, l’eau peut rejoindre les deux faces suivant des trajectoires presque parallèles. Au milieu de la fracture, le rabattement aux temps courts est proportionnel à $\sqrt{t}$. En représentation bilogarithmique, le rabattement et sa dérivée ont alors une pente de $1/2$, avec

$$
d=s/2
$$

L’écoulement devient radial lorsque la longueur de la fracture devient faible par rapport à la distance parcourue par la perturbation de pression.

Un minimum ne suffit pas à identifier un réseau de fractures. Dans une nappe libre, un drainage retardé peut produire une courbe semblable. Vérifiez le contexte géologique, l’équipement du puits et les réponses aux autres points d’observation.

<!-- progress -->
Avant de modifier les paramètres, prévoyez comment évoluera le minimum si la matrice libère l’eau plus lentement.

<!-- application -->
Pour analyser votre propre essai de pompage, consultez la section **Dérivées avec données mesurées**.

<!-- closing -->
Comparez les deux géométries et déterminez dans quelles circonstances une limite pourrait masquer le plateau d’écoulement radial. Appuyez-vous sur les explications des réponses pour vérifier votre raisonnement.

<!-- exchange_caption -->
Schéma : l’eau quitte les blocs à travers la résistance d’interface, rejoint les fractures connectées puis W. La dimension du bloc est 2a. Les effets de peau de fracture et de puits agissent à des interfaces différentes ; les flèches sont conceptuelles.

<!-- boundary_caption -->
À gauche : le pompage associe l’apport de l’aquifère et le déstockage du tubage ; l’effet de peau agit à la crépine. À droite : le puits image a le même signe à une limite imperméable et le signe opposé à une limite à charge imposée. O est entre puits et limite. Sans échelle.
