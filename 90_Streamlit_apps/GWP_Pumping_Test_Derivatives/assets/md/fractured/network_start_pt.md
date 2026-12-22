<!-- orientation -->
Um poço em rocha fraturada pode captar água de muitas fraturas interligadas ou de uma única fratura dominante. Em ambos os casos, a derivada pode tender ao mesmo valor constante durante o fluxo radial. As respostas nas fases inicial e intermediária podem ser bem diferentes.

#### 💡 Motivação – De onde vem a água?

Imagine que a curva de rebaixamento comece a se tornar horizontal enquanto o bombeamento continua com vazão constante. A água armazenada na matriz rochosa pode ter começado a drenar para as fraturas. Um rio próximo também poderia reduzir a taxa de rebaixamento. Que trecho da curva da derivada ajudaria a distinguir essas duas explicações?

#### 🎯 Objetivos de aprendizagem

Ao concluir esta seção, você deverá ser capaz de

- distinguir o mínimo causado pela troca de água com a matriz do trecho de inclinação 1/2 associado ao fluxo linear em direção a uma fratura vertical,
- prever como a condutividade hidráulica e o armazenamento específico da matriz e a resistência na superfície das fraturas influenciam a derivada,
- identificar um intervalo de fluxo radial adequado para estimar a transmissividade e explicar como um limite hidráulico pode introduzir um viés na estimativa.

#### 💧 Como alcançaremos esses objetivos?

Altere uma propriedade por vez na rede de fraturas e compare os exemplos recalculados a partir do guia *PV Leitfaden*. Em seguida, desloque um poço de observação ao redor de uma única fratura vertical. Use como referência a curva de Theis à mesma distância.

<!-- intro -->
A derivada logarítmica

$$
d=\mathrm{d}s/\mathrm{d}\ln t
$$

mede a variação do rebaixamento $s$ por unidade de logaritmo natural do tempo. Em um aquífero confinado com vazão de bombeamento constante $Q$, o fluxo radial produz um patamar de valor

$$
d_\infty=Q/(4\pi T)
$$

Antes de responder às perguntas iniciais, reflita sobre quais aspectos desse resultado dependem da geometria do fluxo.

<!-- principles -->
**Fraturas interligadas.** A rede de fraturas conduz a água até o poço. No início, libera a água armazenada nas próprias fraturas. À medida que a carga hidráulica nas fraturas diminui, os blocos menos permeáveis da matriz começam a liberar água. O rebaixamento aumenta mais devagar e a derivada pode passar por um mínimo. Uma vez atingido o equilíbrio, os dois sistemas contribuem para a liberação de água. Na ausência de efeitos dos limites do aquífero, a derivada volta ao patamar de fluxo radial.

**Uma única fratura vertical.** Nas proximidades de uma fratura longa, a água pode alcançar suas faces por trajetórias quase paralelas. No ponto médio da fratura, o rebaixamento inicial é proporcional a $\sqrt{t}$. Em um gráfico com ambos os eixos em escala logarítmica, o rebaixamento e a derivada apresentam então inclinação de $1/2$, com

$$
d=s/2
$$

O fluxo se torna radial quando o comprimento da fratura é pequeno em relação à distância alcançada pela perturbação de pressão.

Um mínimo por si só não permite identificar uma rede de fraturas. A drenagem retardada em um aquífero livre pode gerar uma curva semelhante. Verifique a geologia, as características construtivas do poço e a resposta em outros pontos de observação.

<!-- progress -->
Antes de mudar os parâmetros, preveja o que acontecerá com o mínimo se a matriz liberar água mais lentamente.

<!-- application -->
Para analisar seu próprio teste de bombeamento, acesse **Derivadas com dados medidos**.

<!-- closing -->
Compare as duas geometrias e avalie em que circunstâncias um limite poderia mascarar o patamar de fluxo radial. Use as explicações das respostas para verificar seu raciocínio.

<!-- exchange_caption -->
Esquema: a água drena dos blocos através do skin da interface para as fraturas conectadas e depois para W. A dimensão do bloco é 2a. Os skin da fratura e do poço atuam em interfaces distintas; as setas são conceituais.

<!-- boundary_caption -->
Esquerda: o bombeamento combina entrada do aquífero e liberação do armazenamento do poço; o skin atua no filtro. Direita: o poço imagem tem o mesmo sinal no contorno impermeável e sinal oposto no de carga imposta. O fica entre poço e contorno. Sem escala.
