<!-- f_skin -->
Resistencia adimensional en la interfaz matriz–fractura. Un valor mayor retrasa el drenaje de la matriz. Cero permite el intercambio sin resistencia. El skin del pozo $S_F$ actúa en otra interfaz.

<!-- km -->
Conductividad hidráulica de la matriz $K_m$ en m/s. El control muestra el logaritmo decimal, por lo que −5 equivale a $10^{-5}$ m/s. Aumentar $K_m$ reduce el tiempo de difusión $a^2S_{s,m}/K_m$.

<!-- ssm -->
Almacenamiento específico de la matriz $S_{s,m}$ en m⁻¹, expresado como logaritmo decimal. El coeficiente de almacenamiento es $S_m=bS_{s,m}$. Valores mayores aumentan el almacenamiento y el tiempo de difusión si los demás parámetros se mantienen fijos.

<!-- Q -->
Caudal constante de extracción en L/s, convertido a m³/s para calcular. El descenso y la derivada aumentan proporcionalmente a $Q$.

<!-- b -->
Espesor saturado en m. El pozo penetra todo el acuífero. Determina $T=Kb$, $S_{\rm fr}=bS_{s,f}$ y $S_m=bS_{s,m}$.

<!-- size -->
Dimensión total del bloque $2a$ en m. Use el diámetro de la esfera o el espesor de la placa. Duplicarla cuadruplica el tiempo de difusión a $K_m$ y $S_{s,m}$ fijos.

<!-- K -->
Conductividad efectiva de la red conectada en m/s, expresada como logaritmo decimal. Determina $T=Kb$. A $Q$ y $b$ fijos, aumentar $K$ reduce la meseta radial sin efectos de límites.

<!-- ssf -->
Almacenamiento específico de las fracturas en m⁻¹, expresado como logaritmo decimal. El coeficiente es $S_{\rm fr}=bS_{s,f}$. Afecta a la respuesta inicial antes de que el drenaje de la matriz sea importante.

<!-- blocks -->
Geometría equivalente de difusión de la matriz. Las esferas usan el radio $a$ y las placas el semiespesor $a$. En ambos casos la red conduce el flujo regional.

<!-- location -->
Elija dónde medir el descenso. En el pozo bombeado se usa $r_w$ y el skin puede añadir descenso. En un pozo de observación indique su distancia al bombeo.

<!-- boundary -->
Un único límite rectilíneo. Un límite impermeable puede duplicar la derivada tardía. Una carga constante puede reducirla a cero. Sin límite el acuífero tiene extensión lateral infinita.

<!-- r -->
Distancia radial desde el centro del pozo en m. Para un pozo finito, el observador debe quedar fuera del filtro. Entre pozo y límite, la distancia debe ser menor que $D$.

<!-- position -->
Posición respecto al límite rectilíneo. La distancia al pozo imagen es, respectivamente, $2D-r$, $2D+r$ o $\sqrt{4D^2+r^2}$. El corte esquemático no muestra el límite lateral.

<!-- finite -->
Incluir el radio finito del filtro y el almacenamiento opcional en el pozo. Al desactivarlo se usa un sumidero lineal ideal sin almacenamiento ni skin del pozo.

<!-- rw -->
Radio del filtro $r_w$ en m, igual a la mitad del diámetro. Define el contacto con el acuífero y el punto de cálculo del descenso en el pozo.

<!-- rc -->
Radio efectivo de almacenamiento de la tubería en m. El coeficiente es $C_w=\pi r_c^2$ en m². Cero desactiva el almacenamiento. Un radio mayor puede prolongar esa respuesta inicial.

<!-- well_skin -->
Resistencia adimensional en el filtro. A flujo entrante constante añade $QS_F/(2\pi T)$ al descenso en el pozo. Con almacenamiento en el pozo cambia también la evolución del flujo entrante.

<!-- D -->
Distancia perpendicular del pozo al límite en m. Para un pozo finito use al menos $10r_w$. Si el observador queda entre pozo y límite, también se requiere $D>r$.

<!-- reference -->
Compare con Theis usando almacenamiento de fracturas o total, o con la misma red sin límite. Theis no incluye almacenamiento ni skin del pozo. La red ilimitada conserva los parámetros del pozo.

<!-- semilog -->
Eje vertical lineal con tiempo logarítmico. Solo cambia la representación. Los ejes verticales logarítmicos destacan respuestas tempranas, pero no muestran valores nulos o negativos.

<!-- end -->
Tiempo desde el inicio del bombeo en s. Ampliar el intervalo puede mostrar el equilibrio de la matriz o efectos de límites. No cambia ningún parámetro hidráulico.

<!-- series -->
Elija la propiedad de la matriz que varía en las curvas de la guía. Los demás valores figuran en el panel del modelo. Aquí almacenamiento de la matriz significa almacenamiento específico en m⁻¹.

<!-- derivative_window -->
Modelo calcula $ds/d\ln t$ directamente. ±0,40 décadas utiliza una pendiente centrada sobre 0,80 décadas logarítmicas y suaviza detalles. La ventana es ilustrativa porque la guía no especifica su amplitud exacta.

<!-- guide_skin -->
El skin del pozo $S_F$ se distingue del de fractura $s_f$. El pie indica 10, pero cero reproduce mejor las curvas. Ambos incluyen almacenamiento en el pozo. Compare la respuesta inicial.

