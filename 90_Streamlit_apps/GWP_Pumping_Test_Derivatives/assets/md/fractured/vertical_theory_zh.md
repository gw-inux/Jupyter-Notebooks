**模型假设。** 垂直裂隙贯穿均质、各向同性、侧向无限延伸的承压含水层。含水层初始未受扰动，从 $t=0$ 开始以恒定流量 $Q$ 抽水。忽略井筒储水效应和井壁表皮效应。裂隙单位长度的入流量 $Q/(2L')$ 处处相同，而水头可沿裂隙变化。理想的无限导水能力裂隙具有均一水头，入流量通常沿裂隙变化。

以抽水井为原点，$x$ 轴沿裂隙走向。观测点距抽水井为 $r$，与裂隙走向的夹角为 $\theta$，裂隙上的点汇坐标为 $\xi$，则

$$
x=r\cos\theta,\qquad y=r\sin\theta
$$



$$
u(\xi)=\frac{S[(x-\xi)^2+y^2]}{4Tt},\qquad d_\infty=\frac{Q}{4\pi T}
$$

沿裂隙对 Theis 解积分，得到抽水时间 $t$ 时的降深及其导数

$$
s=\frac{d_\infty}{2L'}\int_{-L'}^{L'} E_1(u)\,d\xi
$$



$$
d=\frac{\partial s}{\partial\ln t}=\frac{d_\infty}{2L'}\int_{-L'}^{L'} e^{-u}\,d\xi
$$

**在抽水井处**（$r=0$），令

$$
u_f=\frac{Tt}{S(L')^2}
$$

则上式简化为

$$
d_w=d_\infty\sqrt{\pi u_f}\,\mathrm{erf}\!\left(\frac{1}{2\sqrt{u_f}}\right)
$$



$$
s_w=2d_w + d_\infty E_1\!\left(\frac{1}{4u_f}\right)
$$

当 $u_f\ll 1$ 时

$$
s_w\approx 2d_w
$$

两条曲线在双对数坐标上的斜率均为 $1/2$。当 $u_f\gg 1$ 时

$$
d_w\to d_\infty
$$

即使导数达到同一平台，两条降深曲线之间仍可能存在恒定差值。

**公式核查。** 2025 年 9 月 30 日草稿的式（80）将积分下限设为零，导致积分发散。沿裂隙积分可得

$$
E_1(z)=\int_z^\infty e^{-v}\,dv/v
$$

其中

$$
z=1/(4u_f)
$$

结果与早期式（82）至（84）及以下各向同性解一致。 [Gringarten & Witherspoon (1972) · AQTESOLV (1)](https://www.aqtesolv.com/grinv.htm).
