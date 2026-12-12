# Table 1. Physical parameters and root grid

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

Memory is a preliminary root-grid array proxy; AMR and fixed task overhead are excluded. Nominal and exact box masses are both shown.

[Full plan and calculation conventions](IMF/imf_grid_plan_complete/README.md)
