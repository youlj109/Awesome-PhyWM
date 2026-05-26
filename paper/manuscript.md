# From Visual Realism to Physical Validity: A Survey on Physically Consistent World Models

**Authors:** To be filled

**Target venue:** IEEE Transactions on Pattern Analysis and Machine Intelligence (TPAMI)

## Abstract

World models have re-emerged as a central paradigm for building general-purpose intelligent systems. In reinforcement learning, they support planning through latent imagination; in video generation, they promise controllable simulation of open-ended visual futures; in robotics and autonomous driving, they are increasingly used as data engines, policy training environments, and predictive substrates for closed-loop decision making. Yet the recent success of visual world models has also exposed a fundamental limitation: visual realism is not physical validity. A video may look plausible while violating gravity, contact, object permanence, material behavior, causal action effects, or long-horizon consistency. Such failures are tolerable for short-form visual synthesis but become critical when world models are used for planning, control, safety validation, or scientific reasoning.

This survey reviews physically consistent world models through the lens of visual understanding, generation, and interaction. We first trace the evolution of world models from latent model-based reinforcement learning to large-scale video simulators and embodied world foundation models. We then propose a layered definition of physical consistency, spanning appearance continuity, temporal coherence, geometry, kinematics, dynamics, material behavior, conservation constraints, action causality, counterfactual validity, and closed-loop stability. Based on this definition, we organize the literature by where physical grounding enters the modeling pipeline: data, representation, dynamics modules, training objectives, inference-time correction, and evaluation. We cover classical neural physical simulators, object-centric dynamics, differentiable physics, physics-native latent dynamics, dynamic 3D/4D representations, physics-grounded video generation, Gaussian physical world models, robotic and visuo-tactile world models, autonomous-driving simulators, and interactive game-like environments. We further review benchmarks for physical reasoning and world-model evaluation, and argue for a benchmark-law matrix that explicitly maps evaluation datasets to physical properties and failure modes. Finally, we discuss open challenges, including scalable physical supervision, long-horizon interactive drift, multimodal grounding, reliable physical judges, non-rigid and fluid dynamics, and the tension between learned priors, explicit simulators, and structure-preserving physical principles.

## Keywords

World models, physical consistency, video generation, physical reasoning, differentiable physics, embodied AI, autonomous driving, robotics, 3D Gaussian splatting, benchmarks.

## 1. Introduction

The phrase *world model* has acquired several meanings across machine learning communities. In model-based reinforcement learning, a world model is a learned predictive model that enables an agent to imagine future trajectories before acting [@ha_worldmodels_2018; @hafner_planet_2018; @hafner_dreamer_2019; @hafner_dreamerv3_2023]. In robotics, it may be a learned dynamics model, a task simulator, or a structured representation of objects and affordances. In autonomous driving, it often denotes a generative or predictive model of multi-agent traffic evolution [@wang_drivedreamer_2023; @wang_drivewm_2023; @gao_vista_2024; @hu_gaia2_2025]. In the recent video-generation literature, large-scale generative models have been described as emerging world simulators because they can synthesize visually coherent futures from text, images, camera controls, or user actions [@openai_sora_2024; @bruce_genie_2024; @agarwal_cosmos_2025].

This convergence is exciting but conceptually dangerous. A model that generates photorealistic video is not necessarily a model of the physical world. A model can produce smooth motion while violating Newtonian dynamics; it can maintain high perceptual quality while changing object identity; it can render convincing 3D structure while failing under contact, occlusion, or counterfactual intervention. As generative world models move from media synthesis toward planning, robotics, embodied interaction, and safety-critical simulation, these failures become more than visual artifacts. They become failures of physical validity.

We therefore ask a basic question: **what does it mean for a visual world model to be physically consistent?** The answer is not captured by a single metric. Physical consistency includes temporal continuity, geometric coherence, object permanence, kinematic plausibility, force-motion relations, contact and collision behavior, material response, conservation laws, causal effects of actions, and stable long-horizon evolution. Different applications require different subsets of these properties. A text-to-video model may need to preserve gravity and object permanence; a driving world model must preserve traffic dynamics and closed-loop action consequences; a manipulation world model must reason about contact, friction, mass, deformability, and affordances; an interactive game world model must remain stable over many action-conditioned rollouts.

Existing surveys cover important adjacent areas, including physics-informed computer vision [@chen_physics_informed_cv_2023], video-generation physics cognition [@li_physics_cognition_video_2025], world models for embodied AI [@survey_embodied_worldmodels_2025], world models for autonomous driving [@survey_driving_worldmodels_2025], and 3D/4D world modeling [@survey_3d4d_worldmodeling_2025]. Recent position work also argues that generative video engines must be reframed as actionable simulators rather than visually persuasive pixel predictors [@chen_actionable_simulators_2026], and mechanistic analyses of video-generation world models emphasize the separation between state and dynamics [@mechanistic_video_worldmodels_2026]. However, the field still lacks a survey that uses **physical validity** as the primary organizing principle. This perspective cuts across architecture, modality, and application domain. It connects classical neural simulators and differentiable physics to recent diffusion world models; it connects physical reasoning benchmarks to VLM-based video evaluation; and it distinguishes dynamic rendering from physically grounded simulation.

This survey aims to fill that gap. Rather than asking only which architectures can generate long videos, we ask which physical regularities they preserve, how those regularities are represented or learned, where physical priors enter the pipeline, and how such properties can be evaluated.

### 1.1 Scope

We focus on visual and multimodal world models that predict, generate, simulate, or evaluate the evolution of physical scenes. This includes:

- latent world models for model-based reinforcement learning;
- neural physical simulators and object-centric dynamics models;
- differentiable physics engines and simulator-in-the-loop methods;
- video-generation models framed as world simulators;
- physics-grounded text-to-video and image-to-video generation;
- 3D/4D dynamic representations, including NeRFs and Gaussian splatting;
- robotic, visuo-tactile, and embodied world models;
- autonomous-driving world models and closed-loop evaluation;
- benchmarks for physical reasoning and physical consistency.

We do not attempt to survey all video generation, all robotics, or all physical simulation. Instead, we use these areas as evidence for a central thesis: **a world model becomes actionable only when its generated futures preserve the physical invariants required by the downstream task.**

### 1.2 Contributions

This survey makes four contributions.

First, we propose a layered definition of physical consistency for world models, ranging from low-level visual continuity to high-level causal and counterfactual validity.

Second, we organize physically consistent world models by where physics enters the modeling pipeline: data, representation, dynamics, objective, inference, and evaluation.

Third, we connect historically separate literatures: model-based RL, neural simulators, physics-informed vision, dynamic 3D representations, video generation, robotics, autonomous driving, and benchmark design.

Fourth, we advocate for a benchmark-law matrix, in which evaluation datasets are mapped to explicit physical properties, such as gravity, collision, contact, friction, material behavior, object permanence, and action causality.

### 1.3 Relationship to existing surveys

Several recent surveys address adjacent areas, but none uses physical validity as the primary axis across video generation, embodied interaction, 3D/4D representations, and evaluation. Table 1 summarizes the distinction.

**Table 1. Existing surveys and the position of this survey.**

| Survey direction | Representative works | Primary focus | Gap addressed here |
|---|---|---|---|
| Physics-informed computer vision | Physics-Informed Computer Vision [@chen_physics_informed_cv_2023] | Physics priors for recognition, reconstruction, and inverse problems | Does not center large-scale visual world models, interactive generation, or closed-loop evaluation. |
| Physics in video generation | Physics Cognition in Video Generation [@li_physics_cognition_video_2025] | How video generators represent or violate physical regularities | Mostly video-generation-centric; less emphasis on RL lineage, robotics, driving, 3D/4D physical state, and benchmark-law mapping. |
| Video generators as world models | Efficient and mechanistic video-world-model surveys [@video_wm_paradigms_2026; @mechanistic_video_worldmodels_2026] | Architectures, efficiency, state, and dynamics of video-generation world models | Does not use physical validity and law-specific evaluation as the central organizing axis. |
| Embodied world models | Embodied AI world-model surveys [@survey_embodied_worldmodels_2025] | Agent learning, planning, and embodied interaction | Physical consistency appears as one requirement among many rather than the organizing principle. |
| Driving world models | Autonomous-driving world-model surveys [@survey_driving_worldmodels_2025] | Multi-agent driving prediction, simulation, and planning | Domain-specific; does not connect driving consistency to general physical evaluation or video foundation models. |
| 3D/4D world modeling | 3D/4D world-modeling surveys [@survey_3d4d_worldmodeling_2025] | Dynamic reconstruction, rendering, and scene representation | Representation-centric; often separates geometry from dynamics and physical validity. |
| Actionable simulator position papers | From Generative Engines to Actionable Simulators [@chen_actionable_simulators_2026] | Conceptual argument for causal, constraint-aware, closed-loop simulators | Provides motivation but not a broad method taxonomy, representation taxonomy, and benchmark-law matrix. |
| This survey | Physically consistent world models | Physical validity across representation, dynamics, generation, interaction, and evaluation | Provides layered definition, physics-entry taxonomy, and benchmark-law matrix. |

### 1.4 Survey protocol and selection criteria

The literature covered in this survey was collected through a broad search over arXiv, project pages, benchmark repositories, and existing surveys, with the working draft updated through May 26, 2026. We used combinations of terms including *world model*, *physical consistency*, *physics-grounded video generation*, *video generation as world simulation*, *differentiable physics*, *physical reasoning benchmark*, *Gaussian world model*, *embodied world model*, *driving world model*, *interactive world model*, *geometric world model*, and *visual physics dataset*. We then expanded the pool through citation chasing from surveys, benchmark papers, and recent method papers.

We prioritize papers according to three criteria. First, a paper should contribute directly to physical validity in world modeling, either by proposing a physical representation, dynamics model, alignment objective, inference mechanism, or benchmark. Second, it should help explain the historical or technical lineage of the field, even if it is not itself a recent visual world model. Third, it should clarify an important boundary case, such as the difference between dynamic rendering and physical simulation, or between VLM-based plausibility judgment and quantitative physical measurement. General video-generation and robotics papers are therefore included selectively when they define the substrate on which physically consistent world models are built.

## 2. From Latent Imagination to Visual World Simulators

### 2.1 World models in model-based reinforcement learning

