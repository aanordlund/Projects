# IMF peak versus sonic Mach number

**DISPATCH simulation plan · 11 December 2026**  
Draft for discussion — physical design agreed; AMR level convention confirmed by Åke; execution priorities proposed, remaining code-level settings to verify.

## Objective

Determine the Mach dependence of the IMF turnover in non-ideal MHD turbulence at fixed nominal virial parameter and mean-field Alfvénic Mach number. Use Larson scaling to vary the cloud environment while holding the physical resolution ladder fixed across Mach numbers. The primary numerical objective is to test convergence of both the absolute IMF peak and its dependence on Mach, without assuming any particular IMF theory. High-resolution disk-related fragmentation will be investigated separately if it disrupts an intermediate convergence plateau.

## Standalone summary tables

The same three tables below are also provided separately for easy sharing or embedding.

- Table 1: Physical parameters and root grid — [Markdown](IMF/imf_grid_plan_complete/tables/01_root_grid.md) · [PNG](IMF/imf_grid_plan_complete/tables/01_root_grid.png)
- Table 2: Matched physical refinement and mass resolution — [Markdown](IMF/imf_grid_plan_complete/tables/02_refinement_levels.md) · [PNG](IMF/imf_grid_plan_complete/tables/02_refinement_levels.png)
- Table 3: Parameters held fixed across the Mach sequence — [Markdown](IMF/imf_grid_plan_complete/tables/03_fixed_parameters.md) · [PNG](IMF/imf_grid_plan_complete/tables/03_fixed_parameters.png)

## 1. Physical setup and root grid

The reference cloud has $L=4$ pc, nominal $M_{\rm box}=3000\,M_\odot$, and sonic Mach number 10. Adopt $L\propto\mathcal M^2$, $\rho_0\propto\mathcal M^{-2}$ and $M_{\rm box}\propto\mathcal M^4$. At fixed temperature and mean-field Alfvénic Mach number this also preserves the physical mean magnetic field and surface density. The previous density normalization is retained exactly ($d_{\rm cgs}=1.2748\times10^{-20}$ at Mach 10).

| Quantity | Mach 8 | Mach $8\sqrt2$ (11.31) | Mach 16 | Mach $16\sqrt2$ (22.63) |
|:--|--:|--:|--:|--:|
| `l_pc` | 2.56 | 5.12 | 10.24 | 20.48 |
| `d_cgs` | 4.9796875d-21 | 2.48984375d-21 | 1.244921875d-21 | 6.224609375d-22 |
| Nominal box mass ($M_\odot$) | 1,228.8 | 4,915.2 | 19,660.8 | 78,643.2 |
| Box mass from exact density ($M_\odot$) | 1,234.4 | 4,937.6 | 19,750.3 | 79,001.4 |
| `B0` (Alfvén speed / sound speed) | 1.6 | 2.2627417 | 3.2 | 4.5254834 |
| Mean-field plasma beta | 0.78125 | 0.390625 | 0.1953125 | 0.09765625 |
| Root grid | 120³ | 240³ | 480³ | 960³ |
| `levelmin` | 7 | 8 | 9 | 10 |
| Patches per dimension | 5 | 10 | 20 | 40 |
| Root tasks | 125 | 1,000 | 8,000 | 64,000 |
| Allocated root cells incl. guards (millions) | 3.375 | 27 | 216 | 1,728 |
| Root cell size (AU) | 4,400.32 | 4,400.32 | 4,400.32 | 4,400.32 |
| Cells per nominal sonic length | **1.875** | **1.875** | **1.875** | **1.875** |
| Mean thermal Jeans length (pc) | 0.572 | 0.809 | 1.145 | 1.619 |
| Cells per mean Jeans length | **26.83** | **37.94** | **53.66** | **75.89** |
| First refinement density / mean density | 11.25 | 22.49 | 44.99 | 89.98 |
| Root memory proxy (GB) | 0.70 | 5.63 | 45 | 360 |

