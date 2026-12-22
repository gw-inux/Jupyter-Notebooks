<!-- equations -->
L’aquifère captif est homogène à l’échelle de l’essai. Le puits le traverse sur toute son épaisseur et prélève de l’eau à un débit positif constant. La matrice alimente les fractures localement. Seul le réseau de fractures assure l’écoulement régional. Cette approximation suppose que le volume représentatif contient de nombreuses fractures. Si un seul chemin d’écoulement domine, il faut adopter une autre géométrie.

La transmissivité vaut

$$
T=Kb
$$

où $K$ est la conductivité hydraulique effective du réseau de fractures. Les coefficients d’emmagasinement spécifique $S_{s,f}$ et $S_{s,m}$ s’expriment en m$^{-1}$. Leur multiplication par l’épaisseur saturée $b$ donne les coefficients d’emmagasinement sans dimension $S_{\rm fr}$ et $S_m$. En désignant par $a$ le rayon des sphères ou la demi-épaisseur des plaques et par $K_m$ la conductivité hydraulique de la matrice, on définit

$$
\tau=\frac{a^2 S_{s,m}}{K_m},\qquad z=\sqrt{p\tau}
$$

où $p$ est la variable de Laplace en s$^{-1}$. Le facteur de skin sans dimension des fractures $s_f$ traduit le retard des échanges à l’interface. Selon la convention de Moench

$$
s_f=K_m\delta/(K_{\rm skin}a)
$$

pour une couche d’interface d’épaisseur $\delta$ et de conductivité hydraulique $K_{\rm skin}$. Saisissez directement $s_f$. Un facteur de skin distinct, $S_F$, s’applique à la crépine du puits.

Pour les sphères équivalentes, on pose

$$
n=3,\qquad v=z\coth z-1
$$

Pour les plaques, on pose

$$
n=1,\qquad v=z\tanh z
$$

La réponse moyenne de la matrice rapportée à celle des fractures s’écrit

$$
H(p)=\frac{nv}{z^2(1+s_f v)}
$$



$$
\lambda^2=\frac{p}{T}\left[S_{\rm fr}+S_mH(p)\right]
$$

Pour un puits de rayon nul dans un aquifère infini

$$
\bar s(r,p)=QK_0(\lambda r)/(2\pi T p)
$$

Les symboles $K_0$ et $K_1$ désignent les fonctions de Bessel modifiées de seconde espèce. Pour un puits de rayon fini, on définit

$$
A(r)=\frac{K_0(\lambda r)}{\lambda r_w K_1(\lambda r_w)}
$$



$$
W_p=A(r_w)+S_F
$$

On utilise

$$
G=A(r)
$$

au piézomètre et

$$
G=W_p
$$

au puits de pompage. Le coefficient de capacité du puits vaut

$$
C_w=\pi r_c^2
$$

La réponse à un échelon de débit s’écrit

$$
\bar s(p)=\frac{Q}{2\pi T p}\frac{G}{1+pC_w W_p/(2\pi T)}
$$

L’application calcule numériquement les transformées de Laplace inverses de $\bar s$ et de $p\bar s$ puis multiplie le second résultat par le temps pour obtenir $d$. Cette méthode évite de dériver des courbes de modèle échantillonnées en peu de points. Les exemples du guide proposent aussi une fenêtre logarithmique de largeur finie pour illustrer l’effet du traitement sur le minimum apparent.

**Quelle est l’influence des paramètres ?** Une augmentation de $S_m$ accroît le volume d’eau mobilisable et, à géométrie et conductivité constantes, allonge le temps de diffusion. Une baisse de $K_m$ ou une hausse du facteur de skin des fractures retarde les échanges. Une forte résistance peut séparer deux périodes d’écoulement radial. À la limite, si les blocs sont parfaitement étanches, seul l’emmagasinement des fractures intervient dans la réponse de l’aquifère. Un puits de rayon fini peut encore retarder le signal. Lorsque les échanges sont très rapides, les deux compartiments réagissent ensemble. Plusieurs combinaisons de taille des blocs, de conductivité hydraulique et d’emmagasinement peuvent donner la même valeur de $\tau$.

