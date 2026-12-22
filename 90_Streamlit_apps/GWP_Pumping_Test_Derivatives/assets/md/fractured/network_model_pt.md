<!-- equations -->
O aquífero confinado é homogêneo na escala do teste. O poço de bombeamento atravessa toda a sua espessura e extrai água com vazão constante e positiva. A matriz alimenta localmente a rede de fraturas. O fluxo regional ocorre apenas pelas fraturas. Essa aproximação requer um volume representativo que contenha muitas fraturas. Quando predomina uma única via de fluxo, é preciso adotar outra geometria.

A transmissividade é

$$
T=Kb
$$

em que $K$ representa a condutividade hidráulica efetiva da rede de fraturas. Os armazenamentos específicos $S_{s,f}$ e $S_{s,m}$ são expressos em m$^{-1}$. Ao multiplicá-los pela espessura saturada $b$, obtêm-se os coeficientes de armazenamento adimensionais $S_{\rm fr}$ e $S_m$. Sendo $a$ o raio ou a metade da espessura do bloco e $K_m$ a condutividade hidráulica da matriz, definem-se

$$
\tau=\frac{a^2 S_{s,m}}{K_m},\qquad z=\sqrt{p\tau}
$$

em que $p$ é a variável de Laplace em s$^{-1}$. O fator adimensional de película da fratura (skin) $s_f$ retarda a troca de água na interface. Segundo a convenção de Moench

$$
s_f=K_m\delta/(K_{\rm skin}a)
$$

para uma camada superficial de espessura $\delta$ e condutividade hidráulica $K_{\rm skin}$. Insira diretamente o valor de $s_f$. No filtro atua outro fator, o skin do poço $S_F$.

Para esferas equivalentes, adotam-se

$$
n=3,\qquad v=z\coth z-1
$$

Para placas, adotam-se

$$
n=1,\qquad v=z\tanh z
$$

A razão entre a resposta média da matriz e a das fraturas é

$$
H(p)=\frac{nv}{z^2(1+s_f v)}
$$



$$
\lambda^2=\frac{p}{T}\left[S_{\rm fr}+S_mH(p)\right]
$$

Para um sumidouro linear em um aquífero infinito, obtém-se

$$
\bar s(r,p)=QK_0(\lambda r)/(2\pi T p)
$$

Aqui, $K_0$ e $K_1$ representam as funções de Bessel modificadas de segunda espécie. Para um poço de raio finito, definem-se

$$
A(r)=\frac{K_0(\lambda r)}{\lambda r_w K_1(\lambda r_w)}
$$



$$
W_p=A(r_w)+S_F
$$

Para um poço de observação, usa-se

$$
G=A(r)
$$

Para o poço de bombeamento, usa-se

$$
G=W_p
$$

O coeficiente de armazenamento no tubo de revestimento é

$$
C_w=\pi r_c^2
$$

e a resposta a um degrau de vazão é

$$
\bar s(p)=\frac{Q}{2\pi T p}\frac{G}{1+pC_w W_p/(2\pi T)}
$$

O aplicativo calcula numericamente as transformadas inversas de Laplace de $\bar s$ e $p\bar s$ e multiplica o segundo resultado pelo tempo para obter $d$. Assim, evita-se derivar curvas do modelo amostradas em poucos pontos. Nos exemplos do guia, também é possível escolher uma janela logarítmica de largura finita para observar como o processamento afeta o mínimo visível.

**Como os parâmetros influenciam a resposta?** Aumentar $S_m$ amplia o volume de água que a matriz pode liberar e, mantendo-se constantes a geometria e a condutividade, prolonga o tempo de difusão. A redução de $K_m$ ou o aumento do skin da fratura retarda a troca de água. Uma resistência elevada pode separar dois intervalos de fluxo radial. No caso limite de blocos completamente selados, só o armazenamento das fraturas contribui para a resposta do aquífero. Um poço de raio finito ainda pode retardar o sinal. Quando a troca é muito rápida, os dois sistemas atuam em conjunto. Várias combinações de tamanho dos blocos, condutividade e armazenamento podem resultar no mesmo valor de $\tau$.

