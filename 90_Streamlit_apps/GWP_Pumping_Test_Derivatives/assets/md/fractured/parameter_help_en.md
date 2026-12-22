<!-- f_skin -->
Dimensionless resistance at the matrix–fracture interface. A larger value delays matrix drainage. Zero allows unrestricted exchange. This differs from well skin $S_F$.

<!-- km -->
Matrix hydraulic conductivity $K_m$ in m/s. The slider shows its base-10 logarithm, so −5 means $10^{-5}$ m/s. Increasing $K_m$ reduces the diffusion time $a^2S_{s,m}/K_m$.

<!-- ssm -->
Matrix specific storage $S_{s,m}$ in m⁻¹, entered as a base-10 logarithm. Multiplying by thickness gives $S_m=bS_{s,m}$. Larger values increase storage and diffusion time when other inputs stay fixed.

<!-- Q -->
Constant extraction rate in L/s, converted to m³/s for calculation. Increasing $Q$ scales both drawdown and derivative in direct proportion.

<!-- b -->
Saturated aquifer thickness in m. The well fully penetrates the aquifer. It determines $T=Kb$, $S_{\rm fr}=bS_{s,f}$ and $S_m=bS_{s,m}$.

<!-- size -->
Full block dimension $2a$ in m. Use sphere diameter or slab thickness. Doubling this dimension multiplies the diffusion time by four at fixed $K_m$ and $S_{s,m}$.

<!-- K -->
Effective conductivity of the connected fracture network in m/s, entered as a base-10 logarithm. It sets $T=Kb$. At fixed $Q$ and $b$, increasing $K$ lowers the unbounded radial-flow plateau.

<!-- ssf -->
Fracture specific storage in m⁻¹, entered as a base-10 logarithm. The fracture storativity is $S_{\rm fr}=bS_{s,f}$. It affects the early response before matrix drainage becomes important.

<!-- blocks -->
Equivalent diffusion geometry of the matrix. Spheres use radius $a$ and slabs use half-thickness $a$. The network carries regional flow in both cases.

<!-- location -->
Choose where drawdown is measured. At the pumping well the radius is $r_w$ and well skin can add drawdown. At an observation well specify its distance from the pump.

<!-- boundary -->
One straight outer boundary. A no-flow boundary can double the late derivative. A specified-head boundary can reduce it to zero. No boundary gives an aquifer of infinite lateral extent.

<!-- r -->
Radial distance from the pumping-well centre in m. For a finite well, place the observer outside its screen. Between pump and boundary, the observation distance must be smaller than $D$.

<!-- position -->
Position relative to the straight boundary. The image-well distance is $2D-r$, $2D+r$ or $\sqrt{4D^2+r^2}$ for the three options. The schematic section does not show the lateral boundary.

<!-- finite -->
Include the finite screen radius and optional casing storage. When disabled, the source is an ideal line sink without wellbore storage or well skin.

<!-- rw -->
Screen radius $r_w$ in m, not diameter. It sets the aquifer contact radius and the evaluation point for pumping-well drawdown.

<!-- rc -->
Effective storage radius of the casing in m. The casing storage coefficient is $C_w=\pi r_c^2$ in m². Zero switches storage off. A larger radius can prolong the early storage response.

<!-- well_skin -->
Dimensionless resistance at the well screen. At constant inflow it adds $QS_F/(2\pi T)$ to pumping-well drawdown. With casing storage it also changes the timing of inflow.

<!-- D -->
Perpendicular distance from the pump to the boundary in m. For a finite well use at least $10r_w$. If the observer is between the pump and boundary, also require $D>r$.

<!-- reference -->
Compare with Theis using fracture or total storativity, or with the same network without a boundary. Theis has no well storage or well skin. The unbounded network keeps the selected well settings.

<!-- semilog -->
Use a linear vertical axis while keeping time logarithmic. This changes the display only. Logarithmic vertical axes emphasize early responses but cannot show nonpositive values.

<!-- end -->
Elapsed time after pumping starts, in s. Extending the plotted interval may reveal matrix equilibration or boundary effects. It does not change any hydraulic parameter.

<!-- series -->
Choose which matrix property varies across the guide curves. All other inputs use the guide values shown in the model expander. Matrix storage here means specific storage in m⁻¹.

<!-- derivative_window -->
Model evaluates $ds/d\ln t$ directly. The ±0.40-decade choice uses a centred slope over 0.80 logarithmic decades and smooths features. This window is illustrative because the guide does not state its exact processing window.

<!-- guide_skin -->
Well skin $S_F$ is separate from fracture skin $s_f$. The guide caption gives 10, while zero matches the plotted curves more closely. Both retain casing storage. Compare the early response.

<!-- cases -->
Choose one or several curves. The selected values appear with the model diagram. Sealed means no matrix exchange, the limit $s_f\to\infty$. The Theis reference remains visible.

