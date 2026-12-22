<!-- f_skin -->
Resistência adimensional na interface matriz–fratura. Valores maiores retardam a drenagem da matriz. Zero permite a troca sem resistência. O skin do poço $S_F$ atua em outra interface.

<!-- km -->
Condutividade hidráulica da matriz $K_m$ em m/s. O controle mostra o logaritmo decimal, portanto −5 significa $10^{-5}$ m/s. Aumentar $K_m$ reduz o tempo de difusão $a^2S_{s,m}/K_m$.

<!-- ssm -->
Armazenamento específico da matriz $S_{s,m}$ em m⁻¹, expresso como logaritmo decimal. Multiplicar pela espessura resulta em $S_m=bS_{s,m}$. Valores maiores aumentam o armazenamento e o tempo de difusão, mantendo os demais parâmetros constantes.

<!-- Q -->
Vazão constante de extração em L/s, convertida para m³/s no cálculo. O rebaixamento e a derivada aumentam proporcionalmente a $Q$.

<!-- b -->
Espessura saturada em m. O poço penetra todo o aquífero. Determina $T=Kb$, $S_{\rm fr}=bS_{s,f}$ e $S_m=bS_{s,m}$.

<!-- size -->
Dimensão total do bloco $2a$ em m. Use o diâmetro da esfera ou a espessura da placa. Dobrá-la quadruplica o tempo de difusão com $K_m$ e $S_{s,m}$ constantes.

<!-- K -->
Condutividade efetiva da rede conectada em m/s, expressa como logaritmo decimal. Determina $T=Kb$. Com $Q$ e $b$ constantes, aumentar $K$ reduz o patamar radial sem efeitos de limites.

<!-- ssf -->
Armazenamento específico das fraturas em m⁻¹, expresso como logaritmo decimal. O coeficiente é $S_{\rm fr}=bS_{s,f}$. Afeta a resposta inicial antes que a drenagem da matriz se torne importante.

<!-- blocks -->
Geometria equivalente de difusão da matriz. Esferas usam o raio $a$ e placas a meia-espessura $a$. Nos dois casos a rede conduz o fluxo regional.

<!-- location -->
Escolha onde medir o rebaixamento. No poço bombeado usa-se $r_w$ e o skin pode aumentar o rebaixamento. Em um poço de observação informe a distância ao bombeamento.

<!-- boundary -->
Um único limite retilíneo. Um limite impermeável pode dobrar a derivada tardia. Uma carga constante pode reduzi-la a zero. Sem limite o aquífero tem extensão lateral infinita.

<!-- r -->
Distância radial ao centro do poço em m. Para um poço finito, o observador deve ficar fora do filtro. Entre poço e limite, a distância deve ser menor que $D$.

<!-- position -->
Posição em relação ao limite retilíneo. A distância ao poço imagem é, respectivamente, $2D-r$, $2D+r$ ou $\sqrt{4D^2+r^2}$. O corte esquemático não mostra o limite lateral.

<!-- finite -->
Incluir o raio finito do filtro e o armazenamento opcional no poço. Desativado, usa-se um sumidouro linear ideal sem armazenamento ou skin do poço.

<!-- rw -->
Raio do filtro $r_w$ em m, igual à metade do diâmetro. Define o contato com o aquífero e o ponto de cálculo do rebaixamento no poço.

<!-- rc -->
Raio efetivo de armazenamento do revestimento em m. O coeficiente é $C_w=\pi r_c^2$ em m². Zero desativa o armazenamento. Um raio maior pode prolongar essa resposta inicial.

<!-- well_skin -->
Resistência adimensional no filtro. Com fluxo de entrada constante acrescenta $QS_F/(2\pi T)$ ao rebaixamento no poço. Com armazenamento no poço também altera a evolução da entrada de água.

<!-- D -->
Distância perpendicular do poço ao limite em m. Para um poço finito use pelo menos $10r_w$. Se o observador fica entre poço e limite, também é necessário $D>r$.

<!-- reference -->
Compare com Theis usando armazenamento das fraturas ou total, ou com a mesma rede sem limite. Theis não inclui armazenamento nem skin do poço. A rede ilimitada mantém os parâmetros do poço.

<!-- semilog -->
Eixo vertical linear com tempo logarítmico. Altera somente a visualização. Eixos verticais logarítmicos destacam respostas iniciais, mas não mostram valores nulos ou negativos.

<!-- end -->
Tempo desde o início do bombeamento em s. Ampliar o intervalo pode revelar o equilíbrio da matriz ou efeitos de limites. Não altera parâmetros hidráulicos.

<!-- series -->
Escolha a propriedade da matriz que varia nas curvas do guia. Os demais valores estão no painel do modelo. Aqui armazenamento da matriz significa armazenamento específico em m⁻¹.

<!-- derivative_window -->
Modelo calcula $ds/d\ln t$ diretamente. ±0,40 décadas usa uma inclinação centrada sobre 0,80 décadas logarítmicas e suaviza detalhes. A janela é ilustrativa, pois o guia não informa sua largura exata.

<!-- guide_skin -->
O skin do poço $S_F$ é distinto do skin da fratura $s_f$. A legenda indica 10, mas zero reproduz melhor as curvas. Ambos incluem armazenamento no poço. Compare a resposta inicial.

