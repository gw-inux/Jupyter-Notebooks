**Hipóteses.** A fratura atravessa toda a espessura de um aquífero confinado, homogêneo, isotrópico, inicialmente em repouso e de extensão lateral infinita. O bombeamento começa em $t=0$ com vazão constante $Q$. Desprezam-se o armazenamento no poço e o efeito de pele do poço. A vazão de entrada por unidade de comprimento $Q/(2L')$ é uniforme. A carga hidráulica pode variar ao longo da fratura. Uma fratura ideal com condutividade infinita teria carga uniforme e, em geral, entrada de água variável ao longo da fratura.

O poço está na origem e o eixo $x$ segue a direção da fratura. Para um ponto de observação a uma distância $r$ e um ângulo $\theta$ em relação a essa direção, com um sumidouro em $\xi$ sobre a fratura, define-se

$$
x=r\cos\theta,\qquad y=r\sin\theta
$$



$$
u(\xi)=\frac{S[(x-\xi)^2+y^2]}{4Tt},\qquad d_\infty=\frac{Q}{4\pi T}
$$

A integração das soluções de Theis ao longo da fratura fornece o rebaixamento e sua derivada após um tempo de bombeamento $t$

$$
s=\frac{d_\infty}{2L'}\int_{-L'}^{L'} E_1(u)\,d\xi
$$



$$
d=\frac{\partial s}{\partial\ln t}=\frac{d_\infty}{2L'}\int_{-L'}^{L'} e^{-u}\,d\xi
$$

**No poço de bombeamento** ($r=0$), a solução se simplifica com

$$
u_f=\frac{Tt}{S(L')^2}
$$



$$
d_w=d_\infty\sqrt{\pi u_f}\,\mathrm{erf}\!\left(\frac{1}{2\sqrt{u_f}}\right)
$$



$$
s_w=2d_w + d_\infty E_1\!\left(\frac{1}{4u_f}\right)
$$

Para $u_f\ll 1$

$$
s_w\approx 2d_w
$$

e as duas curvas têm inclinação $1/2$ em eixos logarítmicos. Para $u_f\gg 1$

$$
d_w\to d_\infty
$$

Pode persistir uma diferença constante entre as curvas de rebaixamento quando suas derivadas atingem o mesmo patamar.

**Verificação da equação.** O limite inferior zero na Eq. 80 da versão preliminar de 30 de setembro de 2025 gera uma integral divergente. A integração ao longo da fratura fornece

$$
E_1(z)=\int_z^\infty e^{-v}\,dv/v
$$

com

$$
z=1/(4u_f)
$$

O resultado concorda com as Eqs. 82–84 para tempos curtos e com a solução isotrópica de [Gringarten & Witherspoon (1972) · AQTESOLV (1)](https://www.aqtesolv.com/grinv.htm).