The modern neural world-model lineage is often traced to the "World Models" framework, which used a variational autoencoder, a recurrent dynamics model, and a controller trained in imagined rollouts [@ha_worldmodels_2018]. Subsequent work such as PlaNet learned latent dynamics for planning directly from pixels [@hafner_planet_2018], while Dreamer learned policies by backpropagating value estimates through imagined latent trajectories [@hafner_dreamer_2019]. DreamerV2 and DreamerV3 demonstrated that learned world models could scale to Atari and diverse control domains [@hafner_dreamerv2_2020; @hafner_dreamerv3_2023]. Transformer-based approaches such as IRIS further showed that sequence models can serve as sample-efficient world models in discrete environments [@micheli_iris_2022].

In this lineage, a world model is not primarily a photorealistic generator. It is an internal predictive mechanism useful for action selection. The model need not render the world perfectly, but it must preserve task-relevant dynamics well enough for planning. This point is crucial for physically consistent visual world models: physical validity is not identical to visual fidelity, but neither can it be reduced to task reward alone. A robot might exploit a learned model's physical inaccuracies; a video generator might hide violations behind plausible textures. The challenge is to preserve physical regularities in a form that remains useful for both perception and action.

### 2.2 Video generation as world simulation

Recent video generation systems have dramatically changed what world models look like. Large text-to-video and image-to-video models can synthesize high-resolution, temporally coherent videos with rich objects, camera motion, and scene dynamics [@cogvideo_2022; @makeavideo_2022; @imagenvideo_2022; @phenaki_2022; @stable_video_diffusion_2023; @videopoet_2023; @lumiere_2024; @cogvideox_2024]. OpenAI's Sora report explicitly framed video generation models as world simulators, arguing that scaling video models yields emergent abilities such as 3D consistency, object permanence, and long-range coherence [@openai_sora_2024].

This framing is powerful but incomplete. Video models trained on internet-scale data learn strong statistical priors over how the world looks. They may also learn approximate regularities of motion, depth, occlusion, and object interaction. But learned visual priors do not guarantee adherence to physical laws, especially under rare conditions, long horizons, precise control, or counterfactual interventions. Empirical studies from a physical-law perspective suggest that scaling alone does not reliably solve physical consistency [@bai_howfar_worldmodel_2024]. The distinction between "looks like the world" and "evolves like the world" is therefore central.

### 2.3 Interactive generative environments

Another shift comes from interactive world models. Genie learns generative interactive environments from unlabeled videos by discovering latent actions [@bruce_genie_2024]. Later systems extend the idea toward game-like or open-world interaction, including Yume, Hunyuan-GameCraft, Matrix-Game, WorldCam, StableWorld, and Infinite-World [@yume_2025; @hunyuan_gamecraft_2025; @matrix_game_2025; @worldcam_2026; @stableworld_2026; @infiniteworld_2026]. These systems move beyond passive video generation: the model must respond to user actions, maintain state, and avoid compounding drift.

Interactive generation makes physical consistency harder and more important. In passive generation, a short clip can be plausible even if its hidden state is inconsistent. In closed-loop interaction, errors accumulate. Objects that vanish, violate support, or ignore controls break not only realism but also usability. Thus, interactive world models provide a natural testbed for physical validity.

### 2.4 World foundation models for Physical AI

Platforms such as Cosmos explicitly position world foundation models as infrastructure for Physical AI [@agarwal_cosmos_2025]. The goal is not merely to generate videos but to provide controllable synthetic experience for agents. This requires grounding in geometry, dynamics, semantics, and action consequences. The move from media generation to physical intelligence therefore motivates a stronger standard: world models should support physically meaningful prediction, planning, and evaluation.

## 3. What Is Physical Consistency?

Physical consistency is often invoked but rarely defined. We propose the following working definition:

> A physically consistent world model is a predictive or generative model whose outputs preserve the physical regularities relevant to a scene, task, and interaction regime, including spatiotemporal coherence, geometry, dynamics, material behavior, causal action effects, and counterfactual validity.

This definition is intentionally task-relative. A model for cinematic generation may not need precise mass estimation, but it should avoid obvious gravity or collision violations. A manipulation world model must reason about contact and friction. A driving world model must preserve traffic interactions and ego-action consequences. A scientific simulator may require quantitative conservation laws.

More formally, consider a world model \(M\) that predicts or generates a future observation sequence \(\hat{o}_{t:t+H}\) from context \(c_t\), which may include observations, text, camera controls, actions, or latent state. Let \(\mathcal{P}=\{p_1,\ldots,p_K\}\) denote a set of physical properties relevant to the task, such as object permanence, support, collision response, or acceleration under gravity. A model is physically consistent with respect to \(\mathcal{P}\) and horizon \(H\) if its generated futures preserve each property within a task-dependent tolerance:

\[
\mathcal{C}(M; \mathcal{P}, H) = \{ s_k(\hat{o}_{t:t+H}, c_t) \geq \tau_k \}_{k=1}^{K},
\]

where \(s_k\) is a property-specific evaluator and \(\tau_k\) is a validity threshold. This notation is deliberately abstract: \(s_k\) may be a simulator check, a geometric measurement, a learned classifier, a VLM judge, a human annotation, a task success metric, or a formal verification procedure. The key point is that "physical consistency" should be stated relative to explicit properties and evaluators, rather than treated as a generic perceptual impression.

### 3.1 A layered view

Table 2 summarizes a layered view of physical consistency.

**Table 2. Layers of physical consistency in visual world models.**

| Layer | Question | Typical failure |
|---|---|---|
| Appearance continuity | Do objects maintain identity and texture? | Flicker, identity drift, inconsistent shape. |
| Temporal coherence | Does the scene evolve smoothly over time? | Jitter, discontinuous motion, looping artifacts. |
| Geometric consistency | Are 3D structure, scale, occlusion, and camera motion coherent? | View inconsistency, impossible occlusion, scale drift. |
| Kinematic consistency | Are velocity and acceleration plausible? | Sudden jumps, non-smooth trajectories. |
| Dynamic consistency | Are forces, gravity, contact, collision, and friction plausible? | Floating objects, no reaction to impact, wrong bounce. |
| Material consistency | Do rigid, elastic, plastic, granular, and fluid materials behave appropriately? | Liquids act like solids; cloth behaves rigidly. |
| Conservation constraints | Are mass, volume, momentum, or energy preserved when required? | Objects disappear, merge, or gain momentum without cause. |
| Action causality | Do actions produce plausible consequences? | Pushes do nothing; impossible manipulation succeeds. |
| Counterfactual validity | Do changed conditions lead to physically plausible alternative futures? | Same outcome despite changed force or obstacle. |
| Closed-loop stability | Does the model remain consistent under repeated interaction? | Drift, compounding artifacts, state collapse. |

This hierarchy reveals why common video metrics are insufficient. A video can score highly on frame quality and temporal smoothness while failing dynamic or causal consistency. Conversely, a low-fidelity simulator may be physically valid for control even if it lacks photorealism. The central challenge is to build models that preserve both perceptual richness and physical structure.

### 3.2 Physical realism, plausibility, and validity

We distinguish three notions.

**Physical realism** refers to whether a generated scene resembles real-world observations. It is often assessed by human preference or perceptual metrics.

**Physical plausibility** refers to whether a generated event seems physically reasonable to a human or a learned judge. This is weaker than quantitative correctness.

**Physical validity** refers to whether the generated or predicted evolution satisfies specified physical constraints or task-relevant invariants. Validity can be qualitative, as in object permanence, or quantitative, as in acceleration under gravity.

The distinction matters because modern VLMs can produce plausible verbal explanations without accurate quantitative physical reasoning. Benchmarks such as QuantiPhy show that even strong vision-language models struggle to infer size, velocity, and acceleration from video with numerical accuracy [@quantiphy_2025]. Thus, physical evaluation should not rely solely on natural-language plausibility.

### 3.3 Failure modes

Physical inconsistency appears in recurring failure modes. We group them into eight categories:

1. **Identity failure:** an object changes identity, shape, texture, or count without physical cause.
2. **Geometry failure:** scale, depth, occlusion, viewpoint, or support relations become impossible.
3. **Kinematic failure:** trajectories include teleportation, discontinuous velocity, or implausible acceleration.
4. **Dynamic failure:** gravity, contact, collision, reaction forces, friction, or momentum are violated.
5. **Material failure:** rigid, elastic, plastic, granular, fluid, or cloth-like behaviors are confused.
6. **Causal failure:** an action does not produce the expected consequence, or an effect appears without a cause.
7. **Counterfactual failure:** changing force, mass, obstacle, surface, or initial condition does not change the outcome appropriately.
8. **Closed-loop failure:** small errors accumulate under repeated interaction, producing state drift or collapse.

These categories are useful because they map naturally to both method design and benchmark construction. A representation-level method may target identity and geometry failures, while a simulator-in-the-loop method may target dynamics and material failures. A closed-loop benchmark may reveal failures that remain invisible in short passive videos.

## 4. Where Does Physics Enter a World Model?

We organize methods by the point at which physical grounding enters the pipeline.

**Table 3. Where physics enters a world-model pipeline.**

| Entry point | Typical mechanism | Strength | Limitation | Representative examples |
|---|---|---|---|---|
| Data | Synthetic trajectories, simulator rollouts, physical event videos, robot interaction, driving logs, tactile/audio streams, physics-grounded 3D assets | Scales with foundation-model training and can cover many visual appearances | Real videos lack hidden physical state; synthetic data can have domain gaps | Kubric [@kubric_2022], Physion [@bear_physion_2021], Cosmos [@agarwal_cosmos_2025], PhysInOne [@zhou_physinone_2026], visuo-tactile world models [@visuotactile_wm_2026] |
| Representation | Objects, slots, particles, point clouds, occupancy, 3D Gaussians, geometric hierarchies, simulator states | Makes physical variables more accessible and controllable | Requires reliable perception and state estimation | Interaction Networks [@battaglia_interaction_networks_2016], SlotFormer [@slotformer_2022], PhysGaussian [@xie_physgaussian_2023], GeoWorld [@zhang_geoworld_2026], PhysAlign [@xiong_physalign_2026], ContactGaussian-WM [@wang_contactgaussian_2026] |
| Dynamics | Learned simulators, graph networks, Hamiltonian/Lagrangian structure, differentiable physics | Directly models evolution and constraints | Often limited to specific physical regimes or lower visual complexity | GNS [@sanchez_gonzalez_gns_2020], HNN [@greydanus_hnn_2019], LNN [@cranmer_lnn_2020], LaWM [@xiao_lawm_2026], DiffTaichi [@diff_taichi_2019] |
| Objective | Physics losses, verifiable rewards, DPO, RL, preference optimization | Can improve existing generative models without full redesign | Reward coverage and judge reliability are bottlenecks | Gravity post-training [@gravity_video_2025], ProPhy [@wang_prophy_2025], PhysCorr [@wang_physcorr_2025], PhysMaster [@ji_physmaster_2025], PhysRVG [@zhang_physrvg_2026], PhyWorld [@phyworld_2026] |
| Inference | Simulator-in-the-loop generation, test-time optimization, neuro-symbolic correction, prompt/event-chain refinement, constrained sampling | Modular and can enforce task-specific constraints | Can be slow and depends on accurate reconstruction or symbolic extraction | PISVG [@foo_pisvg_2026], RealWonder [@liu_realwonder_2026], PhyPrompt [@wu_phyprompt_2026], event-centric causal thought [@wang_event_causal_thought_2026], NeuS-V [@neusv_2024] |
| Evaluation | Law-specific benchmarks, quantitative probes, formal checks, closed-loop rollouts, human evaluation | Defines measurable progress and failure modes | Benchmarks may be narrow, judge-dependent, or easy to overfit | Physics-IQ [@physics_iq_2025], T2VPhysBench [@t2vphysbench_2025], PhyGround [@phyground_2026], WorldArena [@worldarena2_2026] |

