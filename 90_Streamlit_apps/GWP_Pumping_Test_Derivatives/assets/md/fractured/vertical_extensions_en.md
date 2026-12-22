**Optional straight boundary.** The original uniform-flux solution is the unbounded reference. For a boundary with outward unit normal n at distance D, reflect the observation point and add or subtract its unbounded response. This is equivalent to reflecting the entire source segment, including its orientation. The plus sign gives no flow; the minus sign fixes head at its initial value. The construction assumes a homogeneous isotropic confined aquifer and one straight boundary.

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

**Well storage and skin.** These effects can be physically meaningful in fractured wells. Well storage requires the aquifer inflow to vary with the changing well level. Well-entry skin, fracture-face damage and matrix–fracture exchange resistance are different parameters. A coupled fracture/well model must define where the resistance acts and how inflow is distributed. This module retains zero well storage and zero additional skin for the single fracture; adding the radial-well correction alone would not establish a validated fractured-well model.

[Cinco-Ley & Samaniego-V. (1977), SPE 6752](https://doi.org/10.2118/6752-MS) · [IHS WellTest: skin definitions](https://www.ihsenergy.ca/support/documentation_ca/WellTest/2019_1/content/html_files/reference_materials/skin.htm)

**Unbounded reference equations follow.**