<!-- vf_location -->
W is the fracture midpoint. A lies along its strike, B perpendicular to it. Own geometry allows distance and angle to vary. All cases assume uniform inflow per unit fracture length.

<!-- lengths -->
Select fracture half-lengths $L'$ in m. Total length is $2L'$. At the midpoint the time scale contains $S(L')^2/T$, so length and storativity cannot be determined separately from that curve alone.

<!-- L -->
Fracture half-length in m. The fracture extends from $-L'$ to $L'$. In the A/B examples all observation distances scale with $L'$ at fixed ratios; in Own geometry the distance is an independent input.

<!-- ratio -->
Choose the distance for the Theis reference, $r=(r/L')L'$. It changes only the reference curve. Compare it with the fracture curve at the same ratio.

<!-- vf_r -->
Distance from the pumping well at the fracture midpoint, in m. The Theis reference uses this same distance. At angle zero and $r\le L'$, the point lies on the ideal fracture.

<!-- angle -->
Azimuth from the fracture strike. Zero is along the fracture and 90° is perpendicular. Rotating at fixed distance changes the fracture response while the Theis reference stays the same.

<!-- derived -->
**Derived parameters.** $T=Kb$ is network transmissivity in m²/s. $S_{\rm fr}$ and $S_m$ are dimensionless fracture and matrix storativities. $\tau=a^2S_{s,m}/K_m$ is the matrix diffusion time in s. It is not the exact time of the derivative minimum. The symbol $s(t)$ denotes drawdown in m.

<!-- vertical_fixed -->
**Fixed guide values.** $Q$ is extraction rate, $b$ is saturated thickness, $T$ is aquifer transmissivity and $K=T/b$ is hydraulic conductivity. $S$ is dimensionless storativity. The radius $r_w=0.1$ m is used only for the Theis reference at the pumping well. The ideal fracture model uses $r=0$ there and excludes casing storage and well skin. $s(t)$ is drawdown.

<!-- show_s -->
Show or hide drawdown. This changes only the plot.

<!-- show_d -->
Show or hide the logarithmic derivative and radial-flow reference plateau. The calculation is unchanged.

<!-- vf_T -->
Aquifer transmissivity in m²/s, entered as a base-10 logarithm. It controls response amplitude and timing.

<!-- vf_S -->
Dimensionless aquifer storativity, entered as a base-10 logarithm. Increasing it delays the response at fixed transmissivity and geometry.

<!-- vf_b -->
Saturated thickness in m. Transmissivity and storativity are independent inputs here; changing thickness changes the displayed conductivity T/b, not the response at fixed T and S.

<!-- vf_length -->
Fracture half-length in m; total length is twice this value. Observation distance is an independent input. Disabled when the parameter study supplies several half-lengths.

<!-- vf_rw -->
Radius used only for the Theis reference at the pumping well. The fracture response is evaluated at its midpoint and has no finite-well storage or skin.

<!-- vf_reference -->
Theis is an unbounded radial-flow reference with the same Q, T and S. At an observer it uses the same distance; at the pumping well it uses the stated reference radius.

<!-- vf_vary -->
Vary one property and keep the others fixed. Changing half-length keeps the observer at its physical distance. Distance studies use ratios r/L′, with the half-length held fixed.

<!-- vf_ratios -->
Choose observation distances as multiples of the fixed fracture half-length. The Theis comparison uses the separately selected reference distance.

<!-- vf_assumptions -->
**Uniform-flux fracture.** Inflow is uniform per unit length; head need not be uniform along the fracture. Well storage and well skin are excluded. This differs from the infinite-conductivity fracture in the AQTESOLV diagnostic catalogue. Thickness gives K = T/b; the reference radius affects only Theis.


<!-- vf_boundary -->
One straight boundary, represented by a reflected fracture. Same-sign extraction gives no flow; opposite-sign injection holds the initial head. Well storage and skin remain excluded.

<!-- vf_D -->
Perpendicular distance from W to the boundary [m]. The whole fracture and every selected observer must remain in the aquifer. Invalid geometry is reported rather than silently altered.

<!-- vf_normal -->
Outward normal angle α measured counterclockwise from the fracture strike. At 0° the boundary is perpendicular to the fracture; at 90° it is parallel. The observer angle θ is also measured from the fracture strike.

<!-- vf_boundary_note -->
The selected boundary applies to every fracture curve. The grey Theis reference and the Q/(4πT) line remain unbounded references. A barrier can produce a late derivative twice this level; a specified-head boundary makes it tend to zero.

<!-- vf_plan -->
Plan view of the first selected case. The thick line is the fracture; the dashed line is the boundary. D is measured along its outward normal. W is the pumping well and O the observer.