### 4.1 Data-level grounding

The simplest route is to expose models to physically informative data. This includes simulator-generated trajectories, curated physical event videos, synthetic data with ground-truth states, robot interaction data, driving logs, physics-grounded assets, and multimodal tactile or audio signals. Datasets such as IntPhys, CLEVRER, PHYRE, Physion, Physion++, Kubric, and PACS provide controlled physical scenarios for learning and evaluation [@riochet_intphys_2018; @yi_clevrer_2019; @bakhtin_phyre_2019; @bear_physion_2021; @kubric_2022; @pacs_2022]. More recent data-centric efforts scale this idea toward foundation-model training: PhysInOne provides a broad visual physics suite with millions of simulator-generated videos and physical annotations [@zhou_physinone_2026], DynamicVerse builds a physically aware multimodal framework for 4D world modeling [@wen_dynamicverse_2025], and PhysForge and PhysX-Anything target the generation of physics-grounded or simulation-ready 3D assets for interactive virtual worlds [@physforge_2026; @cao_physx_anything_2025]. Recent video-generation benchmarks and physical world-model datasets extend this idea to generative evaluation.

Data alone, however, does not guarantee physical validity. Internet videos are biased toward visible outcomes, often lack physical state labels, and rarely include systematic counterfactuals. Synthetic simulators provide control but may have domain gaps. Asset-level physical grounding does not automatically imply rollout-level consistency. A promising direction is hybrid data: real videos for visual diversity, simulators for physical labels, asset generators for controllable scene construction, and interactive data for causal grounding.

### 4.2 Representation-level grounding

Physics depends on state. Pixel-space models may learn motion patterns but lack explicit variables for mass, contact, geometry, or material properties. Representation-level grounding introduces structures that better support physical reasoning: objects, slots, particles, point clouds, occupancy grids, 3D Gaussians, mesh-like states, and simulator states.

Object-centric models learn decomposed representations of entities and relations, enabling more systematic dynamics [@battaglia_interaction_networks_2016; @chang_neural_physics_engine_2016; @kipf_structured_worldmodels_2019; @slotformer_2022]. Graph-network simulators model particles and interactions, supporting fluids, granular materials, and deformables [@sanchez_gonzalez_gns_2020]. Dynamic NeRF and 4D Gaussian methods provide rich dynamic scene representations, but are not necessarily physically grounded [@nsff_2020; @dnerf_2020; @nerfies_2020; @hypernerf_2021; @4dgs_2023; @dynamic3dgaussians_2023].

Recent Gaussian physical world models attempt to bridge rendering and simulation. PhysGaussian integrates 3D Gaussians with material point method simulation [@xie_physgaussian_2023]. Mirage2Matter and ContactGaussian-WM learn physically grounded Gaussian world models from video, using Gaussian representations for both appearance and collision geometry [@gao_mirage2matter_2026; @wang_contactgaussian_2026]. Neural Gaussian Force Fields further couple Gaussian perception with learned physical force fields for 4D dynamics [@li_ngff_2026]. These works embody a key idea: the representation should be both renderable and physically actionable.

Geometry-first world models add a complementary prior. GeoWorld frames world modeling around geometric structure and hierarchical latent spaces [@zhang_geoworld_2026]. This does not replace dynamics, but it matters because many physical failures begin as state-estimation failures: scale drift, impossible support, inconsistent depth, or unstable object identity. A physically valid model must know not only what forces act, but also what entities and geometric relations those forces act upon.

### 4.3 Dynamics-level grounding

Dynamics-level grounding introduces explicit or implicit physical transition models. Classical neural simulators use object-relation graphs, particles, or physical fields [@battaglia_interaction_networks_2016; @chang_neural_physics_engine_2016; @sanchez_gonzalez_gns_2020]. Physics-inspired neural networks impose Hamiltonian or Lagrangian structure, encouraging conservation properties [@greydanus_hnn_2019; @cranmer_lnn_2020; @symplectic_odenet_2019].

Recent work begins to import these principles into visual world models themselves. Physically Native World Models propose a Hamiltonian perspective in which visual observations are encoded into a latent phase space, evolved through Hamiltonian-inspired dynamics with control and dissipation, and decoded into future observations [@cui_physically_native_2026]. LaWM operationalizes the principle of least action in learned visual latent space: instead of using an unconstrained transition network, it learns a latent discrete Lagrangian and advances state through a variational integration condition [@xiao_lawm_2026]. DreamSAC similarly treats Hamiltonian structure and symmetry exploration as a way to learn invariant physical state from pixels [@tang_dreamsac_2026]. These methods are important because they move physical structure from external reward or post-hoc correction into the transition rule itself.

Differentiable simulation provides another route. DiffTaichi, Brax, PlasticineLab, and differentiable soft-body simulators make physical simulation compatible with gradient-based learning and control [@diff_taichi_2019; @brax_2021; @plasticinelab_2021; @diff_implicit_softbody_2021]. In world models, differentiable simulation can support parameter inference, test-time optimization, or simulator-in-the-loop generation. Yet differentiable simulators also face challenges: they may be expensive, unstable through long horizons, limited to specific physical regimes, or difficult to integrate with large generative models.

### 4.4 Objective-level grounding

Instead of changing representations or dynamics, one can train or align models with physical losses, rewards, or preferences. Recent video-generation methods use verifiable rewards, DPO, RL, or learned physical judges to improve physical plausibility. Examples include gravity-specific post-training with Newtonian rewards, progressive physical alignment, physics-aware RL, and physics-faithful preference optimization [@gravity_video_2025; @wang_prophy_2025; @zhang_physrvg_2026; @phyworld_2026].

Objective-level grounding is attractive because it can adapt existing video models without redesigning architectures. But it depends heavily on the quality of reward signals. If rewards are sparse, noisy, VLM-based, or limited to simple laws, alignment may overfit to benchmark patterns rather than improve general physical validity.

### 4.5 Inference-level grounding

Inference-time grounding corrects or guides generation without full retraining. This includes simulator-in-the-loop denoising, test-time optimization, neuro-symbolic feedback, and constraint-guided sampling. Physical Simulator In-the-Loop Video Generation reconstructs a 4D scene, simulates future trajectories, and uses them to guide video generation [@foo_pisvg_2026]. Neuro-symbolic methods translate prompts or generated videos into formal constraints and provide feedback for refinement [@neusv_2024; @neurosymbolic_feedback_2025].

Inference-time methods can be modular and interpretable, but they may be slow and depend on accurate reconstruction or symbolic extraction. They are especially useful when physical constraints are known at test time but expensive to encode during training.

### 4.6 Evaluation-level grounding

Finally, physical grounding can enter through evaluation. Benchmarks define what the community optimizes. If benchmarks reward only visual quality, models will improve visual quality. If benchmarks measure gravity, contact, causality, or long-horizon consistency, models will be pressured to preserve those properties.

Evaluation is therefore not merely a reporting tool. It shapes the field's definition of progress.

## 5. Representations for Physical World Models

### 5.1 Pixels and latent tokens

Video diffusion and transformer models often operate over pixels, compressed latent codes, or patch tokens. These representations are flexible and scalable, and have enabled high-fidelity generation. However, physical quantities are implicit. A latent token may encode appearance, depth, motion, material, and semantics entangled together. This makes it hard to enforce constraints such as mass conservation or contact response.

Latent representations are nevertheless useful when paired with learned dynamics or planning. PlaNet and Dreamer demonstrate that compact latent dynamics can support control even without photorealistic rendering [@hafner_planet_2018; @hafner_dreamer_2019]. The open problem is to combine the scalability of latent video models with physically meaningful state variables.

### 5.2 Objects, relations, and slots

Object-centric representations provide a natural interface to physical reasoning. Objects have identities, positions, velocities, relations, affordances, and physical properties. Interaction Networks and Neural Physics Engines model interactions between objects through learned relational dynamics [@battaglia_interaction_networks_2016; @chang_neural_physics_engine_2016]. CLEVRER and CoPhy further show the importance of objects for causal and counterfactual physical reasoning [@yi_clevrer_2019; @baradel_cophy_2019].

Slot-based video models such as SlotFormer learn object-like latent factors for video prediction [@slotformer_2022]. These methods are promising for physical consistency because object permanence, contact, and causal relations can be expressed over entities. However, object-centric learning remains challenging in real videos with occlusion, deformable objects, fluids, and clutter.

### 5.3 Particles and fields

Particle representations support simulation of fluids, granular materials, cloth, and deformable objects. Graph Network-based Simulators learn particle interactions from data and generalize across physical systems [@sanchez_gonzalez_gns_2020]. Recent work learns particle dynamics from real-world videos with differentiable rendering supervision [@particle_dynamics_video_2026]. Particle and field representations are physically expressive, but mapping images to particles and materials remains difficult.

The newest material-centric works make this difficulty explicit. MatPhys infers material-aware parameters for deformable-object simulation from videos, while DiffWind treats wind as an invisible physical field whose effects must be inferred through differentiable object dynamics and rendering [@yang_matphys_2026; @lei_diffwind_2026]. These papers are important for the survey because they move beyond the common rigid-body setting: physical consistency must eventually include material parameter identification, hidden force fields, non-rigid deformation, and partial observability, not only visible object trajectories.

