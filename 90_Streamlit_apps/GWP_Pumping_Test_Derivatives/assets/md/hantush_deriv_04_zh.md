Hantush–Jacob 解描述了在半承压含水层中以恒定流量 $Q$ 抽水时，地下水向井汇集的非稳定径向流。这里采用的解忽略了弱透水层自身的贮水作用。

降深为

$$
s(r,t) = \frac{Q}{4\pi T} W(u, r/B)
$$

其中，无量纲时间参数为

$$
u = \frac{r^2 S}{4 T t}
$$

越流因素为

$$
B = \sqrt{\frac{T b'}{K'}}
$$

这里，$b'$ 为弱透水层的厚度，$K'$ 为该层的垂向渗透系数。

无量纲比值

$$
\frac{r}{B}
$$

决定越流对抽水响应的影响程度。$r/B$ 较小时，越流影响较弱，响应接近 Theis 解。比值越大，越流影响越强。

Hantush–Jacob 井函数定义为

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

对时间的自然对数求降深的导数，得到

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

当 $r/B = 0$ 时，Hantush–Jacob 解退化为 Theis 解，导数趋于径向流特有的平台。当 $r/B > 0$ 时，越流对抽水含水层的补给逐渐增加，晚期导数下降至 Theis 平台以下。

这种特征性的下降是识别半承压含水层的重要依据之一。