<!-- boundaries -->
**Limite interno.** Um poço de bombeamento com armazenamento no tubo de revestimento libera água inicialmente com rebaixamento aproximado de

$$
s=Qt/(\pi r_c^2)
$$

de modo que

$$
d\approx s
$$

No poço de bombeamento, o efeito isolado de um skin constante acrescenta

$$
Q S_F/(2\pi T)
$$

ao rebaixamento e mantém a derivada inalterada. Quando há armazenamento no poço, a mesma resistência modifica a evolução temporal da vazão de entrada e pode afetar também a resposta no poço de observação.

**Limite externo.** Os modelos admitem um único limite retilíneo que delimita um semiplano. A distância perpendicular do poço de bombeamento ao limite é $D$. Adiciona-se um poço imagem com vazão de mesmo sinal para uma barreira impermeável ou de sinal oposto para um limite de carga constante. Para um ponto entre o poço de bombeamento e o limite, a distância ao poço imagem é

$$
2D-r
$$

Do lado oposto, é

$$
2D+r
$$

e, ao longo de uma paralela ao limite que passa pelo poço de bombeamento, é

$$
\sqrt{4D^2+r^2}
$$

O modelo de fratura única reflete o segmento inteiro, inclusive sua orientação.

Na rede de fraturas, a contribuição do poço imagem entra na resposta do aquífero no ponto de observação e na impedância do poço de bombeamento antes da aplicação do balanço hídrico no tubo de revestimento. Nas hipóteses adotadas, o método das imagens é exato para um sumidouro linear. Para um poço de raio finito, o modelo supõe que a contribuição do poço imagem para a carga seja quase uniforme no filtro e exige que $D$ seja pelo menos dez vezes o raio do filtro. Essa precaução geométrica não garante um limite superior para o erro numérico.

**Verifique o patamar.** Quando o efeito do limite já se manifesta plenamente, a derivada tende a $2d_\infty$ para uma barreira impermeável e a zero para um limite de carga constante. Aplicar a fórmula do aquífero infinito ao patamar duplicado resultaria em uma transmissividade igual à metade do valor real. Se os regimes se sucederem em intervalos muito curtos, o patamar do aquífero ilimitado poderá ficar totalmente oculto.

<!-- guide -->
**Interpretação do guia.** A figura 15 mostra um aquífero com 10 m de espessura, blocos de 0,5 m, condutividade hidráulica das fraturas de 0,01 m/s, armazenamento específico das fraturas de $10^{-6}$ m$^{-1}$ e um ponto de observação a 10 m do poço de bombeamento. A vazão de bombeamento é de 2 L/s. O filtro e o tubo de revestimento têm raio de 0,1 m. Os gráficos usam $T=0.1$ m²/s e $S_{\rm fr}=10^{-5}$. Os valores padrão da matriz são $K_m=10^{-5}$ m/s e $S_{s,m}=0.01$ m$^{-1}$. Assim, obtêm-se $S_m=0.1$ e $\tau=62.5$ s.

- O esquema mostra blocos quadrados. A difusão em esferas equivalentes de raio de 0,25 m reproduz bem os rebaixamentos apresentados nos gráficos. Essa geometria foi inferida. O experimento com a rede de fraturas também oferece a opção de placas.
- A figura 17 expressa os valores de armazenamento por metro. Por isso, os cálculos para reproduzir a figura usam o **armazenamento específico**.
- O guia usa símbolos semelhantes para o armazenamento das fraturas, o skin da fratura e o skin do poço de bombeamento. A equação 55 e a formulação de Moench empregam convenções distintas para comprimentos e condutividades. Os exemplos usam os valores adimensionais do skin na interface diretamente das legendas.
- A legenda da figura 16 indica $S_F=10$. Com skin nulo no **poço**, obtém-se uma concordância maior com as curvas apresentadas. Compare as duas opções. A referência ideal de Theis desconsidera o armazenamento no poço, enquanto a curva dos blocos selados o inclui.
- É possível escolher entre a derivada do modelo e uma inclinação centrada em um intervalo de ±0,40 ciclos logarítmicos. Esta última se aproxima do aspecto dos gráficos da versão preliminar do guia. O documento não informa a largura exata dessa janela de processamento.