**Numerical assumptions.** Patch size 24³, three guard cells per side (30³ allocated cells per fully guarded array), dyadic refinement. Memory is a rough grid-array scaling of the old 375 GB estimate for 1024³ with 32³ patches, not a measured total resident memory. Fixed per-task overhead and AMR are not included. Åke's speed benchmarks use Mach 50 simulations with 1–2k sinks. The high-Mach case requires a real memory check against the approximately 700 GB usable node budget.

Physical estimates use $T=10$ K, $\mu=2.5$ and $c_s=0.18166$ km/s; use the production EOS sound speed to verify the final numbers. The nominal mass normalization differs from the exact density normalization by 0.46%. Nominal $\alpha_{\rm vir}=0.83$ uses $c_s\simeq0.18$ km/s and the nominal mass; the exact density and sound speed above give 0.849. Both conventions use total box mass and radius $L/2$, not the inscribed-sphere mass. The latter would give a parameter larger by $6/\pi$.

## 2. Matched physical refinement and mass resolution

Let $r$ be the number of dyadic refinement steps above the root grid. Then $\Delta x_{\min}=\Delta x_0/2^r$ with the same $\Delta x_0$ in every cloud. Åke confirmed the DISPATCH convention on 11 December 2026: the level is the nearest integer to the base-2 logarithm of the equivalent linear grid resolution, `nint(log2(N))`. The root grids therefore have `levelmin` = 7, 8, 9, 10, and `levelmax = levelmin + r`. At equal physical resolution the maximum level increases by one at every Mach step. Because the grid dimensions are not powers of two, calculate physical cell sizes from the actual root grid and refinement depth, not from $L/2^{l_{\max}}$; the cell sizes are 6.67% larger than those of the former power-of-two grids.

| AMR depth $r$ | Min. dx (AU) | Mach 8 | Mach 11.31 | Mach 16 | Mach 22.63 | Sink density (g/cm³) | Cell mass at sink threshold ($M_\odot$) | Acc. radius (AU) | Excl. radius (AU) |
|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| 5 | 137.51 | 12 | 13 | 14 | 15 | 2.294e-16 | 1.004e-3 | 550.04 | 1100.08 |
| 6 | 68.75 | 13 | 14 | 15 | 16 | 9.176e-16 | 5.022e-4 | 275.02 | 550.04 |
| 7 | 34.38 | 14 | 15 | 16 | 17 | 3.671e-15 | 2.511e-4 | 137.51 | 275.02 |
| 8 | 17.19 | 15 | 16 | 17 | 18 | 1.468e-14 | 1.255e-4 | 68.75 | 137.51 |
| 9 | 8.59 | 16 | 17 | 18 | 19 | 5.873e-14 | 6.277e-5 | 34.38 | 68.75 |
| 10 | 4.30 | 17 | 18 | 19 | 20 | 2.349e-13 | 3.138e-5 | 17.19 | 34.38 |

The thermal Jeans refinement density at cell width $\Delta x$ is

$$\rho_{\rm ref}(\Delta x)=\frac{\pi c_s^2}{G(8\Delta x)^2}.$$

At the finest level, the proposed sink threshold is four times the hypothetical next-refinement density, or 16 times the density triggering refinement from its parent level:

$$\rho_{\rm sink}=\frac{\pi c_s^2}{G(4\Delta x_{\min})^2},\qquad m_{\rm cell,sink}=\rho_{\rm sink}\Delta x_{\min}^3=\frac{\pi c_s^2\Delta x_{\min}}{16G}.$$

Thus the characteristic cell mass scales linearly with cell size. It is a transparent **mass-resolution proxy**, not a minimum sink mass, accretion increment, or completeness limit for the IMF. The same row also has identical physical accretion and exclusion radii, $4\Delta x$ and $8\Delta x$ respectively. Across Mach at a fixed row, the density threshold is constant in physical units, while its ratio to the mean density doubles at each Mach step.

