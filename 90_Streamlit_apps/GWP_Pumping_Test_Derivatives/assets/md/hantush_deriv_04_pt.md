A solução de Hantush–Jacob descreve o fluxo radial em regime transitório em direção a um poço que bombeia a uma vazão constante $Q$ em um aquífero semiconfinado. Na formulação adotada aqui, despreza-se o armazenamento na camada semiconfinante.

O rebaixamento é dado por

$$
s(r,t) = \frac{Q}{4\pi T} W(u, r/B)
$$

em que

$$
u = \frac{r^2 S}{4 T t}
$$

e

$$
B = \sqrt{\frac{T b'}{K'}}
$$

é o fator de drenança. Aqui, $b'$ é a espessura da camada semiconfinante e $K'$ é sua condutividade hidráulica vertical.

O parâmetro

$$
\frac{r}{B}
$$

controla a influência da drenança na resposta ao bombeamento. Valores pequenos de $r/B$ indicam efeitos fracos da drenança e comportamento semelhante ao da solução de Theis. Valores maiores correspondem a efeitos mais acentuados.

A função de poço de Hantush–Jacob é definida por

$$
W(u,r/B)
=
\int_u^\infty
\frac{
\exp\left(
-x-\frac{(r/B)^2}{4x}
\right)
}{x}
\,dx
$$

A derivada do rebaixamento em relação ao logaritmo natural do tempo é

$$
\frac{\partial s}{\partial \ln(t)}
=
t \frac{\partial s}{\partial t}
=
\frac{Q}{4\pi T}
\exp\left(
-u-\frac{(r/B)^2}{4u}
\right)
$$

Para $r/B = 0$, a solução de Hantush–Jacob se reduz à solução de Theis e a derivada se aproxima do patamar característico do fluxo radial. Para $r/B > 0$, a drenança fornece uma parcela crescente da água ao aquífero bombeado. Com isso, na fase tardia do teste, a derivada cai abaixo do patamar de Theis.

Essa queda característica é um dos principais indícios de semiconfinamento do aquífero.