### 5.4 3D/4D dynamic representations

Dynamic NeRFs and Gaussian splatting methods represent scenes as continuous radiance fields, deformable fields, or time-varying Gaussian primitives [@nsff_2020; @dnerf_2020; @nerfies_2020; @hypernerf_2021; @4dgs_2023; @dynamic3dgaussians_2023]. They can preserve geometry and support novel-view rendering, which is important for world models. But a dynamic rendering model can fit observed motion without understanding the forces that caused it.

This motivates a distinction:

> Dynamic 3D representation is not physical simulation.

Physically consistent 3D/4D world models must connect renderable state to physical state. PhysGaussian, ContactGaussian-WM, Mirage2Matter, and Neural Gaussian Force Fields are early examples of this direction [@xie_physgaussian_2023; @wang_contactgaussian_2026; @gao_mirage2matter_2026; @li_ngff_2026]. DynamicVerse broadens the data and modeling substrate for this line by emphasizing physically annotated multimodal 4D world modeling [@wen_dynamicverse_2025]. Phys4D pushes the connection in a video-diffusion setting by lifting generated dynamics into fine-grained 4D representations and correcting them with simulation-derived supervision and RL-style physical feedback [@lu_phys4d_2026]. A parallel geometry-consistency branch constrains the spatial state even when full force modeling is absent. PanoWorld, for example, treats panoramic video generation as geometry- and dynamics-consistent latent state modeling with depth and trajectory regularization [@jiang_panoworld_geometry_2026]. Geometry Forcing aligns video diffusion features with geometric foundation features, and GeoWorld and Neural Fields as World Models push an even more representation-centric view: preserving geometric hierarchy or spatial topology in the state itself can improve physical prediction and policy transfer compared with highly compressed latent spaces [@wu_geometry_forcing_2026; @zhang_geoworld_2026; @neural_fields_world_models_2026].

### 5.5 Simulator states and digital twins

In robotics and driving, world models may use explicit simulator states: object poses, meshes, rigid bodies, articulated joints, contact parameters, road topology, traffic agents, or material properties. Methods such as DexSim2Real^2 and Scan, Materialize, Simulate construct explicit digital twins for planning [@dexsim2real2_2024; @scan_materialize_simulate_2025]. PIN-WM learns physics-informed world models for non-prehensile manipulation with differentiable physics and Gaussian Splatting losses [@li_pinwm_2025]. OrbiSim makes this link explicit by framing world models as differentiable physics engines for embodied intelligence, where state transitions, visual observations, and policy optimization are connected in one differentiable loop [@li_orbisim_2026].

Explicit states improve interpretability and physical control, but require reconstruction, system identification, and domain transfer. The long-term challenge is to combine explicit physical state with the perceptual coverage of foundation models.

Deformable objects sharpen this challenge. Rigid-body state is already hard to infer from video; deformable state additionally requires material parameters, strain, topology, contact, and history-dependent behavior. DeformMaster targets this setting by building an interactive physics-neural world model for deformable objects from videos, combining material constitutive experts with neural residual dynamics [@li_deformmaster_2026]. This is a useful reminder that "physical world model" should not become shorthand for rigid objects alone.

### 5.6 Physics-native latent states

A newer direction asks whether the latent state of a world model can be made physically native rather than merely predictive. In this view, the model should not only encode features useful for reconstructing pixels; it should encode generalized coordinates, phase-space variables, symmetries, conserved quantities, or action functionals that structure the transition itself. Hamiltonian World Models frame this as latent phase-space evolution with control and dissipation [@cui_physically_native_2026]. LaWM frames it as latent variational integration under a learned Lagrangian action functional [@xiao_lawm_2026]. DreamSAC frames it as learning invariant physical state through symmetry-seeking exploration [@tang_dreamsac_2026].

The promise of physics-native latent states is long-horizon stability and interpretability: if the transition respects a structural physical principle, errors may drift more slowly than in unconstrained latent prediction. The difficulty is that real visual scenes are partially observed, dissipative, contact-rich, actuated, and often non-conservative. Thus, physics-native latent dynamics should be treated as a structural bias rather than a literal assumption that the world is a clean Hamiltonian or Lagrangian system.

### 5.7 Representation takeaway

Representation choice determines what kind of physical claim a world model can make. Pixel and latent-token models scale well but make physical variables hard to inspect. Object and slot models expose identity and relations but struggle with deformation and clutter. Particle, field, and Gaussian representations improve physical expressivity but require reliable inverse perception. Simulator states offer the clearest physical semantics but can be brittle under real-world reconstruction and parameter uncertainty. The most promising direction is therefore not a single representation, but a **hybrid state** that is renderable for visual learning, structured enough for physical constraints, and explicit enough for intervention and evaluation.

## 6. Physics-Grounded Video and World Generation

Table 4 compares representative methods by the form of physical signal they use. The purpose is not to rank methods, but to expose a structural design space: some methods align an existing generator through rewards, some expose physical controls, and others explicitly simulate future state.

**Table 4. Representative physics-grounded video/world-generation methods.**

| Method | Domain | Physical signal | Where physics enters | Output / use | Main limitation |
|---|---|---|---|---|---|
| PhysCtrl [@wang_physctrl_2025] | Controllable video generation | Simulator-generated 3D point trajectories, force/material conditions | Representation + control | Physics-guided video generation | Requires mapping prompts to physical controls. |
| NewtonGen [@yuan_newtongen_2025] | Text-to-video generation | Neural Newtonian dynamics | Dynamics module | Controllable physics-consistent motion | Focused on Newtonian abstractions; broader materials remain hard. |
| Gravity post-training [@gravity_video_2025] | Video generation alignment | Verifiable Newtonian rewards | Objective | Improved gravity consistency | Law-specific; may not generalize to all physics. |
| ProPhy [@wang_prophy_2025] | Dynamic world simulation | Mixture of physical experts and VLM-transferred feedback | Objective + evaluation | Progressive physical alignment | Depends on judge reliability and expert coverage. |
| PhysCorr [@wang_physcorr_2025] | Text-to-video alignment | Dual physical/perceptual rewards and automated preference selection | Objective | Physics-constrained DPO | Preference construction and reward coverage remain limiting. |
| PhysMaster [@ji_physmaster_2025] | Video generation alignment | RL over physical representation quality | Objective + representation | More physically plausible generation | Requires reliable physical reward signals. |
| VLIPP [@zhu_vlipp_2025] | Video generation | Vision-language physical planning | Inference | Physically plausible prompt/plan refinement | Planner correctness and generator adherence remain bottlenecks. |
| PhysVideoGenerator [@physvideogenerator_2026] | Video generation | Latent physics guidance | Representation + inference | Physically aware generation | Latent physical factors are difficult to verify quantitatively. |
| PhysVid [@physvid_2026] | Video generation | Local physics-aware conditioning | Representation + control | Region-specific physical conditioning | Requires reliable physical localization and condition extraction. |
| Phantom [@shen_phantom_2026] | Video generation | Joint visual and latent physical dynamics | Representation + dynamics | Physics-infused video generation | Latent physical variables may remain hard to interpret or audit. |
| PhyCo [@narayanan_phyco_2026] | Video generation | Controllable friction, restitution, deformation, and force priors | Data + representation + objective | Physically controllable motion generation | Synthetic priors and reward transfer need validation. |
| PhyMotion [@huang_phymotion_2026] | Human video generation | Structured 3D motion and simulation reward | Objective + evaluation | Physics-grounded human motion generation | Depends on body recovery and human-specific assumptions. |
| PhysRVG [@zhang_physrvg_2026] | Video generative models | RL rewards for physical constraints | Objective | Physics-aware generation | RL reward design and stability remain difficult. |
| PhyWorld [@phyworld_2026] | Video world model | Continuation training + physics preference DPO | Objective | Physics-faithful video generation | Per-law scoring may still miss unseen physical regimes. |
| PhyPrompt [@wu_phyprompt_2026] | Text-to-video generation | RL-refined physics-aware prompts | Inference + objective | Physically richer prompt specification | Limited by prompt expressivity and base-generator compliance. |
| Event-centric causal thought [@wang_event_causal_thought_2026] | Video generation | Causal event-chain decomposition | Inference | Causally structured generation | Depends on reasoning-chain quality and generator adherence. |
| NEWTON [@feng_newton_2026] | Video generation | Planner-generated physical conditioning + verifier | Inference + objective | Physically grounded generation without modifying the base generator | Depends on tool coverage, verifier reliability, and planner credit assignment. |
| World-R1 [@wang_worldr1_2026] | Text-to-video generation | 3D-aware RL reward from reconstruction and VLM feedback | Objective | Better geometric consistency with unchanged architecture | Geometric rewards do not guarantee contact, material, or force validity. |
| PhysAlign [@xiong_physalign_2026] | Image-to-video generation | Feature and 3D representation alignment | Representation + objective | Physics-coherent image-conditioned generation | Depends on reliable 3D representation extraction. |
| PhysVideo-XView [@wang_orthophys_2026] | Video generation | Cross-view geometry guidance | Representation + objective | Better 3D spatial-temporal plausibility | Geometry guidance does not guarantee material dynamics. |
| Geometry Forcing [@wu_geometry_forcing_2026] | Video world modeling | Geometric feature alignment | Representation + objective | 3D-consistent camera/action-conditioned videos | Geometry alignment remains weaker than physical dynamics. |
| Phys4D [@lu_phys4d_2026] | 4D world modeling | Simulation-supervised 4D representation and RL correction | Data + representation + objective | Physics-consistent 4D modeling from video diffusion | Depends on simulated supervision and proxy physical metrics. |
| LaWM [@xiao_lawm_2026] | Visual world prediction | Learned Lagrangian action functional | Dynamics | Long-horizon physically structured latent rollouts | Current scope depends on learned latent coordinates and benchmarked physical regimes. |
| Hamiltonian World Models [@cui_physically_native_2026] | Generative world modeling | Latent phase-space Hamiltonian dynamics | Representation + dynamics | Physically meaningful rollouts for planning | Conceptual framework; practical contact-rich visual systems remain challenging. |
| DreamSAC [@tang_dreamsac_2026] | Control/world modeling | Hamiltonian invariance and symmetry exploration | Data + dynamics | Extrapolative physical generalization | Focused on physics simulation tasks; integration with large video generators remains open. |
| PISVG [@foo_pisvg_2026] | Simulator-guided video generation | 4D reconstruction + physical simulator | Inference + dynamics | Simulator-in-the-loop generation | Sensitive to reconstruction and simulation errors. |
| RealWonder [@liu_realwonder_2026] | Action-conditioned video | Real-time physical action simulation | Dynamics + inference | Interactive physical video generation | Real-time constraints may limit simulation complexity. |
| Mirage2Matter [@gao_mirage2matter_2026] | Gaussian world model | 3DGS + physical grounding | Representation + dynamics | Embodied data generation and simulation | Requires reliable 3D reconstruction and physical parameter inference. |
| ContactGaussian-WM [@wang_contactgaussian_2026] | Contact-rich physical scenes | Gaussian appearance/collision representation + differentiable rigid-body physics | Representation + dynamics | MPC, synthesis, real-time physical rollout | Rigid-body assumption limits deformable/fluid worlds. |
| Neural Gaussian Force Fields [@li_ngff_2026] | 4D dynamic prediction | 3D Gaussian perception + learned physical force field | Representation + dynamics | Fast physically grounded interactive 4D prediction | Requires multi-view inputs and strong dynamic supervision. |
| DeformMaster [@li_deformmaster_2026] | Deformable object modeling | Physics-neural deformation dynamics | Representation + dynamics | Interactive deformable-object world model from video | Requires material inference and object-specific reconstruction. |
| MatPhys [@yang_matphys_2026] | Deformable simulation | Material-aware physical parameters | Representation + dynamics | Simulation-ready deformable objects from video | Simplified parameterization and monocular ambiguity remain limiting. |
| DiffWind [@lei_diffwind_2026] | Wind-object dynamics | Hidden wind field and particle/object state | Dynamics + representation | Differentiable wind-driven object simulation | Narrow physical regime and optimization cost. |
| OrbiSim [@li_orbisim_2026] | Embodied simulation | Differentiable physics-engine world model | Dynamics + control | End-to-end differentiable physical rollout for policy learning | Differentiable contact and scene complexity remain difficult. |
| PhysGen-Robot [@song_physgen_robot_2026] | Robotic manipulation | Video-action physical interaction tokens | Representation + control | Robot manipulation through pretrained video-model physics | Implicit physics may not extrapolate beyond video priors. |
| Explicit world model manipulation [@li_explicit_world_model_2026] | Open-world manipulation | Digital-twin simulator state | Representation + inference | Zero-shot manipulation through physical scene simulation | Reconstruction and simulator fidelity are bottlenecks. |
| DynamicVerse [@wen_dynamicverse_2025] | 4D world modeling | Multimodal physical annotations and generative baselines | Data + representation | Physically aware 4D modeling substrate | Dataset assumptions and transfer to uncontrolled real videos remain open. |
| PanoWorld [@jiang_panoworld_geometry_2026] | Panoramic video world model | Depth and 3D trajectory consistency | Representation + objective | Geometry-consistent 360-degree video world modeling | Focuses more on geometric coherence than general dynamics. |
| GeoWorld [@zhang_geoworld_2026] | Geometric world model | Hierarchical geometric latent structure | Representation + dynamics | Geometry-aware world representation learning | Does not by itself solve force, contact, or material dynamics. |
| GVP-WM [@ziakas_gvpwm_2026] | Video-to-action planning | Action-conditioned world-model dynamics | Inference + control | Projects generated video plans into feasible action trajectories | Requires a learned dynamics model reliable enough for trajectory optimization. |
| PhysInOne [@zhou_physinone_2026] | Visual physics suite | Multi-phenomenon simulated videos and physical annotations | Data + evaluation | Broad physical supervision and benchmark coverage | Synthetic-to-real transfer and benchmark overfitting remain concerns. |
| PhysForge [@physforge_2026] | Interactive asset generation | Physics-grounded 3D assets and parameters | Data + representation | Controllable physical asset generation for virtual worlds | Asset-level grounding must still be validated in rollouts. |
| PhysX-Anything [@cao_physx_anything_2025] | Simulation-ready assets | Geometry, articulation, and physical attributes from a single image | Data + representation | Sim-ready assets for embodied simulation | Asset validity does not ensure transition or closed-loop validity. |

