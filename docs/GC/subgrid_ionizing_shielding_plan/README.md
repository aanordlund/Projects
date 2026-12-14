# Subgrid shielding of ionizing radiation

*A minimal model to avoid artificial photoevaporation of unresolved accretion structures*

**DISPATCH / Massive star feedback + globular clusters** · William's next milestone · 14 December 2026 · Proposed implementation

## 1. Motivation

In cloud-scale simulations the inner disk is unresolved, and the first dense gas exposed to direct stellar EUV may lie in the middle of a disk or pseudodisk. Photoionization can then ablate gas at artificially large radii, where it is less tightly bound, potentially suppressing accretion or inducing spurious episodic growth. The goal is to correct the coupling of radiation to gas, not to change the sink accretion recipe.

![Three panels comparing the physical inner flow, coarse RT without shielding, and coarse RT with shielding](figures/shielding_cartoon.png)

*Schematic, not to scale. Gold: escaping EUV; red: absorbed EUV; tan: dense gas; dashed circle: numerical accretion boundary.*

## 2. Literature starting point

**[Jaura et al. (2022)](https://doi.org/10.1093/mnras/stac487).** Pop III simulations show that injecting ionizing photons outside the inner disk can produce spurious H II breakout. With injection below the local disk scale height, EUV is trapped in their simulations. This motivates an unresolved shielding correction, not a universal assumption of trapping.

**[Park, Ricotti & Sugimura (2023)](https://doi.org/10.1093/mnras/stad895).** In RAMSES-RT, photons are injected radially from the sink surface; EUV injection is suppressed where the local density exceeds 0.1 times the sink-formation density. Their sink radius is 8 cell widths (101 AU). We adopt this simple angular mask as a starting point, not its absolute density threshold.

## 3. Proposed model in DISPATCH

Assuming the present direct-source RT originates in the cell containing the sink, estimate an angular mask from the surrounding density and apply it to the outgoing stellar EUV characteristics. Let $R_{\rm sh}$ be a sampling radius independent of $R_{\rm acc}$. For each direction $\Omega$:

$$
T(\Omega) = \begin{cases}
0 & \text{if } \rho(R_{\rm sh},\Omega)>\rho_{\rm th},\\
1 & \text{otherwise}.
\end{cases}
$$

**$T=1$:** perform the usual RT from this source in this direction, without any correction. It does not imply that the gas is transparent. **$T=0$:** perform RT as if this source emitted no ionizing radiation in this direction. All other radiation is treated normally.

The mask modifies only the outgoing EUV from the particular source; it does not modify any cell opacity. For all other radiation (including nonionizing radiation from the same star), the opacity and RT of cells above the threshold remain unchanged. Blocked photons must not heat the sampled cells or be redistributed into open directions.

The sampling radius is not the radius of actual absorption or injection. Implement the mask on the outgoing characteristics from the source cell; verify the angular mapping in the current RT code.

**Unresolved emission:** record the blocked EUV luminosity, but do not reinject an assumed SED or momentum. Inner-disk emission, recombination radiation and unresolved photoevaporative flows are omitted; avoid synthetic observations dominated by these scales.

## 4. Where to measure shielding?

For each $R_{\rm sh}$, use only cells intersected on that spherical surface to compute $T$, not all cells inside the sphere. The surface density pattern is a proxy for the angular distribution of unresolved inner gas.

<p align="center">
  <img src="figures/shielding_sampling.png" width="310" alt="Sampling the density along equal-solid-angle directions on concentric spherical surfaces around a sink">
</p>

A volume-based mask would block a direction whenever it encounters any dense cell along the path. This can accumulate covering fractions from unrelated clumps at different radii and artificially shield resolved gas from its own photoevaporation.

Coarse grids can underestimate peak densities while broadening dense structures and overestimating their angular covering fraction. Test several sampling radii, including outside $R_{\rm acc}$, rather than assuming a single radius is reliable.

## 5. First deliverable: post-processing of existing non-RT runs

Use snapshots from an existing IMF run without RT that contains some actively growing massive stars. For each sink and snapshot, sample the AMR density on concentric spheres using equal-solid-angle directions (e.g. HEALPix). Compute the geometrically inferred blocked fraction:

$$
f=\frac{1}{4\pi}\int [1-T(\Omega)]\,d\Omega \approx \frac{N_{\rm blocked}}{N_{\rm dir}}.
$$

**Initial parameter scan (exploratory, not calibrated):**

| Parameter | Proposed values |
| --- | --- |
| Sampling radius | $R_{\rm sh}/\Delta x=2,5,10,20$; include $R_{\rm acc}$ explicitly. |
| Density threshold | $\rho_{\rm th}/\rho_{\rm sink}=0.01,0.1,0.5$; also record absolute density. |
| Resolution | Use 2–3 different values of `levelmax`; compare also at fixed physical radii and density thresholds. |
| Angular sampling | Increase $N_{\rm dir}$ until $f$ is stable; compare angular maps and time histories. |

**Outputs:** angular density/mask maps; $f$ versus radius, threshold, resolution, stellar mass and accretion rate; temporal variability; comparison with artificially coarsened fine snapshots if possible. Define $\rho_{\rm sink}$ consistently with the actual sink-formation criterion. This $f$ is a geometric proxy, not a measured physical EUV absorption fraction.

Also compare the angular shielding map $f(\Omega)=1-T(\Omega)$ with the axis inferred from $\mathbf{J}$, the angular momentum of the accreting gas used in the jet model. Quantify the angular dependence relative to this axis without imposing any alignment.

## 6. Alternative shielding prescription

If the density-based method fails, consider an idealized axisymmetric $f(\Omega)$ aligned with $\mathbf{J}$, using the same axis as the jet model. The preferred method does not assume a disk and can capture shielding by dense filaments.

## References

- Jaura et al. 2022, MNRAS 512, 116–136, [doi:10.1093/mnras/stac487](https://doi.org/10.1093/mnras/stac487).
- Park et al. 2023, MNRAS 521, 5334–5353, §2.5 & App. A4, [doi:10.1093/mnras/stad895](https://doi.org/10.1093/mnras/stad895).