<!-- cases -->
Escolha uma ou várias curvas. Os valores selecionados aparecem junto ao esquema. Selado significa ausência de troca, limite $s_f\to\infty$. A referência de Theis continua visível.

<!-- vf_location -->
W fica no centro, A na direção da fratura e B perpendicular. Geometria livre permite variar distância e ângulo. Todos os casos supõem entrada uniforme por unidade de comprimento.

<!-- lengths -->
Selecione semicomprimentos $L'$ em m. O comprimento total é $2L'$. No centro a escala temporal contém $S(L')^2/T$, portanto essa curva sozinha não separa comprimento e armazenamento.

<!-- L -->
Semicomprimento em m. A fratura vai de $-L'$ a $L'$. Em A/B as distâncias variam com $L'$ em razões fixas. Em Geometria livre a distância é independente.

<!-- ratio -->
Escolha a distância da referência de Theis, $r=(r/L')L'$. Altera apenas a referência. Compare com a curva de fratura da mesma razão.

<!-- vf_r -->
Distância ao poço no centro em m. Theis usa a mesma distância. Com ângulo zero e $r\le L'$, o ponto fica sobre a fratura ideal.

<!-- angle -->
Ângulo em relação à direção da fratura. Zero segue a fratura e 90° é perpendicular. Girar a distância fixa muda a resposta da fratura, enquanto Theis permanece igual.

<!-- derived -->
**Parâmetros derivados.** $T=Kb$ é a transmissividade da rede em m²/s. $S_{\rm fr}$ e $S_m$ são os coeficientes adimensionais de armazenamento das fraturas e da matriz. $\tau=a^2S_{s,m}/K_m$ é o tempo de difusão em s. Não é o instante exato do mínimo da derivada. $s(t)$ representa o rebaixamento em m.

<!-- vertical_fixed -->
**Valores fixos do guia.** $Q$ é a vazão, $b$ a espessura saturada, $T$ a transmissividade e $K=T/b$ a condutividade hidráulica. $S$ é o coeficiente adimensional de armazenamento. $r_w=0.1$ m vale apenas para Theis no poço. O modelo ideal de fratura usa ali $r=0$ sem armazenamento nem skin do poço. $s(t)$ é o rebaixamento.

<!-- show_s -->
Mostra ou oculta o rebaixamento. Altera apenas o gráfico.

<!-- show_d -->
Mostra ou oculta a derivada logarítmica e o patamar radial de referência. O cálculo não muda.

<!-- vf_T -->
Transmissividade do aquífero em m²/s, em logaritmo decimal. Controla a amplitude e os tempos da resposta.

<!-- vf_S -->
Coeficiente de armazenamento adimensional, em logaritmo decimal. Seu aumento atrasa a resposta com transmissividade e geometria constantes.

<!-- vf_b -->
Espessura saturada em m. Transmissividade e armazenamento são entradas independentes: a espessura altera a condutividade exibida T/b, mas não a resposta com T e S fixos.

<!-- vf_length -->
Semicomprimento da fratura em m; o comprimento total é o dobro. A distância de observação é independente. Desativado quando o estudo fornece vários comprimentos.

<!-- vf_rw -->
Raio usado apenas na referência de Theis no poço. A resposta da fratura é calculada no centro, sem armazenamento nem skin do poço.

<!-- vf_reference -->
Theis é a referência radial ilimitada com os mesmos Q, T e S. Usa a mesma distância no observador e o raio indicado no poço.

<!-- vf_vary -->
Varie uma propriedade mantendo as demais fixas. Ao variar o comprimento, a distância física do observador não muda. Estudos de distância usam r/L′ com semicomprimento fixo.

<!-- vf_ratios -->
Escolha distâncias como múltiplos do semicomprimento fixo. A comparação de Theis usa a distância de referência escolhida separadamente.

<!-- vf_assumptions -->
**Fratura de fluxo uniforme.** O fluxo por unidade de comprimento é constante; a carga pode variar ao longo da fratura. Excluem-se armazenamento e skin do poço. Difere da fratura de condutividade infinita do catálogo AQTESOLV. A espessura fornece K = T/b; o raio de referência afeta apenas Theis.


<!-- vf_boundary -->
Um limite reto é representado por uma fratura refletida. Extração de mesmo sinal impõe fluxo nulo; injeção oposta mantém a carga inicial. Armazenamento e pele do poço continuam excluídos.

<!-- vf_D -->
Distância perpendicular de W ao limite [m]. Toda a fratura e todos os observadores devem permanecer no aquífero. Geometria inválida é indicada, sem alteração automática.

<!-- vf_normal -->
Ângulo α da normal externa, anti-horário a partir da direção da fratura. A 0° o limite é perpendicular; a 90° é paralelo. O ângulo θ do observador também parte da direção da fratura.

<!-- vf_boundary_note -->
O limite aplica-se a todas as curvas de fratura. Theis em cinzento e Q/(4πT) continuam como referências ilimitadas. Uma barreira pode duplicar a derivada tardia; uma carga fixa leva-a a zero.

<!-- vf_plan -->
Planta do primeiro caso selecionado. Linha grossa: fratura; tracejada: limite. D segue a normal externa. W é o poço de bombeamento e O o observador.
