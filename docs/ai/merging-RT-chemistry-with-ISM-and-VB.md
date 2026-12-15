# Merging RT and RT chemistry with ISM and VB

Use the up-to-date development candidate as the integration base for
William Lake's RT and thermochemistry work and Andrius Popovas's diffuse
RT, flux correction, and framework work. Aake will require Popovas to
compact his branch before it is considered for merging. This hand-off
records the December 15, 2026 source audit and the proposed integration
sequence.

## Audited branch tips

| Branch | Audited tip |
| --- | --- |
| `26-12-05-dev-candidate` | `c6a338268` |
| `origin/16-07-2026-rt-chem-merge-candidate` | `26067f318` |
| `origin/26-11-25-dev-candidate` | `3c7360ccd` |

All three tips matched the server. Dev contained `origin/development`
and was 32 commits ahead. The local Popovas ref at `4a76dbf0f` was 127
commits behind the published tip, so the audit used the published ref.
The common ancestor of dev and Lake was `0300f90243`. Dev and Popovas
shared the later ancestor `da1cba528`.

Pairwise trial merges reported 26 conflicted paths for dev and Lake,
15 for dev and Popovas, and 27 for Lake and Popovas. Five files
conflicted in every pair: `interp_mod.f90`, `snapshots_mod.f90`,
`solver_mod.f90`, `refine_mod.f90`, and `task_mod.f90`. Some shared
files merged automatically and still need review, including the Lake
changes to shutdown and standard ISM accretion. The trials used temporary
Git objects. No builds or simulations were run. The dev checkout had a
separate uncommitted radius-mask change to the standard ISM accretion
sums. Account for it independently if it is still present.

## Popovas's compaction

Use the [compaction contract](compaction_contract.md). Compare the
compacted endpoint directly with the agreed source tip and record
intentional differences. Preserve behavior and order the commits by
dependency. The published history already contains changes that cancel
out. For example, `7eb7731aa` removed the unused `stream_flux` path
while retaining streamed EMFs.

- **Diffuse RT.** In Volleyball's `RT_SOLVER=diffuse`, `a639a67759`
  lays out contiguous planes in each ray frame, computes opacity and
  source-function logs once per patch, and accumulates heating directly.
  Preserve the related ray geometry, boundary heating, effective
  temperature, and optional log-linear kernel changes. Lake's
  `point_chem_diffuse` uses a separate transport implementation. Any
  transfer of the optimization needs its own numerical comparison.
- **Flux and EMF correction.** Keep it independently reviewable and
  off by default. It introduces face and edge registers, MPI payloads,
  and AMR settlement rules. The EMF path requires the divergence
  cleaner to be off. Measure cost before considering it for production
  ISM runs. Review its interaction with the existing coarse–fine
  magnetic field treatment.
- **Framework.** Retain standalone fixes as distinct changes where
  practical. `3ec83a91e` fixes an undefined MPI completion result for
  messages with no requests, still present at both other audited tips.
  Review `f9c86940d` for rank-0 run-control flag distribution. Compare
  `281b1bf00` against dev's slot retention and Lake's rotation of each
  accepted step. A neighbor still at the initial time must be able to
  read the initial state after a short first step.

## Lake's RT and chemistry and generic fixes

Review `Stromgren_diffuse` as a coupled configuration with
`point_chem_diffuse`, `rt_chem` EOS and cooling, `ramses/hlld_eos_chem`,
and `ISM_chem_rt`. Review the chemistry sink and restart path with
William Lake. Reconcile the four-field chemistry layout and legacy
seven-field restart mapping with dev's passive-scalar indexing.
Preserve the dev rank-local version-5 sink reader while adding the
RT jet-delivery companion and its snapshot-close hook. The audited dev
tip has an undeclared `x_hpq` reference in its older chemistry sink.

Two Lake changes are candidates for separate dev fixes:

- **Density bracketing** from `df6dd5272`. Correct the startup upper
  bound in `patch_t%low_density_bracket` and use the selected time slot
  consistently when reading density and scaling per-volume fields.
- **Standard ISM accretion throttles** from `171345cb7`. Compute `dv`
  before using it in `use_erel` and handle zero speed and coincident
  cell and sink positions in `use_vangle`. Lake's patch guards the
  speed denominator. The radius denominator still needs review.

The same mixed commit repairs undefined try-lock results when locking
is disabled. Review acquire and release pairs before adopting its
nested-lock depth and owner changes. Dev already widened the rank and
thread filename buffers and has its own turbulent momentum accumulator.

## Proposed integration sequence

1. Recheck the refs after Popovas supplies the compacted branch. Review
   generic fixes on dev by topic.
2. Agree on the shared AMR, neighbor, task-time, MPI, and output
   behavior with both authors. Preserve dev's receive-stream ownership,
   ordered neighbor publication, and buffered output contracts when
   reviewing Lake's topology gate, STALL recovery, dispatcher cooling
   assistance, and shutdown drain. Compare the time slices and
   ownership of authoritative magnetic faces across Lake's upper-face
   CT, dev's `ce38583a5` active restriction, and Popovas's EMF registers.
   See the [invariant procedures](invariant_procedures.md),
   [task MPI ownership contract](task_mpi_ownership_contract.md), and
   [derefinement handoff](divb_derefinement_handoff.md).
3. Bring in the two RT developments in buildable steps. Establish a
   baseline for each before comparing the integrated behavior. Exercise
   ordinary ISM, Volleyball diffuse RT, and RT chemistry. Check fresh
   starts, restart compatibility, threaded and MPI progress, and
   output at the intended epoch. At the audited RT tip the benchmark
   runner references `analyze.py` and four case namelists absent from
   its tracked tree.
4. Evaluate flux correction separately using conservation and magnetic
   divergence tests and a representative ISM cost comparison.

## Shared project

The proposed invite-only ChatGPT Project is **Merging RT and
RT-chemistry with ISM and VB**, for Aake Nordlund, Andrius Popovas, and
William Lake. Use it for the audit, decisions, and validation evidence.
Each collaborator can use Codex in their own DISPATCH2 checkout, with
Bitbucket for branches and code review. Project creation and invitations are pending. Use the ChatGPT web sidebar
to create it and the project's Share dialog to invite members.
See the [ChatGPT Projects guide][projects].

[projects]: https://help.openai.com/en/articles/10169521-projects-in-chatgpt