Table 4 should be read along three axes. The first axis is **where physical state is represented**: in language and prompts, in latent video tokens, in explicit particles or Gaussians, or in simulator state. The second axis is **when physics is enforced**: before generation through planning or conditioning, during generation through latent dynamics or simulator guidance, after generation through rewards and preference optimization, or only at evaluation time. The third axis is **how falsifiable the physical claim is**: a prompt refinement method may improve plausibility but is hard to verify unless the inferred physical variables are audited; a simulator-in-the-loop method is more inspectable but inherits reconstruction and parameter errors; a reward-aligned model is convenient but only as broad as its reward coverage.

Across these methods, six implementation patterns recur. The first pattern is **post-hoc physical alignment**, where a pretrained generator is improved by rewards, preference learning, DPO, or VLM-transferred judgments. The second is **physical conditioning**, where prompts are augmented with forces, material properties, trajectories, or goals. The third is **prompt and causal specification**, where language-side reasoning produces more physically complete prompts or event chains before generation. The fourth is **hybrid reconstruction-simulation-generation**, where a scene is reconstructed into a physical state, rolled forward by a simulator, and rendered or refined by a generator. The fifth is **renderable physical state learning**, where the representation itself is designed to be both visually renderable and physically simulatable. The sixth is **agentic specification and verification**, where a planner constructs richer physical conditioning, invokes tools, and iteratively verifies the generated result. These patterns should not be treated as mutually exclusive. A mature world model will likely combine all six: physical datasets for coverage, structured state for controllability, learned priors for realism, prompt-side completion for under-specified scenarios, simulators or verifiable rewards for law-aware correction, and planning-time verification.

This synthesis also reveals a recurring tradeoff. Methods closest to large video generators inherit strong visual priors and scale, but physical variables are often implicit and difficult to audit. Methods closest to physical simulators expose state and constraints, but depend on reconstruction, parameter inference, and simulator coverage. The central design problem is therefore not "neural model versus simulator"; it is how to couple scalable visual priors with falsifiable physical state.

### 6.1 Implicit physical alignment

Many recent methods treat physics as an alignment problem. Given a pretrained video generator, one can add rewards, preferences, or losses that penalize physical violations. For example, gravity-focused post-training uses verifiable Newtonian rewards derived from optical flow and motion cues [@gravity_video_2025]. PhysRVG applies reinforcement learning to video generative models for physical constraints [@zhang_physrvg_2026]. ProPhy introduces progressive physical alignment using mixtures of physical experts and transferred VLM judgments [@wang_prophy_2025]. PhysCorr uses a dual-reward DPO formulation to balance physical constraints with perceptual quality [@wang_physcorr_2025], while PhysMaster pushes the alignment target inward by rewarding physical representation quality rather than only final video preference [@ji_physmaster_2025]. PhysVideoGenerator and Phantom push a related but more representation-oriented view: physics is not only a scalar reward but a latent guidance signal or joint latent dynamics to be modeled inside the generator [@physvideogenerator_2026; @shen_phantom_2026]. PhyMotion shows a domain-specific version of the same principle for human video: use recovered 3D body state and simulation to make the reward physically interpretable rather than only visually preferential [@huang_phymotion_2026]. PhyWorld post-trains a world model for physics-faithful video generation with law-specific scoring [@phyworld_2026]. World-R1 shows a geometry-specific variant of this idea, aligning text-to-video generation with 3D constraints through RL rewards from reconstruction and VLM feedback [@wang_worldr1_2026].

The strength of implicit alignment is practicality: it can improve existing generators. Its weakness is coverage. A reward for falling motion may not teach friction, elasticity, or fluid dynamics. A VLM judge may detect obvious violations but fail at quantitative reasoning. Therefore, physical alignment must be paired with diagnostic evaluation.

### 6.2 Explicit physical control

Other methods inject physical controls directly. PhysCtrl uses simulator-generated 3D point trajectories to guide physics-grounded video generation, exposing control over forces and material-like behavior [@wang_physctrl_2025]. NewtonGen introduces Neural Newtonian Dynamics as a latent dynamical component for controllable generation [@yuan_newtongen_2025]. Goal Force represents desired physical goals through force vectors and causal primitives [@gillman_goalforce_2026]. PhysChoreo uses part-aware semantic grounding to connect physical properties and controllable motion [@zhang_physchoreo_2025]. PhysVid represents a local-conditioning variant, where physical cues are injected at the relevant image/video regions rather than only at the global prompt level [@physvid_2026]. PhyCo makes the control variables more explicitly physical by learning controllable priors over friction, restitution, deformation, and force, using simulation-derived property maps and reward feedback to condition a generative motion model [@narayanan_phyco_2026]. PhyPrompt addresses a softer but important form of control: it uses RL to refine under-specified text prompts into physically richer instructions that better preserve user intent and physical commonsense [@wu_phyprompt_2026]. VLIPP and event-centric causal thought further decompose generation into planning or causal-event structure before pixels are produced [@zhu_vlipp_2025; @wang_event_causal_thought_2026]. NEWTON reframes the same issue as a broader specification bottleneck: text prompts omit many physical variables, so an agentic planner constructs richer conditioning with physics-aware tools and uses a verifier for iterative re-planning [@feng_newton_2026].

Explicit control improves interpretability and user steerability. However, it requires mapping between high-level prompts, physical parameters, and visual outcomes. This mapping is underdetermined: many physical configurations can produce similar videos, and many prompts omit necessary physical details.

Prompt-level and event-level methods are useful because they recognize that many physical failures begin before generation starts. A prompt such as "a ball hits a box" underspecifies mass, material, contact angle, friction, support, and expected post-impact motion. Prompt refinement can recover some missing variables through commonsense, while causal event chains can specify the temporal order of contacts and effects. These methods are therefore not substitutes for dynamics, but interfaces that make physical constraints more observable to a generator.

### 6.3 Simulator-in-the-loop generation

Simulator-in-the-loop methods combine learned visual generation with explicit physical rollout. PISVG reconstructs 4D scenes, simulates future motion, and uses physical trajectories as generation guidance [@foo_pisvg_2026]. RealWonder uses physical simulation as a bridge from actions to video generation in real time [@liu_realwonder_2026]. Such approaches embody a promising hybrid paradigm: use simulators for structure, use generative models for appearance.

The challenge is integration. Simulators require state, parameters, and contacts; generative models operate in latent visual spaces. Errors in reconstruction or parameter inference can propagate. Moreover, explicit simulators may cover only rigid bodies or simplified dynamics, while real videos include fluids, cloth, granular media, and complex human-object interactions.

