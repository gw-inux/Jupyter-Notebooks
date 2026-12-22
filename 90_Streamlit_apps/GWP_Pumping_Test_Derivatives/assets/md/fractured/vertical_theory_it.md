**Ipotesi.** La frattura attraversa tutto lo spessore di un acquifero confinato omogeneo, isotropo, inizialmente indisturbato e di estensione laterale infinita. Il pompaggio inizia a $t=0$ con portata costante $Q$. L’immagazzinamento nel pozzo e l’effetto pelle del pozzo sono trascurabili. La portata in ingresso per unità di lunghezza $Q/(2L')$ è uniforme. Il carico idraulico può quindi variare lungo la frattura. Una frattura ideale a conducibilità infinita avrebbe carico uniforme e afflusso in genere non uniforme.

Il pozzo è nell’origine e l’asse $x$ segue la direzione della frattura. Per un punto di osservazione a distanza $r$ e angolo $\theta$ rispetto a tale direzione, con un pozzo puntiforme in $\xi$ lungo la frattura, si ha

$$
x=r\cos\theta,\qquad y=r\sin\theta
$$



$$
u(\xi)=\frac{S[(x-\xi)^2+y^2]}{4Tt},\qquad d_\infty=\frac{Q}{4\pi T}
$$

Integrando le soluzioni di Theis lungo la frattura si ottengono l’abbassamento e la sua derivata dopo un tempo di pompaggio $t$

$$
s=\frac{d_\infty}{2L'}\int_{-L'}^{L'} E_1(u)\,d\xi
$$



$$
d=\frac{\partial s}{\partial\ln t}=\frac{d_\infty}{2L'}\int_{-L'}^{L'} e^{-u}\,d\xi
$$

**Nel pozzo di pompaggio** ($r=0$) la soluzione si semplifica ponendo

$$
u_f=\frac{Tt}{S(L')^2}
$$



$$
d_w=d_\infty\sqrt{\pi u_f}\,\mathrm{erf}\!\left(\frac{1}{2\sqrt{u_f}}\right)
$$



$$
s_w=2d_w + d_\infty E_1\!\left(\frac{1}{4u_f}\right)
$$

Per $u_f\ll 1$ vale

$$
s_w\approx 2d_w
$$

ed entrambe le curve hanno pendenza $1/2$ su assi logaritmici. Per $u_f\gg 1$ vale

$$
d_w\to d_\infty
$$

Tra due curve di abbassamento può rimanere uno scarto costante anche quando le derivate raggiungono lo stesso plateau.

**Verifica dell’equazione.** Il limite inferiore nullo nell’Eq. 80 della bozza del 30 settembre 2025 dà un integrale divergente. L’integrazione lungo la frattura dà

$$
E_1(z)=\int_z^\infty e^{-v}\,dv/v
$$

con

$$
z=1/(4u_f)
$$

Il risultato concorda con le Eq. 82–84 ai tempi brevi e con la soluzione isotropa di [Gringarten & Witherspoon (1972) · AQTESOLV (1)](https://www.aqtesolv.com/grinv.htm).