<!-- cases -->
Elija una o varias curvas. Los valores elegidos aparecen junto al esquema. Sellado significa ausencia de intercambio, límite $s_f\to\infty$. La referencia de Theis permanece visible.

<!-- vf_location -->
W está en el centro, A según el rumbo y B perpendicular. Geometría propia permite variar distancia y ángulo. Todos los casos suponen entrada uniforme por unidad de longitud de fractura.

<!-- lengths -->
Seleccione semilongitudes $L'$ en m. La longitud total es $2L'$. En el centro la escala temporal contiene $S(L')^2/T$, de modo que esa curva sola no separa longitud y almacenamiento.

<!-- L -->
Semilongitud en m. La fractura abarca de $-L'$ a $L'$. En A/B las distancias cambian con $L'$ a razones fijas. En Geometría propia la distancia es independiente.

<!-- ratio -->
Elija la distancia de referencia de Theis, $r=(r/L')L'$. Solo cambia la referencia. Compárela con la curva de fractura de la misma razón.

<!-- vf_r -->
Distancia al pozo en el centro en m. Theis usa la misma distancia. Con ángulo cero y $r\le L'$, el punto está sobre la fractura ideal.

<!-- angle -->
Ángulo desde el rumbo de la fractura. Cero sigue la fractura y 90° es perpendicular. Girar a distancia fija cambia la respuesta de fractura, mientras Theis permanece igual.

<!-- derived -->
**Parámetros derivados.** $T=Kb$ es la transmisividad de la red en m²/s. $S_{\rm fr}$ y $S_m$ son los coeficientes adimensionales de almacenamiento de fracturas y matriz. $\tau=a^2S_{s,m}/K_m$ es el tiempo de difusión en s. No es el instante exacto del mínimo de la derivada. $s(t)$ representa el descenso en m.

<!-- vertical_fixed -->
**Valores fijos de la guía.** $Q$ es el caudal, $b$ el espesor saturado, $T$ la transmisividad y $K=T/b$ la conductividad hidráulica. $S$ es el coeficiente adimensional de almacenamiento. $r_w=0.1$ m se usa solo para Theis en el pozo. El modelo ideal de fractura usa allí $r=0$ sin almacenamiento ni skin del pozo. $s(t)$ es el descenso.

<!-- show_s -->
Muestra u oculta el descenso. Solo cambia el gráfico.

<!-- show_d -->
Muestra u oculta la derivada logarítmica y la meseta radial de referencia. El cálculo no cambia.

<!-- vf_T -->
Transmisividad del acuífero en m²/s, como logaritmo decimal. Controla la amplitud y los tiempos de respuesta.

<!-- vf_S -->
Coeficiente de almacenamiento adimensional, en logaritmo decimal. Al aumentarlo se retrasa la respuesta con transmisividad y geometría constantes.

<!-- vf_b -->
Espesor saturado en m. Transmisividad y almacenamiento son entradas independientes: el espesor cambia la conductividad mostrada T/b, no la respuesta con T y S constantes.

<!-- vf_length -->
Semilongitud de la fractura en m; la longitud total es el doble. La distancia de observación es independiente. Se desactiva si el estudio aporta varias longitudes.

<!-- vf_rw -->
Radio usado solo para la referencia de Theis en el pozo. La respuesta de la fractura se evalúa en su centro, sin almacenamiento ni skin del pozo.

<!-- vf_reference -->
Theis es la referencia radial ilimitada con los mismos Q, T y S. Usa la misma distancia para el observador y el radio indicado en el pozo.

<!-- vf_vary -->
Varíe una propiedad manteniendo las otras fijas. Al variar la longitud, la distancia física del observador no cambia. Los estudios de distancia usan r/L′ con semilongitud fija.

<!-- vf_ratios -->
Elija distancias como múltiplos de la semilongitud fija. La comparación de Theis usa la distancia de referencia elegida por separado.

<!-- vf_assumptions -->
**Fractura de flujo uniforme.** El flujo por unidad de longitud es constante; la carga puede variar a lo largo de la fractura. Se excluyen almacenamiento y skin del pozo. Difiere de la fractura de conductividad infinita del catálogo AQTESOLV. El espesor determina K = T/b; el radio de referencia solo afecta a Theis.


<!-- vf_boundary -->
Un límite recto se representa mediante una fractura reflejada. La extracción del mismo signo impone flujo nulo; la inyección opuesta mantiene la carga inicial. Se excluyen almacenamiento y piel del pozo.

<!-- vf_D -->
Distancia perpendicular de W al límite [m]. Toda la fractura y todos los observadores seleccionados deben permanecer en el acuífero. La geometría inválida se comunica sin cambiarla automáticamente.

<!-- vf_normal -->
Ángulo α de la normal exterior, antihorario desde la dirección de la fractura. A 0° el límite es perpendicular; a 90° es paralelo. El ángulo θ del observador también parte de la dirección de la fractura.

<!-- vf_boundary_note -->
El límite se aplica a todas las curvas de fractura. Theis en gris y Q/(4πT) siguen siendo referencias ilimitadas. Una barrera puede duplicar la derivada tardía; una carga fija la lleva hacia cero.

<!-- vf_plan -->
Planta del primer caso seleccionado. Línea gruesa: fractura; discontinua: límite. D sigue la normal exterior. W es el pozo de bombeo y O el observador.
