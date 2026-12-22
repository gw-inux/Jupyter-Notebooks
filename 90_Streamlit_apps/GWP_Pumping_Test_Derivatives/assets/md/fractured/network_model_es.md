<!-- equations -->
El acuífero confinado es homogéneo a la escala del ensayo. El pozo de bombeo atraviesa todo su espesor y extrae agua a un caudal constante y positivo. La matriz alimenta localmente la red de fracturas. El flujo regional circula únicamente por las fracturas. Esta aproximación requiere un volumen representativo que contenga muchas fracturas. Si predomina una sola vía de flujo, se necesita otra geometría.

La transmisividad es

$$
T=Kb
$$

donde $K$ representa la conductividad hidráulica efectiva de la red de fracturas. Los almacenamientos específicos $S_{s,f}$ y $S_{s,m}$ se expresan en m$^{-1}$. Al multiplicarlos por el espesor saturado $b$ se obtienen los coeficientes de almacenamiento adimensionales $S_{\rm fr}$ y $S_m$. Si $a$ es el radio o el semiespesor del bloque y $K_m$ la conductividad hidráulica de la matriz, se definen

$$
\tau=\frac{a^2 S_{s,m}}{K_m},\qquad z=\sqrt{p\tau}
$$

donde $p$ es la variable de Laplace en s$^{-1}$. El factor adimensional de daño de la fractura (skin) $s_f$ retrasa el intercambio en la interfaz. Según la convención de Moench

$$
s_f=K_m\delta/(K_{\rm skin}a)
$$

para una capa superficial de espesor $\delta$ y conductividad hidráulica $K_{\rm skin}$. Introduzca directamente $s_f$. En el filtro actúa otro factor, el skin del pozo $S_F$.

Para las esferas equivalentes se adopta

$$
n=3,\qquad v=z\coth z-1
$$

Para las placas se adopta

$$
n=1,\qquad v=z\tanh z
$$

La relación entre la respuesta media de la matriz y la de las fracturas es

$$
H(p)=\frac{nv}{z^2(1+s_f v)}
$$



$$
\lambda^2=\frac{p}{T}\left[S_{\rm fr}+S_mH(p)\right]
$$

Para un sumidero lineal en un acuífero infinito se obtiene

$$
\bar s(r,p)=QK_0(\lambda r)/(2\pi T p)
$$

Aquí $K_0$ y $K_1$ representan las funciones de Bessel modificadas de segunda especie. Para un pozo de radio finito se definen

$$
A(r)=\frac{K_0(\lambda r)}{\lambda r_w K_1(\lambda r_w)}
$$



$$
W_p=A(r_w)+S_F
$$

Para un pozo de observación se utiliza

$$
G=A(r)
$$

Para el pozo de bombeo se utiliza

$$
G=W_p
$$

El coeficiente de almacenamiento en la tubería del pozo es

$$
C_w=\pi r_c^2
$$

y la respuesta a un escalón de caudal es

$$
\bar s(p)=\frac{Q}{2\pi T p}\frac{G}{1+pC_w W_p/(2\pi T)}
$$

La aplicación calcula numéricamente las transformadas inversas de Laplace de $\bar s$ y $p\bar s$ y multiplica el segundo resultado por el tiempo para obtener $d$. Así evita derivar curvas del modelo muestreadas en pocos puntos. Los ejemplos de la guía también permiten elegir una ventana logarítmica de amplitud finita para ver cómo cambia el mínimo visible al procesar las curvas.

**¿Cómo influyen los parámetros?** Al aumentar $S_m$, crece el volumen de agua que puede liberar la matriz y, si la geometría y la conductividad se mantienen constantes, aumenta el tiempo de difusión. Una disminución de $K_m$ o un aumento del skin de la fractura retrasa el intercambio. Una resistencia elevada puede separar dos intervalos de flujo radial. En el caso límite de bloques completamente sellados, el acuífero responde solo con el almacenamiento de las fracturas. Un pozo de radio finito aún puede retrasar la señal. Cuando el intercambio es muy rápido, ambos sistemas actúan conjuntamente. Distintas combinaciones de tamaño de bloque, conductividad y almacenamiento pueden dar el mismo valor de $\tau$.

