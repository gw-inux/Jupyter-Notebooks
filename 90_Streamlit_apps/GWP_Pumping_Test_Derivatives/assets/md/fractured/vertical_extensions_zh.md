**可选直线边界。** 原始均匀通量解是无限含水层参考解。对外单位法向量为 n、距离为 D 的边界，将观测点镜像，并加上或减去镜像点的无限域响应。这等效于镜像整条源线段及其方向。正号表示隔水，负号保持初始水头。假设为均质、各向同性承压含水层及一条直线边界。

$$
\mathbf{n}=(\cos\alpha,\sin\alpha),\qquad \mathbf{x}=(r\cos\theta,r\sin\theta)
$$

$$
\mathbf{x}_{i}=\mathbf{x}+2(D-\mathbf{n}\cdot\mathbf{x})\mathbf{n}
$$

$$
s_{BC}=s_0(\mathbf{x},t)+\sigma s_0(\mathbf{x}_i,t),\qquad d_{BC}=d_0(\mathbf{x},t)+\sigma d_0(\mathbf{x}_i,t)
$$

$$
D>L'|\cos\alpha|,\qquad \mathbf{n}\cdot\mathbf{x}\le D
$$


[Gringarten & Witherspoon (1972)](https://www.aqtesolv.com/grinv.htm) · [Uliana (2025), §8.9](https://books.gw-project.org/basic-hydrogeology-an-introduction-to-the-fundamentals-of-groundwater-science/chapter/multiple-wells-boundaries-and-image-wells/)

**井筒储水和表皮效应。** 这些效应在裂隙井中具有物理意义。井筒储水要求含水层入流随井水位变化。井入口阻力、裂隙面损伤及基质–裂隙交换阻力是不同参数。耦合模型需明确阻力的位置与入流分布。本模块单裂隙仍采用零井储和零附加表皮；只叠加径向井修正并不能构成经过验证的裂隙井模型。

[Cinco-Ley & Samaniego-V. (1977), SPE 6752](https://doi.org/10.2118/6752-MS) · [IHS WellTest: skin definitions](https://www.ihsenergy.ca/support/documentation_ca/WellTest/2019_1/content/html_files/reference_materials/skin.htm)

**以下为无限含水层参考方程。
