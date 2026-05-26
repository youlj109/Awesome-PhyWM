# Generated Survey Tables

Generated from `benchmark_law_matrix_v0.csv` and `method_taxonomy_v0.csv`.

## Assets

- `benchmark_law_heatmap_v0.svg`: visual heatmap for the benchmark-law matrix.
- `fig1_lineage_convergence_v0.svg`: lineage/convergence concept map.
- `fig2_physical_consistency_layers_v0.svg`: layered physical consistency summary.
- `fig3_physics_entry_pipeline_v0.svg`: where physics enters the pipeline.
- `fig4_representation_spectrum_v0.svg`: representation spectrum summary.
- `fig6_failure_modes_grid_v0.svg`: failure-mode taxonomy.
- `fig7_method_design_space_v0.svg`: method design-space summary with taxonomy counts.
- `fig8_evaluation_loop_v0.svg`: physical evaluation reporting loop.
- `fig9_survey_takeaways_v0.svg`: compact survey-level takeaways.
- `fig10_representative_method_map_v0.svg`: representative paper map by grounding strategy.
- `fig11_research_roadmap_v0.svg`: research roadmap from plausible video to actionable simulator.
- `benchmark_law_matrix_latex_v0.tex`: LaTeX-ready benchmark-law matrix.
- `method_taxonomy_latex_v0.tex`: LaTeX-ready method taxonomy.

## Benchmark-Law Legend

- `0`: not covered.
- `1`: weak or indirect coverage.
- `2`: explicit coverage.
- `3`: quantitative, interactive, or closed-loop coverage.

## Coverage Summary

| Property | Mean score | Explicit-or-better benchmarks |
|---|---:|---:|
| Gravity | 1.28 | 11/32 |
| Object permanence | 1.34 | 12/32 |
| Geometry/scale | 1.41 | 11/32 |
| Contact/support | 1.12 | 11/32 |
| Collision response | 1.25 | 15/32 |
| Friction/material | 0.97 | 10/32 |
| Momentum/energy | 0.44 | 4/32 |
| Deformation/elasticity | 0.50 | 4/32 |
| Fluid dynamics | 0.44 | 3/32 |
| Optics/reflection | 0.34 | 3/32 |
| Action causality | 0.94 | 5/32 |
| Counterfactual validity | 0.88 | 7/32 |
| Long-horizon stability | 1.00 | 7/32 |
| Closed-loop evaluation | 0.47 | 5/32 |

## Method Entry-Point Counts

| Entry point | Count |
|---|---:|
| Representation | 36 |
| Dynamics | 28 |
| Objective | 23 |
| Control | 18 |
| Inference | 13 |
| Data | 12 |
| Evaluation | 4 |