## 3. Parameters held fixed across the Mach sequence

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

The nominal sonic scale is not fully resolved at root level. The purpose of matching root resolution is to control this limitation across Mach, not to claim that dissipation is identical. Measure velocity structure functions and actual Jeans resolution distributions in leaf cells; the refinement threshold of eight is not the typical local Jeans resolution.

## 4. Proposed execution priorities

![Color-coded simulation matrix](IMF/imf_grid_plan_complete/figures/run_matrix.svg)

1. Mach 11.31 pilot, in the order 68.75, 17.19, then 34.38 AU (levels 14, 16, 15). Look for a plateau and monitor memory, timing and sink formation.
2. Mach 8 and 16 at 34.38 AU; test the feasibility of Mach 22.63 at that same resolution early, without committing to all high-Mach runs. If needed, begin with a root/warm-up memory test before activating AMR.
3. Fill the three matched-resolution rows at 68.75, 34.38 and 17.19 AU, as feasibility and the pilot justify. Use at least three independent realizations for the principal comparisons if resources permit; reuse seeds across resolutions within a Mach family. One realization per cell is a pilot, not a final uncertainty estimate.
4. Extend coarser or finer only where scientifically useful. The 8.59 and 4.30 AU rows are conditional diagnostics for remaining convergence questions or the onset of suspected numerical disk fragmentation, not automatic production commitments. Their priority may change after the pilot.

Warm up each realization on the root grid for approximately 5–10 dynamical times (depending on magnetic saturation). Introduce AMR gradually without self-gravity or sinks. Enable gravity and sinks once the target turbulent state is established. Use the same forcing prescription throughout; monitor actual rms sonic and Alfvénic Mach numbers. For inexpensive low-Mach runs, consider concurrent jobs on one node rather than changing the physical resolution to improve parallel utilization.

## 5. Scientific strategy and convergence tests

![Two convergence tests](IMF/imf_grid_plan_complete/figures/convergence_strategy.svg)

**The figure is schematic, not data or a predicted Mach trend.** The same set of points can be viewed in two complementary directions:

- At fixed Mach (matrix columns): measure $m_{\rm peak}(\Delta x)$ and look for an intermediate plateau with repeat-to-repeat uncertainties.
- At fixed physical resolution (matrix rows): measure $m_{\rm peak}(\mathcal M)$ and repeat at multiple resolutions. An invariant Mach dependence may emerge before absolute masses converge; show both tests rather than assuming equal numerical bias from equal cell size.

Report both physical peak mass and peak mass normalized by a consistently defined mean-density Bonnor–Ebert mass. At fixed temperature along this Larson sequence $m_{\rm BE,0}\propto\mathcal M$. Fit or compare the Mach dependence at each matched resolution, without fixing its exponent to a theoretical value. Use the same peak estimator and compare at matched SFE (with stage selection to be agreed). Quantify seed scatter and correlated resolution differences. Check birth separation, disk/pseudodisk environments and the local Jeans distribution if new sinks proliferate at high resolution. A plateau is evidence for convergence within the adopted physics, not proof that all finer-scale fragmentation is artificial.

## 6. Before launching production

- Confirm Åke's production commit and solver; check that startup diagnostics report the expected `levelmin`, `levelmax` and physical `dx` using the confirmed level convention.
- Verify the refinement/sink threshold and radius settings, and unchanged accretion efficiency. Check warm-up/restart and early sink diagnostics.
- Measure actual per-patch and full-node peak resident memory, including guards, task descriptors, sink/gravity/AD work arrays and AMR support. Record task counts by level and timings.
- Decide the final SFE sampling points and number of independent seeds after the pilot. Record each namelist, seed, commit, diagnostic outputs and measured Mach number in the repository.

No production namelists or code modifications are included in this planning draft.
