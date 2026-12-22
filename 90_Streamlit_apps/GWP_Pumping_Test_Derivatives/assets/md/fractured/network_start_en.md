<!-- orientation -->
A pumping well in fractured rock can draw water from many connected fractures or from one dominant fracture. Both systems may approach the same radial-flow plateau. Their early and intermediate responses can be quite different.

#### 💡 Motivation – Where does the water come from?

Imagine that the drawdown curve flattens while pumping continues at a constant rate. Water stored in the rock matrix may have started to drain into the fractures. A nearby river could also slow the drawdown. Which part of the derivative curve would help you distinguish these explanations?

#### 🎯 Learning objectives

After completing this section, you should be able to

- distinguish a matrix-exchange minimum from the half-slope associated with linear flow towards a vertical fracture,
- predict how matrix conductivity, specific storage and resistance at the fracture surface affect the derivative,
- identify a radial-flow interval suitable for estimating transmissivity and explain how a hydraulic boundary can bias the estimate.

#### 💧 How will we achieve this?

Change one property at a time in the fracture network, compare the calculated examples from the *PV Leitfaden*, then move an observation well around a single vertical fracture. Use the same-distance Theis curve as a reference.

<!-- intro -->
The logarithmic derivative

$$
d=\mathrm{d}s/\mathrm{d}\ln t
$$

measures the change in drawdown $s$ per unit of natural logarithmic time. In a confined aquifer with constant pumping rate $Q$, radial flow produces a plateau at

$$
d_\infty=Q/(4\pi T)
$$

Consider which parts of this result depend on the geometry of flow before answering the initial questions.

<!-- principles -->
**Connected fractures.** The fracture network carries the flow to the well. Initially it releases water from its own storage. As the hydraulic head in the fractures falls, water drains from the less permeable matrix blocks. Drawdown grows more slowly and the derivative can pass through a minimum. After equilibration both stores contribute. In the absence of boundary effects, the derivative returns to the radial-flow plateau.

**A single vertical fracture.** Near a long fracture, water can approach its faces along nearly parallel paths. At the midpoint, early drawdown is proportional to $\sqrt{t}$. Drawdown and derivative then have a slope of $1/2$ on logarithmic axes, with

$$
d=s/2
$$

Radial flow develops as the fracture becomes small relative to the distance reached by the pressure disturbance.

A minimum alone cannot identify a fracture network. Delayed drainage in an unconfined aquifer can produce a similar shape. Check the geology, well construction and response at other observation points.

<!-- progress -->
Before changing the parameters, predict what will happen to the minimum if the matrix releases water more slowly.

<!-- application -->
To analyse your own pumping test, go to **Derivatives with Measured Data**.

<!-- closing -->
Compare the two geometries and consider where a boundary might obscure the radial-flow plateau. Use the feedback to check your reasoning.

<!-- exchange_caption -->
Schematic: water drains from the matrix blocks through the interface skin into connected fractures, then flows to W. The block dimension is 2a. Fracture skin and well skin act at different interfaces; the arrows are conceptual, not a calculated flow field.

<!-- boundary_caption -->
Left: pumping combines aquifer inflow and release from casing storage; well skin acts at the screen. Right: an image well across the straight boundary has the same extraction sign for no flow, and the opposite sign for specified head. O lies between pump and boundary. Not to scale.
