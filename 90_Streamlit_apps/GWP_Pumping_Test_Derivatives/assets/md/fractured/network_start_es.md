<!-- orientation -->
Un pozo en roca fracturada puede extraer agua de muchas fracturas interconectadas o de una sola fractura dominante. En ambos casos la derivada puede tender al mismo valor constante durante el flujo radial. Las respuestas en las etapas inicial e intermedia pueden ser muy distintas.

#### 💡 Motivación – ¿De dónde procede el agua?

Imagine que la curva de descenso se aplana mientras el bombeo continúa a caudal constante. Es posible que el agua almacenada en la matriz rocosa haya empezado a drenar hacia las fracturas. Un río cercano también podría ralentizar el descenso. ¿Qué tramo de la curva de la derivada le ayudaría a distinguir entre ambas explicaciones?

#### 🎯 Objetivos de aprendizaje

Al completar esta sección debería poder

- distinguir el mínimo debido al intercambio con la matriz del tramo de pendiente 1/2 asociado al flujo lineal hacia una fractura vertical,
- predecir cómo influyen en la derivada la conductividad hidráulica y el almacenamiento específico de la matriz y la resistencia en la superficie de las fracturas,
- identificar un intervalo de flujo radial adecuado para estimar la transmisividad y explicar cómo puede sesgar la estimación un límite hidráulico.

#### 💧 ¿Cómo lo conseguiremos?

Modifique una propiedad cada vez en la red de fracturas y compare los ejemplos recalculados a partir de la guía *PV Leitfaden*. Después desplace un pozo de observación alrededor de una única fractura vertical. Utilice como referencia la curva de Theis a la misma distancia.

<!-- intro -->
La derivada logarítmica

$$
d=\mathrm{d}s/\mathrm{d}\ln t
$$

mide la variación del descenso $s$ por unidad de logaritmo natural del tiempo. En un acuífero confinado con un caudal de bombeo constante $Q$, el flujo radial produce una meseta de valor

$$
d_\infty=Q/(4\pi T)
$$

Antes de responder a las preguntas iniciales, piense qué aspectos de este resultado dependen de la geometría del flujo.

<!-- principles -->
**Fracturas interconectadas.** La red de fracturas conduce el agua hacia el pozo. Al principio libera agua de su propio almacenamiento. A medida que disminuye la carga hidráulica en las fracturas, los bloques de matriz menos permeables empiezan a ceder agua. El descenso aumenta más despacio y la derivada puede pasar por un mínimo. Una vez alcanzado el equilibrio, ambos sistemas aportan agua. Si los límites del acuífero no influyen en la respuesta, la derivada vuelve a la meseta de flujo radial.

**Una única fractura vertical.** En las proximidades de una fractura larga, el agua puede llegar a sus caras por trayectorias casi paralelas. En el punto medio de la fractura, el descenso inicial es proporcional a $\sqrt{t}$. En un gráfico doblemente logarítmico, el descenso y la derivada presentan entonces una pendiente de $1/2$, con

$$
d=s/2
$$

El flujo se vuelve radial cuando la longitud de la fractura resulta pequeña en relación con la distancia alcanzada por la perturbación de presión.

Un mínimo por sí solo no permite identificar una red de fracturas. El drenaje diferido en un acuífero libre puede producir una curva similar. Compruebe la geología, las características constructivas del pozo y la respuesta en otros puntos de observación.

<!-- progress -->
Antes de cambiar los parámetros, prediga qué ocurrirá con el mínimo si la matriz libera agua más despacio.

<!-- application -->
Para analizar su propio ensayo de bombeo, vaya a **Derivadas con datos medidos**.

<!-- closing -->
Compare las dos geometrías y considere en qué circunstancias un límite podría enmascarar la meseta de flujo radial. Utilice las explicaciones de las respuestas para comprobar su razonamiento.

<!-- exchange_caption -->
Esquema: el agua drena de los bloques a través del skin de interfaz hacia las fracturas conectadas y luego a W. La dimensión del bloque es 2a. Los skin de fractura y pozo actúan en interfaces distintas; las flechas son conceptuales.

<!-- boundary_caption -->
Izquierda: el bombeo combina flujo del acuífero y liberación del almacenamiento del pozo; el skin actúa en el filtro. Derecha: el pozo imagen tiene igual signo en el límite impermeable y signo opuesto en el de carga impuesta. O está entre pozo y límite. Sin escala.