### 6.4 Physics-native transition rules

A third route is neither post-hoc alignment nor external simulation, but **physics-native transition design**. Here, physical principles define how the latent state evolves. LaWM is representative: it learns a latent Lagrangian and uses a variational integrator as the transition mechanism, so the generated future is not simply corrected after the fact but produced by a structure-preserving rule [@xiao_lawm_2026]. Hamiltonian World Models propose a related phase-space perspective for generative world modeling, with control and dissipation terms acknowledging that real embodied scenes are not closed conservative systems [@cui_physically_native_2026]. DreamSAC adds an exploration angle, using Hamiltonian-based curiosity to collect data that exposes physical invariances [@tang_dreamsac_2026].

This route is attractive for TPAMI because it suggests a principled alternative to scaling-only narratives. If large video models learn strong visual priors, physics-native latent dynamics may provide the missing structure for long-horizon stability and intervention. But the approach must still solve perception-to-state inference, contact discontinuities, partial observability, and complex material dynamics.

### 6.5 Geometry-guided physical plausibility

Not all physical improvements require a full simulator. Several recent methods exploit the fact that many apparent dynamic failures are preceded by geometric state failures. PhysAlign aligns feature-level and 3D representations for image-to-video generation, targeting physics-coherent motion under image conditioning [@xiong_physalign_2026]. PhysVideo-XView uses synchronized cross-view foreground dynamics and geometry attention to make object motion less dependent on a single projected view [@wang_orthophys_2026]. Geometry Forcing similarly marries video diffusion and 3D representation by aligning latent video features with geometric foundation features [@wu_geometry_forcing_2026]. Phys4D goes one step further by using video diffusion as a source for 4D modeling and adding simulation-supervised correction for physical consistency [@lu_phys4d_2026]. These methods do not guarantee conservation laws, friction, or contact response. Their contribution is more specific: they reduce the ambiguity of 2D observations by making the hidden 3D or 4D state more constrained.

This geometry-guided branch is important for the survey because it sits between pure visual alignment and explicit physical simulation. It suggests a staged path toward physical world models: first stabilize identity, depth, scale, and 3D trajectory; then add force, material, contact, and closed-loop action constraints. Without the first stage, even a good dynamics prior may act on the wrong state.

### 6.6 Method takeaway

The current method landscape can be summarized by four tensions. First, **scale versus auditability**: video foundation models provide broad visual priors, while explicit physical models expose variables that can be checked. Second, **soft plausibility versus hard validity**: preference and VLM-based alignment improve visible behavior but rarely guarantee quantitative laws. Third, **conditioning versus compliance**: a model may receive physical prompts, forces, event chains, or trajectories but still fail to follow them. Fourth, **single-law progress versus broad physical coverage**: many methods improve gravity, collision, or geometry, while materials, fluids, wind, deformation, and long-horizon closed-loop stability remain underdeveloped. A strong future system should make its physical state inspectable, its intervention behavior testable, and its evaluation property-specific.

## 7. Interactive, Embodied, and Driving World Models

### 7.1 Embodied and robotic world models

Robotics exposes the limits of purely visual world models. A robot must know not only what will look plausible, but what will happen if it pushes, grasps, rotates, pours, or collides. Early work on learning universal policies via text-guided video generation framed policy learning through generated futures [@du_text_guided_video_policy_2023]. UniSim learned interactive real-world simulators from heterogeneous data [@yang_unisim_2023]. Structured World Models from Human Videos learned affordance-space world models that can adapt to robot interaction [@mendonca_structured_worldmodels_2023]. RoboDreamer, RoboScape, Ctrl-World, MIND-V, ABot-PhysWorld, and related methods extend video/world modeling into robot imagination and manipulation [@robodreamer_2024; @roboscape_2025; @ctrlworld_2025; @mindv_2025; @abot_physworld_2026].

Video imagination is not automatically executable. GVP-WM makes this gap explicit: a generated video plan may be semantically plausible while violating dynamics, so the plan must be projected onto a feasible latent trajectory under an action-conditioned world model [@ziakas_gvpwm_2026]. PhysGen-Robot explores the complementary hypothesis that pretrained autoregressive video models already contain useful physical interaction priors, which can be adapted into continuous and sequential robot manipulation models [@song_physgen_robot_2026]. This provides a useful test for physical consistency in embodied settings: a world model should not only generate the appearance of a successful plan, but also admit actions that can realize it.

Robotic world models also expose a representation choice. Some methods use video as the predictive medium; others build explicit digital twins or dense 3D states. DexSim2Real^2 builds an explicit world model for articulated object dexterous manipulation through active interaction [@dexsim2real2_2024]. Recent zero-shot open-world manipulation work makes this digital-twin strategy more explicit: reconstruct the scene, attach physical state, and evaluate candidate interaction strategies in simulation before execution [@li_explicit_world_model_2026]. DexWM uses human manipulation videos as a prior for dexterous hand-object dynamics [@dexwm_2025]. GaussianDream predicts future 3D Gaussians as dense supervision for manipulation policies, connecting Gaussian world modeling to robot action learning [@gaussiandream_2026]. OrbiSim and DeformMaster point to a complementary direction: world models as differentiable physical engines that support action optimization and deformable-object interaction rather than only video prediction [@li_orbisim_2026; @li_deformmaster_2026]. These methods show that physical consistency for robots is not only about looking plausible; it is about preserving action-conditioned geometry, contact, material state, and affordances in a form that policies can exploit.

Contact-rich manipulation also motivates multimodal grounding. Visuo-Tactile World Models, OmniVTA, and VTAM incorporate tactile observations and actions, improving contact reasoning and object permanence [@visuotactile_wm_2026; @omnivta_2026; @vtam_2026]. Tactile signals are especially important because vision alone often cannot infer contact force, friction, compliance, or incipient slip.

### 7.2 Autonomous driving world models

Driving world models require geometry, multi-agent dynamics, traffic rules, ego-action conditioning, and closed-loop safety. DriveDreamer, Drive-WM, Vista, DriveDreamer4D, GAIA-2, GenieDrive, and PhyGenesis represent a growing family of driving world models [@wang_drivedreamer_2023; @wang_drivewm_2023; @gao_vista_2024; @drivedreamer4d_2024; @hu_gaia2_2025; @geniedrive_2025; @phygenesis_2026]. Physical consistency here includes lane geometry, vehicle kinematics, collision avoidance, agent interaction, and response to ego trajectories.

Driving also highlights evaluation difficulty. Open-loop prediction metrics may not correlate with closed-loop performance. Simulators and benchmarks such as CARLA, MetaDrive, nuPlan, ScenarioNet, Bench2Drive, NAVSIM, and WorldLens provide different evaluation regimes [@carla_2017; @metadrive_2021; @nuplan_2021; @scenarionet_2023; @bench2drive_2024; @navsim_2024; @worldlens_2025]. For physically consistent world models, closed-loop evaluation is essential because small physical errors can compound into unsafe states.

### 7.3 Interactive game-like worlds

Interactive game world models push on long-horizon stability and action causality. Systems such as Genie, Yume, Hunyuan-GameCraft, Matrix-Game, WorldCam, and StableWorld synthesize controllable environments [@bruce_genie_2024; @yume_2025; @hunyuan_gamecraft_2025; @matrix_game_2025; @worldcam_2026; @stableworld_2026]. In games, some physics may be stylized rather than real. Nevertheless, consistency is still required: controls should have predictable effects, objects should persist, collisions should behave according to the environment's rules, and state should not collapse under repeated interaction.

This suggests a broader notion of physical consistency: not necessarily adherence to real-world physics, but adherence to the rules of the modeled world.

Across robotics, driving, and interactive worlds, the standard for physical consistency becomes stricter than in passive video generation. The question is no longer only whether a clip appears plausible, but whether the model supports **intervention**. If the action changes, the future should change in a physically meaningful way. If the scene is revisited, state should persist. If a policy optimizes inside the model, the learned behavior should transfer rather than exploit model errors. This is why embodied and driving benchmarks are not merely application sections of the survey; they define a harder evaluation regime for all visual world models.

**Table 5. Domain-specific physical consistency requirements.**

| Domain | Required physical properties | Typical observables | Failure mode if ignored |
|---|---|---|---|
| Robotic manipulation | Contact, friction, mass, compliance, object affordances, action feasibility | Robot actions, object pose, depth, tactile signals, success/failure | Generated plans look successful but cannot be executed. |
| Dexterous hand-object interaction | Finger-object contact, articulation, grasp stability, slip, deformation | Hand pose, object pose, tactile/contact state, demonstrations | Hand passes through objects or grasps are visually plausible but unstable. |
| Autonomous driving | Road geometry, ego motion, multi-agent dynamics, collision avoidance, traffic rules | Multi-view video, occupancy, trajectories, maps, closed-loop driving score | Open-loop realism hides unsafe closed-loop behavior. |
| Interactive game worlds | State persistence, action causality, collision, rule consistency, long-horizon memory | User actions, revisitation tests, object state, interaction traces | Objects disappear, controls drift, or world rules change over time. |
| Physical video generation | Gravity, support, collision, material behavior, geometry, temporal consistency | Generated frames, depth, tracks, optical flow, VLM/human/quantitative judges | Videos look good but violate basic physical laws. |

## 8. Benchmarks and Metrics

### 8.1 From visual quality to physical law evaluation

General video-generation benchmarks such as FETV, EvalCrafter, VBench, VBench++, VBench-2.0, T2VScore, DEVIL, and ChronoMagic-Bench evaluate visual quality, text alignment, temporal coherence, intrinsic faithfulness, dynamic range, or metamorphic change [@fetv_2023; @evalcrafter_2023; @vbench_2023; @t2vscore_2024; @devil_2024; @chronomagic_2024; @vbenchpp_2024; @zheng_vbench2_2025]. World-generation benchmarks such as WorldScore broaden the target to controllability, quality, and dynamics across 3D/4D scene generation and video models [@worldscore_2025]. These are important but insufficient for physical validity unless their dynamics categories are decomposed into explicit physical properties.

