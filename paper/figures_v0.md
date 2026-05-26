# Figure Drafts for the TPAMI Survey

These figure drafts are designed for the manuscript:

**From Visual Realism to Physical Validity: A Survey on Physically Consistent World Models**

They are written in Mermaid-style sketches so the conceptual structure is easy to revise before making polished vector figures.

## Generated SVG Assets

The current script `generate_survey_assets.py` now generates the following SVG figures:

| Asset | Manuscript role | Main message |
|---|---|---|
| `fig1_lineage_convergence_v0.svg` | Introduction / Figure 1 | RL world models, neural simulators, video generators, interactive worlds, and embodied systems converge on physical validity. |
| `fig2_physical_consistency_layers_v0.svg` | Definition / Figure 2 | Physical consistency is layered, from appearance continuity to closed-loop stability. |
| `fig3_physics_entry_pipeline_v0.svg` | Method taxonomy / Figure 3 | Physics can enter through data, representation, dynamics, objectives, inference, or evaluation. |
| `fig4_representation_spectrum_v0.svg` | Representation section / Figure 4 | Visual scale and physical auditability pull representations in different directions. |
| `benchmark_law_heatmap_v0.svg` | Benchmark section / Figure 5 | Current benchmarks cover physical properties unevenly. |
| `fig6_failure_modes_grid_v0.svg` | Failure-mode section / Figure 6 | Physically inconsistent models fail in distinct, diagnosable ways. |
| `fig7_method_design_space_v0.svg` | Method synthesis figure | Current work concentrates on representation, dynamics, and objective-level physics injection. |
| `fig8_evaluation_loop_v0.svg` | Evaluation protocol figure | Physical evaluation needs properties, observables, judges, interventions, and failure slices. |
| `fig9_survey_takeaways_v0.svg` | Summary / graphical abstract candidate | Five core takeaways of the survey. |
| `fig10_representative_method_map_v0.svg` | Literature synthesis / reading map | Representative methods can be grouped by implicit alignment, explicit control, structured state, and interaction. |
| `fig11_research_roadmap_v0.svg` | Roadmap / conclusion figure | The field should move from plausible videos to actionable physical simulators through data, state, dynamics, evaluation, and closed-loop trust. |

Recommended TPAMI figure set for the main paper: Figures 1, 2, 3, 4, 5, 8, and 11. Figures 6, 7, 9, and 10 can be used in the supplement, graphical abstract, or presentation version.

## Figure 1. From Latent World Models to Physically Consistent World Models

Purpose: establish lineage and scope.

```mermaid
flowchart LR
  A["Model-Based RL World Models<br/>latent imagination, planning"] --> B["Neural Physical Simulators<br/>objects, particles, graph dynamics"]
  B --> C["Video Generation as World Simulation<br/>large-scale visual future synthesis"]
  C --> D["Interactive World Models<br/>action-conditioned rollouts"]
  D --> E["Embodied / Driving World Models<br/>robotics, autonomous driving, closed-loop evaluation"]
  E --> F["Physically Consistent World Models<br/>visual realism + physical validity"]

  A -. "PlaNet, Dreamer, IRIS" .-> F
  B -. "Interaction Networks, GNS, HNN/LNN" .-> F
  C -. "Sora, CogVideoX, Lumiere" .-> F
  D -. "Genie, Matrix-Game, WorldCam" .-> F
  E -. "DriveDreamer, GAIA-2, RoboScape" .-> F
```

Design note: the final visual should not look like a timeline only. It should show convergence: different communities arrive at the same need for physical validity.

## Figure 2. Layered Physical Consistency

Purpose: define the core concept of the paper.

```mermaid
flowchart TB
  L10["Closed-loop stability<br/>does consistency survive repeated interaction?"]
  L9["Counterfactual validity<br/>do altered physical conditions change outcomes correctly?"]
  L8["Action causality<br/>do actions produce plausible consequences?"]
  L7["Conservation constraints<br/>mass, volume, momentum, energy when applicable"]
  L6["Material behavior<br/>rigid, elastic, plastic, fluid, granular, cloth"]
  L5["Dynamic consistency<br/>forces, gravity, contact, collision, friction"]
  L4["Kinematic consistency<br/>velocity, acceleration, trajectory smoothness"]
  L3["Geometric consistency<br/>3D structure, scale, occlusion, camera motion"]
  L2["Temporal coherence<br/>smooth evolution over time"]
  L1["Appearance continuity<br/>identity, texture, shape persistence"]

  L10 --> L9 --> L8 --> L7 --> L6 --> L5 --> L4 --> L3 --> L2 --> L1
```

