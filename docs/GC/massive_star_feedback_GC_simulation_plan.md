# Massive star formation and feedback

*General simulation plan and immediate technical milestones*

**DISPATCH / Massive star feedback + globular clusters** · December 2026 · Working plan

## 1. Scientific objectives

The implementation of radiation transport (RT), nonequilibrium thermochemistry, protostellar jets and accreting stellar evolution models in DISPATCH provides the basis for two closely related scientific projects.

### A. The effect of stellar feedback on massive-star formation and the IMF

- How does feedback modify the mass assembly histories and formation times of massive stars? Under what conditions does accretion survive ionization breakout, and what ultimately terminates growth?
- How does feedback modify the IMF, particularly its high-mass slope, steepening and maximum stellar mass? How do these effects depend on cloud properties, especially surface density?
- What are the morphology, evolution and statistics of compact H II regions associated with accreting massive stars?

The simulations will provide a physical test of our interpretation of the OB-star and compact H II region luminosity functions and of the proposed modified ZAMS resulting from prolonged stellar mass assembly.

### B. The formation of massive clusters and globular clusters (GCs)

Extend the same framework to extreme gas surface densities and larger mass reservoirs: investigate the formation of extremely massive and supermassive stars, the joint effects of mass assembly and stellar evolution on maximum stellar mass, the regulation of the SFR and IMF, and the retention of enriched gas and formation of subsequent stellar populations. The first project establishes the numerical and physical basis for this more ambitious program.

## 2. Technical milestone 1 — Computational performance

**Main responsibility: Åke, in collaboration with William.** Make the integrated code fast enough to run simulations comparable to our current IMF runs with RT at a computational cost no more than approximately 2–3 times that of corresponding simulations without RT.

1. Integrate William’s developments into the current development version of DISPATCH.
2. Identify and address the principal computational bottlenecks in the integrated code.
3. Benchmark representative star-forming runs with a population of accreting stars and radiation sources, using comparable refinement, hardware and physical evolution intervals.
4. Measure cost per unit simulated physical time, including feedback-induced refinement, and establish the expected cost of a full production run.

> **Completion criterion:** demonstrate stable integrated operation and the target performance in representative production-like conditions. The goal is to enable science runs, not to pursue open-ended optimization.

## 3. Technical milestone 2 — Subgrid shielding

*A resolution-independent treatment of ionizing feedback*

**Main responsibility: William. Immediate priority.** At the planned spatial resolutions, the inner disk is unresolved. Direct EUV radiation may ablate the disk, pseudodisk or filaments at artificially large radii, leading to spurious termination or excessive intermittency of accretion. The objective is to implement and validate a subgrid shielding model that makes the resulting massive-star accretion reasonably insensitive to resolution over the range planned for production runs.

The starting prescription, motivated by Jaura et al. (2022) and Park et al. (2023), is described in the companion note [Subgrid shielding of ionizing radiation](subgrid_ionizing_shielding_plan.md). The following steps extend the initial non-RT diagnostic through actual implementation and validation.