Physical benchmarks such as VideoPhy, PhyGenBench, Physics-IQ, PhyCoBench, IPV-Bench, WorldModelBench, VideoPhy-2, T2VPhysBench, PhyWorldBench, WorldBench, WorldMark, iWorld-Bench, PhyGround, Physion-Eval, PhysInOne, WorldArena, WorldLens, AV-Phys Bench, PDI-Bench, and MIND move toward physical and world-model evaluation [@videophy_2024; @meng_phygenbench_2024; @physics_iq_2025; @chen_phycobench_2025; @bai_impossible_videos_2025; @worldmodelbench_2025; @videophy2_2025; @t2vphysbench_2025; @gu_phyworldbench_2025; @worldbench_2026; @worldmark_2026; @iworldbench_2026; @phyground_2026; @zhang_physion_eval_2026; @zhou_physinone_2026; @worldarena2_2026; @worldlens_2025; @avphys_2026; @wu_pdi_bench_2026; @ye_mind_2026]. They differ in modality, task format, physical scope, judge type, and whether they evaluate passive video, impossible or counter-real videos, interactive rollout, embodied control, geometry, or driving.

**Table 6. Benchmark families for physical and world consistency.**

| Benchmark family | Examples | Primary target | Typical judge / metric | What it reveals |
|---|---|---|---|---|
| General video quality | FETV, EvalCrafter, VBench, VBench++, VBench-2.0 [@fetv_2023; @evalcrafter_2023; @vbench_2023; @vbenchpp_2024; @zheng_vbench2_2025] | Visual quality, motion smoothness, text-video alignment, intrinsic faithfulness | CLIP-like metrics, optical metrics, VLMs, humans | Whether videos look good and follow prompts, but not whether they obey physical laws. |
| Physical video generation | VideoPhy, PhyGenBench, VideoPhy-2, T2VPhysBench, PhyWorldBench, Physics-IQ [@videophy_2024; @meng_phygenbench_2024; @videophy2_2025; @t2vphysbench_2025; @gu_phyworldbench_2025; @physics_iq_2025] | Physical commonsense and law-specific generation | VLM judges, human labels, per-law prompts | Which common physical principles are violated by generative models. |
| Impossible/counter-real video | IPV-Bench [@bai_impossible_videos_2025] | Videos that violate physical or world laws | Human/VLM classification and generation tasks | Whether a model can distinguish plausible physics from deliberately impossible events. |
| Physical coherence probes | PhyCoBench, Physion-Eval [@chen_phycobench_2025; @zhang_physion_eval_2026] | Frame-to-frame physical coherence and localized physical glitches | Optical-flow-guided prediction, expert human reasoning | Whether physical failures can be localized and explained beyond global preference. |
| Visual physics suites | PhysInOne [@zhou_physinone_2026] | Broad physical phenomena, physical labels, multi-modal supervision | Simulator/ground-truth labels, task metrics | Whether models learn from or reason over controlled physical events at scale. |
| World-model diagnosis | WorldModelBench, WorldBench, WorldMark, iWorld-Bench [@worldmodelbench_2025; @worldbench_2026; @worldmark_2026; @iworldbench_2026] | World simulation, instruction following, interaction, consistency | VLM judges, task protocols, diagnostic categories | Whether video generators behave like world models rather than static renderers. |
| World-generation evaluation | WorldScore [@worldscore_2025] | 3D/4D/video world generation | Camera-trajectory tasks, controllability, quality, dynamics metrics | Whether generated worlds follow specified layouts and dynamics, but not necessarily which physical laws are valid. |
| Quantitative geometry checks | PDI-Bench [@wu_pdi_bench_2026] | Scale-depth alignment, 3D motion consistency, structural rigidity | Object tracks, monocular reconstruction, projective-geometry residuals | Whether generated videos maintain measurable 3D geometry rather than only visual plausibility. |
| Embodied/robotic evaluation | WorldArena, PhysBench, QuantiPhy [@worldarena2_2026; @physbench_2025; @quantiphy_2025] | Physical reasoning for agents and VLMs | Task success, VQA, quantitative kinematics | Whether models can reason about action feasibility, physical state, and measurable motion. |
| Interactive memory/control | MIND [@ye_mind_2026] | Memory consistency and action control in open-domain world models | Closed-loop revisiting, action spaces, automatic/VLM checks | Whether a model preserves state across revisits and remains controllable under repeated interaction. |
| Driving evaluation | WorldLens, Bench2Drive, NAVSIM [@worldlens_2025; @bench2drive_2024; @navsim_2024] | Driving world models and closed-loop planning | Driving score, collision, progress, action following, human preference | Whether physical and behavioral prediction remains valid under ego actions and traffic interaction. |
| Formal or neuro-symbolic checks | NeuS-V, neuro-symbolic feedback [@neusv_2024; @neurosymbolic_feedback_2025] | Temporal logic and constraint satisfaction | Automata, symbolic constraints, iterative correction | Whether generated events satisfy explicit logical/temporal constraints. |

### 8.2 Benchmark-law matrix

We advocate a benchmark-law matrix. Rather than asking whether a benchmark measures "physics" in general, the matrix asks which physical properties are covered. The project artifacts maintain a full editable version of this matrix as `benchmark_law_matrix_v0.csv`, with a generated heatmap in `benchmark_law_heatmap_v0.svg` and a LaTeX table in `benchmark_law_matrix_latex_v0.tex`.

**Table 7. Sketch of a benchmark-law matrix.**

| Property | VideoPhy | T2VPhysBench | WorldBench | PhyGround | PhysInOne | PDI-Bench | WorldMark | MIND | WorldLens |
|---|---|---|---|---|---|---|---|---|---|
| Gravity | Yes | Strong | Yes | Strong | Strong | No | Limited | No | Driving-specific |
| Geometry/scale | Weak | Weak | Yes | Weak | Yes | Quantitative | Yes | Weak | Strong |
| Collision/contact | Yes | Yes | Yes | Strong | Strong | No | Interactive | No | Traffic/contact |
| Object permanence | Partial | Partial | Yes | Yes | Yes | Weak | Yes | Yes | Yes |
| Friction/material | Partial | Yes | Yes | Yes | Yes | No | Limited | No | Road/vehicle |
| Fluid/optics/thermo | Limited | Partial | Yes | Yes | Strong | No | No | No | No |
| Action causality | Limited | Partial | Partial | Partial | Limited | No | Yes | Strong | Yes |
| Counterfactual validity | Limited | Partial | Yes | Yes | Yes | No | Limited | Weak | Scenario-based |
| Long-horizon stability | No | No | Partial | No | Partial | Weak | Yes | Strong | Yes |
| Closed-loop evaluation | No | No | No | No | No | No | Yes | Yes | Yes |

This kind of table should become standard. A model that performs well on gravity prompts may fail on fluids; a benchmark that tests collision may ignore action causality; a VLM judge may detect obvious violations but fail quantitative kinematics. Explicit mapping prevents overclaiming.

### 8.3 The problem of VLM judges

Many recent benchmarks use VLMs as judges because human evaluation is expensive and physical annotation is difficult. This is practical but risky. PhysBench evaluates VLM physical-world understanding across object properties, relationships, scenes, and dynamics [@physbench_2025]. QuantiPhy shows that VLMs can struggle with quantitative physical reasoning over videos, such as estimating velocity and acceleration [@quantiphy_2025]. PDI-Bench shows a complementary path: use reconstruction, tracks, and projective-geometry residuals to expose geometric failures that learned judges and perceptual scores may miss [@wu_pdi_bench_2026]. DeepPhy and PhysUniBench further reveal gaps in agentic and scientific physical reasoning [@deepphy_2025; @physunibench_2025].

Therefore, VLM-as-judge evaluation should be treated as a noisy proxy. Stronger evaluation should combine automated measurements, simulator checks, formal constraints, human annotation, task success, and quantitative physical probes.

### 8.4 Reporting protocol for physical world-model evaluation

To make results comparable, we recommend that future papers report physical evaluation with a minimal protocol rather than a single aggregate score.

First, papers should state the **property set** being evaluated: gravity, geometry/scale, support, collision, friction, object permanence, material response, action causality, counterfactual validity, or closed-loop stability. Second, they should specify the **horizon** and interaction regime: one-step prediction, short passive video, long passive video, action-conditioned rollout, or closed-loop agent interaction. Third, they should disclose the **observable proxies** used to measure physics, such as optical flow, depth, 3D reconstruction, object tracks, simulator state, tactile readings, collision events, or human annotations. Fourth, they should calibrate the **judge type**, separating human preference, VLM judgment, learned classifiers, simulator checks, and formal constraints. Fifth, they should report **failure slices**, not only averages: rigid versus deformable objects, simple versus complex contact, in-distribution versus counterfactual prompts, and short versus long horizons. Finally, action-conditioned systems should include an intervention test in which the same initial scene is evaluated under different actions, forces, materials, or constraints.

This protocol is intentionally lightweight. Its purpose is not to impose one universal benchmark, but to prevent ambiguous claims such as "the model understands physics" when only temporal smoothness or prompt adherence has been measured.

### 8.5 What current benchmarks still miss

The expanded benchmark landscape makes progress visible, but it also exposes several gaps. First, many benchmarks evaluate passive generated videos, while fewer evaluate action-conditioned rollouts or closed-loop revisitation. Second, physical-law coverage is uneven: gravity, collision, and object permanence are common, while momentum, fluid dynamics, deformable materials, optics, and thermodynamics are much less common. Third, prompt-level and causal-specification methods are under-tested. A model may improve after prompt refinement or event-chain planning, yet current benchmarks often score only the final video rather than whether the intermediate physical specification was correct, necessary, or faithfully followed. Fourth, impossible-video benchmarks are useful because they test boundary awareness, but rejecting impossible events is not the same as simulating possible counterfactuals. A stronger benchmark should ask both: can the model identify an impossible event, and can it generate the physically correct alternative under a changed force, material, geometry, or action?

This suggests that future evaluation should include **specification audits** in addition to video audits. For prompt-refinement, planner-based, or causal-chain methods, papers should report whether the generated physical variables are valid, whether they are sufficient for the requested event, and whether the final video follows them. This is the evaluation counterpart to the method taxonomy in Section 6: once physics enters through prompt, planner, reward, geometry, simulator, or latent dynamics, the benchmark should test that entry point rather than only the visual output.

### 8.6 Evaluation takeaway

A credible physical evaluation should answer five questions. What physical property is being tested? What observable proxy is used? What judge produces the score? What horizon and interaction regime are covered? What failure slices are reported? Without these details, aggregate "physics" scores are easy to overinterpret. We therefore recommend that papers report a compact evaluation checklist: property set, horizon, intervention type, observables, judge type, calibration protocol, and failure modes. This turns physical consistency from a vague qualitative claim into a falsifiable experimental claim.

## 9. Open Problems

### 9.1 Scaling physical supervision

