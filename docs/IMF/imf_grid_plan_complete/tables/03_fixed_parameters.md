# Table 3. Parameters held fixed across the Mach sequence

| Quantity | Adopted value / prescription |
|:--|:--|
| Temperature and mean molecular weight | 10 K; 2.5 (calculation convention, confirm EOS) |
| Reference cloud | Mach 10; 4 pc; nominal 3,000 solar masses |
| Nominal virial parameter, total box mass | 0.83 (0.849 from exact inputs above) |
| Mean-field Alfvénic Mach number | 5 |
| Mean physical magnetic field | 7.27 microgauss (Gaussian units, exact inputs above) |
| Surface density | 187.5 solar masses/pc² nominal (188.35 exact) |
| Nominal sonic length $L/\mathcal M^2$ | 0.04 pc = 8,250.59 AU |
| Root physical resolution | 0.0213333 pc = 4,400.32 AU |
| Root cells per sonic length | 1.875 |
| Patch / guard size | 24³ / 3 on each side |
| Jeans refinement criterion | 8 cells per thermal Jeans length |
| Jeans length at sink threshold | 4 finest cells |
| Sink accretion / exclusion radii | 4 / 8 finest cells |
| Sink accretion efficiency | 0.5 |
| Boundary conditions | Periodic |
| Turbulent driving | Same established forcing prescription; large-scale modes k=1–2; verify actual rms Mach |
| Non-ideal MHD | Same ambipolar diffusion prescription; verify any physical density scales in it |
| Physics activation | Warm-up without self-gravity or sinks; gradual AMR; then enable gravity and sinks |
| Resolution comparison | Same physical dx, sink density, cell mass proxy and sink radii in each matched row |
| Statistical comparison | Same IMF estimator and matched evolutionary stage (e.g. SFE); use paired seeds across resolutions |

Physical sink density, cell mass and sink radii are fixed within each matched-resolution row, not across the entire resolution ladder.

[Full plan and calculation conventions](IMF/imf_grid_plan_complete/README.md)
