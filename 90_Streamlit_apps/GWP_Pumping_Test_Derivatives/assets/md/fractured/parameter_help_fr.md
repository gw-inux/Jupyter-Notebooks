<!-- f_skin -->
Résistance sans dimension à l’interface matrice–fracture. Une valeur élevée retarde le drainage matriciel. Zéro permet un échange sans résistance. Le skin du puits $S_F$ agit à une autre interface.

<!-- km -->
Conductivité hydraulique matricielle $K_m$ en m/s. Le curseur affiche son logarithme décimal, donc −5 signifie $10^{-5}$ m/s. Augmenter $K_m$ réduit le temps de diffusion $a^2S_{s,m}/K_m$.

<!-- ssm -->
Emmagasinement spécifique matriciel $S_{s,m}$ en m⁻¹, saisi en logarithme décimal. Le coefficient d’emmagasinement est $S_m=bS_{s,m}$. Une valeur élevée augmente le stockage et le temps de diffusion si les autres paramètres sont fixes.

<!-- Q -->
Débit constant de prélèvement en L/s, converti en m³/s pour le calcul. Rabattement et dérivée augmentent proportionnellement à $Q$.

<!-- b -->
Épaisseur saturée en m. Le puits traverse entièrement l’aquifère. Elle détermine $T=Kb$, $S_{\rm fr}=bS_{s,f}$ et $S_m=bS_{s,m}$.

<!-- size -->
Dimension totale du bloc $2a$ en m. Utiliser le diamètre de la sphère ou l’épaisseur de la plaque. La doubler quadruple le temps de diffusion à $K_m$ et $S_{s,m}$ constants.

<!-- K -->
Conductivité effective du réseau connecté en m/s, saisie en logarithme décimal. Elle détermine $T=Kb$. À $Q$ et $b$ fixes, augmenter $K$ abaisse le palier radial sans influence des limites.

<!-- ssf -->
Emmagasinement spécifique des fractures en m⁻¹, saisi en logarithme décimal. Le coefficient est $S_{\rm fr}=bS_{s,f}$. Il influence la réponse initiale avant que le drainage matriciel devienne important.

<!-- blocks -->
Géométrie équivalente de diffusion matricielle. Les sphères utilisent le rayon $a$, les plaques la demi-épaisseur $a$. Le réseau conduit l’écoulement régional dans les deux cas.

<!-- location -->
Choisir le point de mesure. Dans le puits pompé, le rayon est $r_w$ et le skin peut accroître le rabattement. Pour un piézomètre, préciser sa distance au puits.

<!-- boundary -->
Une seule limite rectiligne. Une limite imperméable peut doubler la dérivée tardive. Une charge imposée peut la réduire à zéro. Sans limite, l’aquifère a une extension latérale infinie.

<!-- r -->
Distance radiale au centre du puits en m. Pour un puits de rayon fini, le piézomètre doit être hors de la crépine. Entre puits et limite, la distance doit être inférieure à $D$.

<!-- position -->
Position par rapport à la limite rectiligne. La distance au puits image vaut respectivement $2D-r$, $2D+r$ ou $\sqrt{4D^2+r^2}$. La coupe schématique ne montre pas la limite latérale.

<!-- finite -->
Inclure le rayon fini de la crépine et le stockage éventuel dans le tubage. Désactivé, le puits est un puits idéal de rayon nul sans stockage ni skin.

<!-- rw -->
Rayon de la crépine $r_w$ en m, égal à la moitié du diamètre. Il définit le contact avec l’aquifère et le point de calcul du rabattement dans le puits.

<!-- rc -->
Rayon effectif de stockage du tubage en m. Le coefficient vaut $C_w=\pi r_c^2$ en m². Zéro désactive le stockage. Un rayon supérieur peut prolonger cette réponse initiale.

<!-- well_skin -->
Résistance sans dimension à la crépine. À débit entrant constant, elle ajoute $QS_F/(2\pi T)$ au rabattement dans le puits. Avec le stockage du tubage, elle modifie aussi l’évolution du débit entrant.

<!-- D -->
Distance perpendiculaire du puits à la limite en m. Pour un puits de rayon fini, utiliser au moins $10r_w$. Si le piézomètre est entre puits et limite, il faut aussi $D>r$.

<!-- reference -->
Comparer à Theis avec l’emmagasinement des fractures ou total, ou au même réseau sans limite. Theis ne comporte ni stockage ni skin du puits. Le réseau illimité conserve les réglages du puits.

<!-- semilog -->
Axe vertical linéaire et temps logarithmique. Seul l’affichage change. Un axe vertical logarithmique met en évidence les réponses initiales mais ne représente pas les valeurs nulles ou négatives.

<!-- end -->
Temps écoulé depuis le début du pompage en s. Prolonger l’intervalle peut révéler l’équilibre matriciel ou l’influence des limites. Aucun paramètre hydraulique ne change.

<!-- series -->
Choisir la propriété matricielle qui varie entre les courbes du guide. Les autres valeurs figurent dans le panneau du modèle. Ici, le stockage matriciel est l’emmagasinement spécifique en m⁻¹.

<!-- derivative_window -->
Modèle calcule directement $ds/d\ln t$. ±0,40 décade utilise une pente centrée sur 0,80 décade logarithmique et lisse les détails. Cette fenêtre est illustrative, le guide n’en précisant pas la largeur exacte.

<!-- guide_skin -->
Le skin du puits $S_F$ est distinct du skin de fracture $s_f$. La légende indique 10, mais zéro reproduit mieux les courbes. Les deux incluent le stockage du puits. Comparer la réponse initiale.