1. **Measure the shielding geometry in non-RT runs.** Use existing IMF simulations containing actively growing massive stars. Compute the angular shielding map $f(\Omega)$ and its solid-angle average from density samples on spherical surfaces. Vary sampling radius and density threshold and compare 2–3 values of `levelmax`. Compare the angular pattern with the direction of the accreted angular momentum $\mathbf{J}$ used in the jet model, without imposing alignment.
2. **Select a prescription suitable for different resolutions.** Use the non-RT diagnostics to identify a robust choice or physically motivated scaling of sampling radius and density threshold. Compare angular maps and covering fractions at fixed physical scales as well as in cell units. If the density-based method fails, consider an idealized axisymmetric mask aligned with $\mathbf{J}$.
3. **Implement the angular mask in the direct-source RT.** Suppress only the selected source’s ionizing radiation in blocked directions, leaving cell opacities and all other radiation unchanged. Verify the angular mapping and record the blocked luminosity; do not reinject an assumed unresolved SED or momentum.
4. **Perform controlled RT tests.** Select a small number of representative growing massive stars or suitable restart intervals. Compare no RT, uncorrected RT and RT with shielding at 2–3 refinement levels, using matched initial conditions and feedback settings where possible. Initially control the source luminosity if needed to isolate the numerical effect; then test the coupled accreting stellar evolution models.
5. **Demonstrate convergence of accretion under feedback.** Compare accretion histories, time-averaged accretion rates, cumulative stellar mass growth, intermittency and the suppression relative to the corresponding non-RT runs. Examine ionized gas and the survival of the accreting structures. Use a common prescription across resolutions (or a justified resolution scaling), not independent tuning to force agreement. Account for physical variability; exact instantaneous histories need not coincide.

> **Completion criterion:** with RT and shielding, the accretion rate and cumulative mass growth must be reasonably converged across the intended production resolution range, with residual resolution sensitivity quantified and small enough to distinguish the physical effect of RT. Genuine feedback-induced termination of accretion must remain possible. A stable shielding fraction alone is not sufficient.

The acceptable residual differences and averaging intervals should be defined from the preliminary tests. Initial diagnostics and model development can proceed in parallel with technical milestone 1.

---

## Scientific simulation program

Once both technical milestones are achieved, the first production science milestone can begin. The detailed simulation matrix should be defined using the measured computational cost and validated resolution range.

## 4. Science milestone 1 — Massive-star growth and feedback

Use the current turbulent MHD IMF simulation framework and the corresponding no-feedback runs as controls. Mach 16 is a natural first candidate: its predicted maximum stellar mass is approximately 50 solar masses without feedback, corresponding to about 12 stars above 8 solar masses for a Salpeter IMF normalized to one star above 50 solar masses. This should provide a useful initial sample at relatively modest cost.

- Compare the effects of jets, RT and their combination against the no-feedback reference, selecting the minimum set of runs needed to isolate the relevant mechanisms.
- Measure mass assembly histories, formation times, the onset and evolution of ionization, the survival of accretion flows and the termination of stellar growth. Examine the SFR, IMF and maximum mass.
- Use the validated shielding prescription and resolution range. Full convergence of the IMF peak is not required for this first investigation; reliable coupling of ionizing feedback to massive-star accretion is essential.

**Scientific deliverable:** a quantitative investigation of the regulation of massive-star growth by feedback, including ionization breakout and its consequences for formation times.

## 5. Science milestone 2 — Statistics and environmental dependence

Extend to Mach 22 if needed for a larger population of massive stars and a stronger statistical basis for the high-mass IMF and compact H II regions. The current Mach-number sequence has constant mean surface density, so additional runs will be required to determine the explicit dependence of massive-star growth on surface density. Further resolution studies may be needed for the low-mass IMF.

Possible complementary papers will address compact H II region morphology, variability and population statistics, and the effects of feedback on the IMF. Synthetic observations should avoid diagnostics dominated by unresolved inner emission. Ideally, these papers will exploit the same suite of simulations.

## 6. Science milestone 3 — Massive-cluster and GC formation

Extend the simulations to progressively higher surface densities and larger mass reservoirs. Investigate the growth of extremely massive and supermassive stars and the collective effects of feedback on the formation of massive clusters. Further developments will include stellar winds, very massive accreting stellar evolution, chemical enrichment and subsequent stellar populations. A different global setup may be necessary for gas retention, gas expulsion and the formation of bound clusters.

The detailed parameters and additional technical requirements for this more ambitious project will be defined separately, building on the results of the initial massive-star feedback simulations.

> **Immediate path:** code integration and performance benchmarks (Åke) in parallel with development and convergence tests of the subgrid shielding model (William), followed by the first production simulations of massive-star growth with feedback.