Design note: use a pyramid or stacked layers. Lower layers are necessary but insufficient; higher layers are more task/action dependent.

## Figure 3. Where Physics Enters the Pipeline

Purpose: summarize the method taxonomy.

```mermaid
flowchart LR
  P["Prompt / Observation / Action"] --> D["Data<br/>physical events, simulators, robot interaction"]
  D --> R["Representation<br/>tokens, objects, particles, 3DGS, geometric hierarchy, simulator state"]
  R --> M["Dynamics<br/>learned model, graph simulator, force fields, ODE/Hamiltonian/Lagrangian, differentiable physics"]
  M --> G["Generation / Prediction<br/>video, 3D rollout, action-conditioned future"]
  G --> C["Correction / Verification<br/>test-time optimization, simulator-in-the-loop, neuro-symbolic feedback, agentic replanning"]
  C --> E["Evaluation<br/>law-specific benchmark, closed-loop task, quantitative physical probe"]

  O["Objectives<br/>losses, rewards, RL, DPO, preferences"] --> M
  O --> G
  E -. "feedback for alignment" .-> O
```

Design note: the final figure should emphasize that physics can enter at multiple points simultaneously. Hybrid methods are likely the future.

## Figure 4. Representation Spectrum

Purpose: distinguish dynamic rendering from physical simulation.

```mermaid
flowchart LR
  A["Pixels / Frames<br/>high visual coverage<br/>low physical explicitness"]
  B["Latent Tokens<br/>scalable sequence modeling<br/>entangled physical variables"]
  C["Objects / Slots<br/>identity and relations<br/>useful for causality"]
  D["Particles / Fields<br/>natural for fluids, cloth, granular matter"]
  E["3D / 4D Gaussians<br/>renderable geometry and dynamics"]
  F["Physics-Native Latents / Simulator States<br/>phase space, action functionals, poses, velocities, contacts, materials"]

  A --> B --> C --> D --> E --> F

  V["Visual Fidelity"] -. "usually easier on left" .-> A
  X["Physical Interpretability"] -. "usually easier on right" .-> F
```

Design note: the final figure should avoid implying a strict hierarchy. The core message is trade-off and possible hybridization.

## Figure 5. Benchmark-Law Matrix Heatmap

Purpose: main survey contribution figure.

Generated asset: `benchmark_law_heatmap_v0.svg`, produced from `benchmark_law_matrix_v0.csv` by `generate_survey_assets.py`.

Recommended rows:

- Gravity
- Object permanence
- Geometry/scale
- Contact/support
- Collision response
- Friction
- Momentum
- Elasticity/deformation
- Fluid dynamics
- Optics/reflection/refraction
- Material identity
- Action causality
- Counterfactual validity
- Long-horizon stability
- Closed-loop safety

Recommended columns:

- VideoPhy
- PhyGenBench
- VBench-2.0
- PhyCoBench
- IPV-Bench
- Physics-IQ
- VideoPhy-2
- T2VPhysBench
- PhyWorldBench
- WorldModelBench
- Physion-Eval
- WorldBench
- PhyGround
- PhysInOne
- PDI-Bench
- WorldMark
- MIND
- WorldArena
- WorldLens
- AV-Phys Bench
- QuantiPhy

Suggested cell values:

- 0: not covered
- 1: weak or indirect coverage
- 2: explicitly covered
- 3: quantitatively or interactively evaluated

Design note: use a blue-gray heatmap, not a rainbow heatmap. Annotate the right side with judge type: VLM, human, simulator, quantitative, closed-loop.

## Figure 6. Failure Modes of Physically Inconsistent World Models

Purpose: make the paper visually memorable.

Panels:

1. **Appearance failure:** object identity or texture changes.
2. **Geometry failure:** object scale or occlusion becomes impossible.
3. **Kinematic failure:** sudden teleportation or impossible acceleration.
4. **Dynamic failure:** object floats, penetrates, or ignores collision.
5. **Material failure:** liquid behaves rigidly or cloth behaves like metal.
6. **Action failure:** user action does not produce plausible effect.
7. **Counterfactual failure:** changed force/mass/obstacle does not change outcome.
8. **Closed-loop failure:** drift accumulates under repeated interaction.

Design note: this can be a conceptual illustration rather than generated examples. For publication, use either synthetic toy scenes or author-drawn vector panels to avoid licensing issues.