<!-- cases -->
Choisir une ou plusieurs courbes. Les valeurs choisies figurent avec le schéma. Étanche signifie absence d’échange, limite $s_f\to\infty$. La référence de Theis reste visible.

<!-- vf_location -->
W est au centre, A dans la direction de la fracture et B perpendiculairement. Géométrie libre permet de varier distance et angle. Tous les cas supposent un débit entrant uniforme par unité de longueur.

<!-- lengths -->
Choisir les demi-longueurs $L'$ en m. La longueur totale est $2L'$. Au centre, l’échelle de temps contient $S(L')^2/T$, donc cette seule courbe ne sépare pas longueur et emmagasinement.

<!-- L -->
Demi-longueur en m. La fracture s’étend de $-L'$ à $L'$. Dans A/B les distances varient avec $L'$ à rapports fixes. En Géométrie libre, la distance est indépendante.

<!-- ratio -->
Choisir la distance de référence de Theis, $r=(r/L')L'$. Seule la référence change. La comparer à la courbe de fracture au même rapport.

<!-- vf_r -->
Distance au puits central en m. Theis utilise la même distance. À angle nul et $r\le L'$, le point est sur la fracture idéale.

<!-- angle -->
Angle depuis la direction de la fracture. Zéro est parallèle, 90° perpendiculaire. Tourner à distance fixe change la réponse de la fracture, tandis que Theis reste identique.

<!-- derived -->
**Paramètres calculés.** $T=Kb$ est la transmissivité du réseau en m²/s. $S_{\rm fr}$ et $S_m$ sont les coefficients sans dimension d’emmagasinement des fractures et de la matrice. $\tau=a^2S_{s,m}/K_m$ est le temps de diffusion en s. Il ne donne pas l’instant exact du minimum de la dérivée. $s(t)$ désigne le rabattement en m.

<!-- vertical_fixed -->
**Valeurs fixes du guide.** $Q$ est le débit, $b$ l’épaisseur saturée, $T$ la transmissivité et $K=T/b$ la conductivité hydraulique. $S$ est le coefficient d’emmagasinement sans dimension. $r_w=0.1$ m sert uniquement pour Theis au puits. Le modèle idéal de fracture utilise ici $r=0$ sans stockage ni skin du puits. $s(t)$ est le rabattement.

<!-- show_s -->
Affiche ou masque le rabattement. Seul le graphique change.

<!-- show_d -->
Affiche ou masque la dérivée logarithmique et le palier radial de référence. Le calcul reste identique.

<!-- vf_T -->
Transmissivité de l’aquifère en m²/s, saisie en logarithme décimal. Elle agit sur l’amplitude et les temps de réponse.

<!-- vf_S -->
Coefficient d’emmagasinement sans dimension, en logarithme décimal. Son augmentation retarde la réponse à transmissivité et géométrie constantes.

<!-- vf_b -->
Épaisseur saturée en m. Transmissivité et emmagasinement sont saisis indépendamment : l’épaisseur change la conductivité affichée T/b, mais pas la réponse à T et S constants.

<!-- vf_length -->
Demi-longueur de fracture en m ; la longueur totale est le double. La distance d’observation est indépendante. Désactivée lorsque l’étude fournit plusieurs longueurs.

<!-- vf_rw -->
Rayon utilisé uniquement pour la référence de Theis au puits. La réponse de la fracture est calculée au centre, sans stockage ni effet de peau du puits.

<!-- vf_reference -->
Theis est la référence radiale illimitée avec les mêmes Q, T et S. La distance est identique à l’observateur ; au puits, le rayon de référence indiqué est utilisé.

<!-- vf_vary -->
Faites varier une propriété en fixant les autres. La variation de longueur conserve la distance physique de l’observateur. Les études de distance utilisent r/L′ à demi-longueur fixe.

<!-- vf_ratios -->
Choisissez les distances comme multiples de la demi-longueur fixe. La comparaison de Theis utilise la distance de référence sélectionnée séparément.

<!-- vf_assumptions -->
**Fracture à flux uniforme.** Le débit entrant par unité de longueur est constant ; la charge peut varier le long de la fracture. Stockage et effet de peau du puits sont exclus. Ce modèle diffère de la fracture à conductivité infinie du catalogue AQTESOLV. L’épaisseur donne K = T/b ; le rayon de référence affecte uniquement Theis.


<!-- vf_boundary -->
Une limite rectiligne est représentée par une fracture réfléchie. Un prélèvement de même signe impose un flux nul ; une injection opposée maintient la charge initiale. Stockage et peau du puits restent exclus.

<!-- vf_D -->
Distance perpendiculaire de W à la limite [m]. Toute la fracture et tous les observateurs doivent rester dans l’aquifère. Une géométrie invalide est signalée sans modification automatique.

<!-- vf_normal -->
Angle α de la normale extérieure, antihoraire depuis la direction de la fracture. À 0° la limite est perpendiculaire ; à 90° elle est parallèle. L’angle θ de l’observateur part aussi de la direction de la fracture.

<!-- vf_boundary_note -->
La limite s’applique à toutes les courbes de fracture. Theis en gris et Q/(4πT) restent des références illimitées. Une barrière peut doubler la dérivée tardive ; une charge imposée la fait tendre vers zéro.

<!-- vf_plan -->
Vue en plan du premier cas choisi. Trait épais : fracture ; pointillés : limite. D suit la normale extérieure. W est le puits pompé et O l’observateur.