<!-- boundaries -->
**Límite interno.** Un pozo de bombeo con almacenamiento en la tubería libera agua inicialmente con un descenso aproximado de

$$
s=Qt/(\pi r_c^2)
$$

por lo que

$$
d\approx s
$$

En el pozo de bombeo, el efecto aislado de un skin constante añade

$$
Q S_F/(2\pi T)
$$

al descenso y deja la derivada sin cambios. Cuando hay almacenamiento en el pozo, esa misma resistencia modifica la evolución temporal del caudal de entrada y puede afectar también a la respuesta en el pozo de observación.

**Límite externo.** Los modelos admiten un único límite rectilíneo que delimita un semiplano. La distancia perpendicular del pozo de bombeo al límite es $D$. Se añade un pozo imagen con caudal del mismo signo para una barrera impermeable o de signo opuesto para un límite de carga constante. Para un punto entre el pozo de bombeo y el límite, la distancia al pozo imagen es

$$
2D-r
$$

En el lado opuesto es

$$
2D+r
$$

y a lo largo de una paralela al límite que pasa por el pozo de bombeo es

$$
\sqrt{4D^2+r^2}
$$

El modelo de fractura única refleja el segmento completo, incluida su orientación.

En la red de fracturas, el término del pozo imagen se incorpora a la respuesta del acuífero en el punto de observación y a la impedancia del pozo de bombeo antes de aplicar el balance de agua en la tubería. Con las hipótesis indicadas, el método de las imágenes es exacto para un sumidero lineal. Para un pozo de radio finito, el modelo supone que la contribución del pozo imagen a la carga es casi uniforme en el filtro y exige que $D$ sea al menos diez veces el radio del filtro. Esta precaución geométrica no garantiza una cota para el error numérico.

**Compruebe la meseta.** Una vez que el límite influye plenamente en la respuesta, la derivada tiende a $2d_\infty$ ante una barrera impermeable y a cero ante un límite de carga constante. Aplicar la fórmula del acuífero infinito a la meseta duplicada daría una transmisividad igual a la mitad del valor real. Si los regímenes se suceden muy de cerca, la meseta del acuífero ilimitado puede quedar completamente oculta.

<!-- guide -->
**Interpretación de la guía.** La figura 15 muestra un acuífero de 10 m de espesor, bloques de 0,5 m, una conductividad hidráulica de las fracturas de 0,01 m/s, un almacenamiento específico de las fracturas de $10^{-6}$ m$^{-1}$ y un punto de observación a 10 m del pozo de bombeo. El caudal de bombeo es de 2 L/s. Tanto el filtro como la tubería tienen un radio de 0,1 m. Los gráficos utilizan $T=0.1$ m²/s y $S_{\rm fr}=10^{-5}$. Los valores predeterminados para la matriz son $K_m=10^{-5}$ m/s y $S_{s,m}=0.01$ m$^{-1}$. Se obtiene así $S_m=0.1$ y $\tau=62.5$ s.

- El esquema muestra bloques cuadrados. La difusión en esferas equivalentes de 0,25 m de radio reproduce bien los descensos representados en los gráficos. Esta geometría se ha inferido. El experimento con la red de fracturas también permite elegir placas.
- En la figura 17 los valores de almacenamiento se expresan por metro. Por ello, los cálculos para reproducir la figura utilizan el **almacenamiento específico**.
- La guía utiliza símbolos similares para el almacenamiento de las fracturas, el skin de la fractura y el skin del pozo de bombeo. La ecuación 55 y la formulación de Moench emplean convenciones distintas para las longitudes y las conductividades. Los ejemplos toman los valores adimensionales del skin en la interfaz directamente de las leyendas.
- El pie de la figura 16 indica $S_F=10$. Con un skin del **pozo** nulo se logra una mejor concordancia con las curvas representadas. Compare ambas opciones. La referencia ideal de Theis omite el almacenamiento en el pozo, mientras que la curva de bloques sellados lo incluye.
- Puede elegir entre la derivada del modelo y una pendiente centrada en un intervalo de ±0,40 ciclos logarítmicos. Esta última se aproxima al aspecto de los gráficos del borrador. El borrador no especifica la amplitud exacta de la ventana de procesamiento.