<!-- boundaries -->
**Limite interne.** Lorsque l’eau pompée provient d’abord de la réserve du puits, le rabattement vaut approximativement

$$
s=Qt/(\pi r_c^2)
$$

d’où

$$
d\approx s
$$

Au puits de pompage, un effet de skin constant agissant seul augmente le rabattement de

$$
Q S_F/(2\pi T)
$$

sans modifier la dérivée. En présence d’un effet de capacité, cette même résistance modifie l’évolution temporelle du débit entrant et peut aussi influer sur la réponse au piézomètre.

**Limite externe.** Les modèles permettent de représenter une limite rectiligne qui délimite un demi-plan. La distance perpendiculaire du puits à la limite vaut $D$. On ajoute un puits image de même signe pour une limite imperméable et de signe opposé pour une limite à charge imposée. Pour un point situé entre le puits et la limite, la distance au puits image vaut

$$
2D-r
$$

Elle vaut

$$
2D+r
$$

du côté opposé et

$$
\sqrt{4D^2+r^2}
$$

lorsque le point est situé sur la parallèle à la limite passant par le puits. Dans le modèle à fracture unique, la réflexion porte sur le segment entier, y compris son orientation.

Pour le réseau de fractures, le terme image intervient dans la réponse de l’aquifère au piézomètre et dans l’impédance du puits de pompage avant le calcul du bilan d’eau dans le tubage. Pour un puits de rayon nul, la méthode des images est exacte sous les hypothèses indiquées. Pour un puits de rayon fini, le calcul suppose que la contribution du puits image à la charge est presque uniforme sur toute la crépine. La distance $D$ doit atteindre au moins dix fois le rayon de la crépine. Cette précaution géométrique ne garantit aucune borne sur l’erreur numérique.

**Vérifiez le plateau.** Longtemps après l’apparition des effets de limite, la dérivée tend vers $2d_\infty$ pour une limite imperméable et vers zéro pour une limite à charge imposée. Appliquer la formule de l’aquifère infini au plateau doublé donnerait la moitié de la transmissivité réelle. Des régimes d’écoulement très rapprochés dans le temps peuvent masquer entièrement le plateau sans influence des limites.

<!-- guide -->
**Interprétation du guide.** La figure 15 représente un aquifère de 10 m d’épaisseur, des blocs de 0,5 m, un réseau de fractures de conductivité hydraulique 0,01 m/s et d’emmagasinement spécifique $10^{-6}$ m$^{-1}$ ainsi qu’un point d’observation à 10 m du puits. Le débit de pompage est de 2 L/s. La crépine et le tubage ont chacun un rayon de 0,1 m. Les graphiques utilisent $T=0.1$ m²/s et $S_{\rm fr}=10^{-5}$. Les propriétés par défaut de la matrice sont $K_m=10^{-5}$ m/s et $S_{s,m}=0.01$ m$^{-1}$. On obtient ainsi $S_m=0.1$ et $\tau=62.5$ s.

- Le schéma représente des blocs carrés. La diffusion dans des sphères équivalentes de 0,25 m de rayon reproduit fidèlement les rabattements représentés. Cette géométrie est déduite des courbes. L’expérience sur le réseau permet également de choisir des plaques.
- La figure 17 indique les valeurs d’emmagasinement par mètre. Les calculs utilisent donc l’**emmagasinement spécifique** comme donnée d’entrée pour cette figure.
- Le guide emploie des symboles voisins pour l’emmagasinement des fractures, le skin des fractures et celui du puits de pompage. L’équation 55 et la formulation de Moench utilisent des conventions différentes pour la longueur et la conductivité hydraulique. Les exemples reprennent directement les facteurs de skin sans dimension de l’interface indiqués dans les légendes.
- La légende de la figure 16 indique $S_F=10$. Un facteur de skin nul au **puits** reproduit mieux les courbes représentées. Comparez les deux réglages. La référence idéale de Theis néglige l’effet de capacité du puits. La courbe des blocs étanches le conserve.
- Vous pouvez choisir la dérivée du modèle ou une pente centrée sur une fenêtre de ±0,40 décade logarithmique. Cette seconde option reproduit approximativement l’allure des graphiques du projet de guide, qui ne précise pas la largeur exacte de la fenêtre.