Large video models benefit from enormous visual datasets, but physical supervision is scarce. Most real videos lack force, mass, contact, material, and counterfactual labels. Future datasets should combine real-world diversity with simulator-derived physical structure and interaction-based causal evidence.

### 9.2 Beyond rigid-body Newtonian physics

Much current work focuses on gravity, rigid-body collision, or simple object motion. Real-world physical intelligence requires fluids, deformables, cloth, granular materials, fracture, adhesion, heat, light, electromagnetism, biological motion, and human-object interaction. Recent deformable and field-based systems such as DeformMaster, MatPhys, DiffWind, and PhyCo are early steps toward this broader regime [@li_deformmaster_2026; @yang_matphys_2026; @lei_diffwind_2026; @narayanan_phyco_2026]. Scientific physical prediction work, such as geometry-aware world models for transient convective heat transfer, also suggests that the world-model framing can extend beyond object-centric videos into thermal and fluid dynamics [@heat_transfer_worldmodels_2026]. Benchmarks such as Physics-IQ begin to broaden the scope, but methods remain limited.

### 9.3 Long-horizon closed-loop drift

Short videos can hide physical inconsistencies. Closed-loop systems cannot. Interactive world models must maintain state under repeated action, recover from off-distribution states, and avoid compounding errors. This is a major challenge for robotics, driving, and interactive generation.

### 9.4 Representation mismatch

Generative models prefer continuous latent spaces; physics prefers structured states. Bridging latent tokens, objects, particles, 3D Gaussians, and simulator states remains unresolved. A promising direction is hybrid representation: renderable, learnable, and simulatable.

### 9.5 Reliable physical evaluation

Physical evaluation needs better ground truth. VLM judges are scalable but unreliable for quantitative physics. Simulators are precise but incomplete. Human judgments are expensive and often qualitative. Future benchmarks should report judge type, physical property coverage, failure modes, and known blind spots.

### 9.6 Counterfactual and causal validity

A model that predicts the most likely future is not necessarily causal. Physical world models should answer counterfactual questions: what if the force were larger, the obstacle absent, the surface slippery, or the object heavier? Counterfactual validity is central for planning and intervention.

### 9.7 Physical consistency versus creative control

Generative media often values creativity over realism. A useful world model may need to support both realistic physics and stylized rule systems. The question becomes: can a model preserve the physical laws of a specified world, whether real or fictional?

### 9.8 Physical structure versus perceptual flexibility

Physics-native models based on Hamiltonian, Lagrangian, or variational principles offer a path toward stable and interpretable rollouts. But such principles can also be too rigid if applied naively to contact-rich, dissipative, visually complex environments. Future systems must learn when to impose hard physical structure, when to use it as a soft bias, and when to rely on data-driven residuals. This balance is central to combining foundation-scale visual priors with physically meaningful dynamics.

### 9.9 The synthetic-to-real physical supervision gap

Large simulator-generated suites such as PhysInOne and physically annotated 4D frameworks such as DynamicVerse are important because they expose hidden physical state that real videos usually lack [@zhou_physinone_2026; @wen_dynamicverse_2025]. Yet they also sharpen the synthetic-to-real problem. A model may perform well on simulator-rendered falling, bouncing, fluid, or optical phenomena while failing on real-world clutter, imperfect measurements, unusual materials, camera artifacts, or unmodeled human-object interaction. Future datasets should therefore report not only scale and coverage, but also transfer tests: simulator-to-real, synthetic-to-internet-video, and controlled-to-in-the-wild physical generalization.

### 9.10 The asset-to-rollout gap

Physics-grounded asset generation is a useful primitive for interactive worlds. PhysForge and PhysX-Anything, for example, target 3D assets with physical parameters, articulation, or simulation-ready structure rather than purely visual meshes [@physforge_2026; @cao_physx_anything_2025]. However, a physically annotated asset is not the same as a physically consistent world model. Rollout validity still depends on contacts, constraints, controllers, scene assembly, numerical simulation, and how generative refinement changes state. This creates a hierarchy of physical grounding: asset validity, scene validity, transition validity, interaction validity, and closed-loop validity. Future papers should make clear which level they address.

### 9.11 The specification-to-video faithfulness gap

Prompt refinement, event-chain reasoning, and agentic planning are increasingly used to make physical conditions explicit before generation [@wu_phyprompt_2026; @wang_event_causal_thought_2026; @feng_newton_2026]. This creates a new failure mode: the intermediate specification may be physically reasonable, but the video generator may ignore it; or the video may look plausible even though the specification contains incorrect physical assumptions. Future benchmarks should therefore evaluate three objects separately: the original user request, the inferred physical specification, and the generated video. This separation is especially important for text-to-video systems because natural-language prompts often under-specify mass, material, friction, contact geometry, and causal ordering.

### 9.12 The differentiable-engine scalability gap

Differentiable physics and differentiable world engines are attractive because they expose gradients for planning, system identification, and policy learning [@diff_taichi_2019; @li_orbisim_2026]. However, differentiability alone does not solve physical coverage. Contact, friction, deformation, topology change, discontinuities, and long-horizon numerical stability are precisely the phenomena where gradients can become unstable or expensive. The next generation of physical world models must therefore decide where differentiability is essential, where black-box simulation is sufficient, and where learned residuals should absorb unmodeled effects.

**Table 8. Open problems and research agenda for physically consistent world models.**

| Open problem | Why it is hard | Current partial remedies | What to measure next |
|---|---|---|---|
| Physical supervision at scale | Real videos rarely expose mass, force, contact, material, or counterfactual state. | Simulator suites, physically annotated 4D data, asset generators [@zhou_physinone_2026; @wen_dynamicverse_2025; @physforge_2026] | Simulator-to-real transfer and hidden-state recovery. |
| Non-rigid and field dynamics | Deformation, fluids, wind, cloth, and granular media are high-dimensional and partially observed. | Controllable physical priors, material-aware deformable models, and field-based differentiable systems [@narayanan_phyco_2026; @li_deformmaster_2026; @yang_matphys_2026; @lei_diffwind_2026] | Material parameter error, field recovery, and action-conditioned deformation. |
| Long-horizon closed-loop drift | Small state errors compound under interaction and revisitation. | Memory-augmented interactive models and embodied closed-loop benchmarks [@stableworld_2026; @ye_mind_2026; @worldarena2_2026] | Revisit consistency, controllability decay, and recovery after perturbation. |
| Representation mismatch | Video latents are scalable but entangle geometry, material, and dynamics. | Gaussians, particles, geometry forcing, and physics-native latents [@wang_contactgaussian_2026; @wu_geometry_forcing_2026; @xiao_lawm_2026] | Whether learned state is renderable, simulatable, and controllable. |
| Judge reliability | VLM judges can miss quantitative physical errors. | Human reasoning traces, projective-geometry residuals, quantitative VLM probes [@zhang_physion_eval_2026; @wu_pdi_bench_2026; @quantiphy_2025] | Judge calibration by law, regime, and difficulty. |
| Counterfactual validity | Likely-future prediction does not imply causal intervention ability. | Counterfactual datasets, impossible-video tests, planning projection [@baradel_cophy_2019; @bai_impossible_videos_2025; @ziakas_gvpwm_2026] | Correct alternative futures under changed force, mass, material, or action. |
| Specification faithfulness | A good physical plan may be ignored by the generator. | Prompt refinement, VLM planning, event-chain reasoning, agentic verification [@wu_phyprompt_2026; @zhu_vlipp_2025; @wang_event_causal_thought_2026; @feng_newton_2026] | Agreement among user request, inferred physical variables, and final video. |
| Differentiable-engine scalability | Gradients through contact, friction, and deformation can be unstable or expensive. | Differentiable simulators and engine-like world models [@diff_taichi_2019; @li_orbisim_2026] | Stability, cost, and policy improvement across physical regimes. |
| Asset-to-rollout validity | Simulation-ready assets still need valid scene assembly and transitions. | Physics-grounded and sim-ready asset generation [@physforge_2026; @cao_physx_anything_2025] | Asset validity, scene validity, transition validity, and closed-loop validity separately. |

## 10. Roadmap

We see nine promising directions.

First, build multimodal physical datasets that combine video, depth, 3D state, tactile signals, audio, robot actions, physical asset parameters, and simulator state. The key is not only scale, but coverage over physical phenomena and explicit transfer tests.

Second, develop hybrid models that combine scalable video foundation models with explicit physical state and differentiable simulation.

Third, develop geometry-aware and physics-native representations that preserve object identity, scale, support relations, contacts, and material state before generation begins.

Fourth, design law-specific and task-specific benchmarks that diagnose physical failures rather than aggregate them into a single score.

Fifth, improve physical judges through quantitative grounding, formal verification, and calibration against simulator or human measurements.

Sixth, move from passive generation to interactive, closed-loop evaluation, where physical errors become operationally visible.

Seventh, establish reporting standards for physical world models: property coverage, horizon, interaction regime, observables, judge type, failure slices, and out-of-distribution counterfactual tests.

Eighth, evaluate specification faithfulness for prompt-, planner-, and causal-chain-based methods. The field should measure not only whether the final video appears physically plausible, but whether the inferred physical variables and causal events are valid and obeyed.

Ninth, scale differentiable physical engines beyond rigid-body scenes. This requires hybrid differentiable simulation, learned residuals, robust contact handling, and benchmarks that include deformable, granular, fluid, and tool-mediated interaction.

## 11. Conclusion

World models are becoming a unifying substrate for video generation, robotics, autonomous driving, embodied AI, and interactive simulation. But the field risks conflating visual realism with physical understanding. This survey argues that physically consistent world models should be evaluated and designed around physical validity: the preservation of task-relevant regularities under prediction, generation, action, and counterfactual intervention.

The path forward is neither purely neural nor purely symbolic, neither purely generative nor purely simulational. It likely requires hybrid systems that combine the coverage and realism of foundation models with the structure and reliability of physical representations, simulators, and law-aware evaluation. Moving from visual realism to physical validity is therefore not a narrow benchmark problem. It is a central step toward world models that can be trusted as substrates for intelligent action.

## Acknowledgments

To be completed for the submission version.

## Notes for Next Revision

- Replace metadata-light BibTeX entries with full author/venue fields.
- Audit benchmark-law scores after detailed reading of each benchmark paper.
- Convert figure drafts and the generated benchmark-law heatmap into publication-quality vector figures.
- Tighten Section 6 and Section 7 after detailed reading of each P0 method paper.
- Decide which long tables should move to appendix/supplement for TPAMI length control.
