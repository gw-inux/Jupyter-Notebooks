<!-- log_scale -->
This slider sets the base-10 logarithm. A change of +1 multiplies the physical value by ten. The current physical value is shown below the slider.

<!-- T -->
Transmissivity T [m²/s] is hydraulic conductivity × saturated thickness. It sets the radial-flow derivative level. Automatic fitting estimates T; the manual value is its starting point. With a fixed pumping rate, larger T generally gives less drawdown.

<!-- S -->
Storativity S [–] is the volume released per aquifer area per unit head decline. It controls response timing. It is fitted for Theis, Hantush–Jacob and the single fracture. For an unbounded fracture at W, only the product S L′² is identifiable from timing; L′ is held fixed.

<!-- S_fr -->
Fracture-network storativity S_fr [–], equal to fracture-continuum specific storage × thickness. Fitted in the dual-porosity model. It primarily controls the early fracture response. It is not fracture porosity.

<!-- S_m -->
Matrix storativity S_m [–], expressed per bulk aquifer area. Fitted in the dual-porosity model; it represents water released from the matrix and influences the later response. This is storativity, not specific storage [1/m].

<!-- tau -->
Matrix diffusion time τ [s], equal to a² Sₛ,ₘ/Kₘ. Here a is the sphere radius or slab half-thickness. Fitted in the network model; larger τ delays matrix exchange. One fitted τ cannot determine a, Sₛ,ₘ and Kₘ separately.

<!-- f_skin -->
Dimensionless resistance to exchange at the matrix–fracture interface. Larger values slow exchange; zero removes this interface resistance. Held fixed during automatic fitting. This is distinct from pumping-well skin S_F and from damage around a single vertical fracture.

<!-- shape -->
Equivalent matrix blocks are spheres or slabs. Shape controls their transient drainage response and is held fixed during fitting. Use geological evidence and compare alternatives; these are idealized blocks, not mapped individual fractures.

<!-- B -->
Leakage factor B [m], equal to √(T c), where c is aquitard hydraulic resistance [s]. Fitted with T and S in Hantush–Jacob. A smaller B means stronger leakage. The basic model neglects aquitard storage.

<!-- S_a -->
Elastic storativity Sₐ [–] in the Neuman delayed-yield model. Fitted; primarily influences early response before gravity drainage dominates. It should normally be much smaller than specific yield.

<!-- S_y -->
Specific yield Sᵧ [–], the drainable water volume per bulk aquifer volume. Fitted in the Neuman model; it controls later gravity drainage. It is not total porosity.

<!-- beta -->
Neuman's dimensionless vertical-flow parameter β = (K_z/K_r)(r/b)² at the stated evaluation distance. Fitted; governs the delayed-yield transition. β combines anisotropy, distance and thickness; it is not itself K_z/K_r. The image response scales β to its own distance.

<!-- rc -->
Effective storage radius r_c [m]. For a freely moving water level, well storage C_w = πr_c² [m²]. Larger storage delays aquifer inflow. Fitted only when pumping-well storage is active. For a known source well observed from elsewhere, its dimensions are held fixed.

<!-- rw -->
Effective screen radius r_w [m] used by finite-well models. Fixed geometry, not an automatically fitted parameter. For the single-fracture pumping-well solution evaluation is at the midpoint; r_w applies only to alternative well-model comparisons.

<!-- skin -->
Dimensionless pumping-well skin S_F. A positive value represents additional well-entry resistance. Without storage it adds Q S_F/(2πT) to well drawdown but not to its derivative. Fitted when well skin is active at W. Combined storage/skin requires S_F ≥ 0; a source-well value supplied for observation data stays fixed.

<!-- L -->
Fracture half-length L′ [m]; total length is 2L′. Held fixed during automatic fitting to avoid the S L′² ambiguity at the midpoint. Use independent information or repeat fits over plausible lengths. The model prescribes uniform inflow; it does not estimate fracture permeability.

<!-- theta -->
Fracture strike measured counterclockwise from the pump-to-observer direction, or from the outward boundary normal when evaluating W. Fixed during fitting. This angle convention belongs to the measured-data workflow; the lesson instead specifies observer and boundary-normal angles from the fracture strike. Read the geometry labels carefully.

<!-- D -->
Perpendicular distance D [m] from the pumping-well centre to a single straight boundary. Fitted when a boundary is active. The complete fracture and the observation point must remain inside the aquifer. For a finite network well the image approximation requires D at least ten screen radii. Boundary distance and T/S can trade off when boundary effects are poorly sampled.

<!-- Q -->
Constant extraction rate Q [m³/s]; positive for pumping. Supplied and held fixed, not inferred by curve fitting. Convert the field rate before entry: 1 L/s = 0.001 m³/s. Errors in Q directly bias the estimated transmissivity.

<!-- r -->
Distance r [m] from the pumping-well centre to the observation well. Supplied and fixed. Select pumping-well mode for a water level measured inside the pumped well; that mode uses the appropriate well geometry instead of an observation distance.

<!-- baseline -->
Unpumped reference level [m] in the same datum as the uploaded values. A fixed reference converts heads or depths to positive drawdown. It is not fitted. A datum or sign error affects the curve and its interpretation.

<!-- fit_window -->
Time interval used for fitting or derivative-plateau estimation. Time is logarithmic on this control. Choose a physically interpretable interval and inspect excluded early/late data; a narrower window can remove information needed to identify parameters.

<!-- solution -->
Choose a conceptual model supported by geology, construction and diagnostic behaviour. A small fitting error alone does not establish that the model is correct. Fitted and fixed quantities depend on the selected solution.

<!-- boundary -->
A no-flow boundary is represented by a same-sign image source; a specified-head boundary by an opposite-sign image. The boundary is straight and its head or flux perturbation is fixed. It is not a finite-conductance river boundary.

<!-- fitting -->
Manual values initialize the automatic fit; they are not automatically accepted estimates. Only the model's declared free parameters are adjusted. Geometry and other fixed inputs must come from independent evidence or sensitivity checks. Several parameter combinations may fit the same test. The algorithm fits drawdown; the derivative remains a diagnostic check.

<!-- reduction -->
Optional thinning in equally spaced log-time bins. One actual measurement near the median log time is retained from each occupied bin; the first and last observations are preserved. No new measurements are interpolated. Lower density can hide short flow regimes.

<!-- points_per_decade -->
Approximate maximum retained density per tenfold increase in time. A smaller value reduces the influence of densely sampled periods but may discard diagnostic detail. The endpoint rule can add points beyond this nominal density.

<!-- smoothing -->
Optional processing of drawdown before taking its derivative. None preserves the measured values. Moving average replaces each point by a local mean; Savitzky–Golay fits a local quadratic in sample index. Smoothing may shift or flatten diagnostic features, especially with irregular time spacing.

<!-- moving_window -->
Number of successive drawdown samples in the centred moving average. An odd window is used and shortened at record edges. A window of one leaves values unchanged. It is a point count, not a duration; always compare with the unsmoothed response.

<!-- savgol_window -->
Odd number of samples in the local quadratic smoothing window; reduced automatically if the record is shorter. This operates in sample index, so uneven time spacing matters. Use cautiously and compare with unprocessed data.

<!-- derivative_method -->
All methods estimate ds/dln(t), with units of length. Simple differences use adjacent observations; wider spacings or more distant neighbours reduce noise at the cost of temporal resolution. The method affects the diagnostic derivative, not the underlying aquifer equations.

<!-- derivative_spacing -->
Minimum logarithmic separation on each side for the spaced derivative methods. L = 0.2 means a time factor of about 10^0.2 = 1.58. Larger spacing reduces local noise but can blur short regimes; fewer derivative points are available near the ends.

<!-- derivative_neighbors -->
Index offset to the point on each side used for a weighted three-point slope. One selects immediate neighbours. Larger offsets span a wider interval and reduce detail; their physical time span depends on the measurement density.
