# Awesome-PhyWM

        A curated reading list and survey workspace for **Physically Consistent World Models**.

        This repository accompanies the TPAMI-style survey draft:

        **From Visual Realism to Physical Validity: A Survey on Physically Consistent World Models**

        ## What This Repo Contains

        - Survey manuscript draft and Overleaf-ready LaTeX source.
        - A broad paper pool for physically consistent / physics-grounded world models.
        - A method taxonomy with **73** representative entries.
        - A benchmark-law matrix with **32** benchmark entries.
        - SVG figures for project pages, talks, and paper revisions.

        ## Quick Links

        - [Project homepage](docs/index.html)
        - [Survey manuscript](paper/manuscript.md)
        - [Method taxonomy](data/method_taxonomy_v0.csv)
        - [Benchmark-law matrix](data/benchmark_law_matrix_v0.csv)
        - [Figure inventory](paper/figures_v0.md)
        - [Overleaf package](paper/overleaf_physwm_tpami.zip)

        ## Core Thesis

        Visual realism is not physical validity. A useful physical world model should preserve task-relevant regularities under prediction, generation, action, and counterfactual intervention.

        ## Awesome List

        ## 0. Positioning Surveys and Adjacent Reviews

| Paper | Year | Why it matters for our survey |
|---|---:|---|
| [Physics-Informed Computer Vision: A Review and Perspectives](https://arxiv.org/abs/2305.18035) | 2023 | Broad physics-informed CV taxonomy; useful predecessor but not world-model-specific. |
| [Exploring the Evolution of Physics Cognition in Video Generation: A Survey](https://arxiv.org/abs/2503.21765) | 2025 | Closest video-generation survey; our distinction should be world-model/action/evaluation framing. |
| [A Comprehensive Survey on World Models for Embodied AI](https://arxiv.org/abs/2510.16732) | 2025 | Embodied AI world model survey; explicitly notes need for physical-consistency evaluation. |
| [World Model for Robot Learning: A Comprehensive Survey](https://arxiv.org/abs/2605.00080) | 2026 | Robotics-centered world-model survey; our paper should be broader across visual simulation and physical validity. |
| [A Survey of World Models for Autonomous Driving](https://arxiv.org/abs/2501.11260) | 2025 | Driving-specific taxonomy; useful for autonomous-driving application section. |
| [World Models for Autonomous Driving: An Initial Survey](https://arxiv.org/abs/2403.02622) | 2024 | Early driving world model survey. |
| [3D and 4D World Modeling: A Survey](https://arxiv.org/abs/2509.07996) | 2025 | 3D/4D representation-centered survey; our paper should connect these to physical laws. |
| [Learning the Physical World from Videos: A Prospective Study on World Models](https://www.preprints.org/manuscript/202604.0503) | 2026 | Positioning piece around learning physical worlds from video. |
| [Video Generation Models as World Models: Efficient Paradigms, Architectures and Algorithms](https://arxiv.org/abs/2603.28489) | 2026 | Efficiency/architecture angle for video generators as world models. |
| [A Mechanistic View on Video Generation as World Models: State and Dynamics](https://arxiv.org/abs/2601.17067) | 2026 | Conceptual framing that separates state representation from dynamics in video-generation world models. |
| [From Generative Engines to Actionable Simulators: The Imperative of Physical Grounding in World Models](https://arxiv.org/abs/2601.15533) | 2026 | Directly supports our central framing: visual engines must become actionable simulators with causal, constraint-aware, closed-loop validity. |
| [How Far is Video Generation from World Model: A Physical Law Perspective](https://arxiv.org/abs/2411.02385) | 2024 | Important empirical argument: scaling does not automatically recover physical laws. |

## 1. Foundation World Simulators and Interactive Video World Models

| Paper / System | Year | Notes |
|---|---:|---|
| [Video generation models as world simulators / Sora technical report](https://openai.com/index/video-generation-models-as-world-simulators/) | 2024 | Popularized the claim that scaled video models can become world simulators; also admits simulator limitations. |
| [Genie: Generative Interactive Environments](https://arxiv.org/abs/2402.15391) | 2024 | First large unsupervised generative interactive environment; latent action space from videos. |
| [Cosmos World Foundation Model Platform for Physical AI](https://arxiv.org/abs/2501.03575) | 2025 | Foundation world model platform for Physical AI. |
| [V-JEPA 2: Self-Supervised Video Models Enable Understanding, Prediction and Planning](https://arxiv.org/abs/2506.09985) | 2025 | Latent video prediction and planning; useful bridge from representation learning to world models. |
| [PhysInOne: Visual Physics Learning and Reasoning in One Suite](https://arxiv.org/abs/2604.09415) | 2026 | Large-scale visual physics suite with 2M videos, 71 physical phenomena, multi-modal annotations, and benchmark tasks. |
| [Yume: An Interactive World Generation Model](https://arxiv.org/abs/2507.17744) | 2025 | Interactive world generation via image/text/video prompts and keyboard control. |
| [Hunyuan-GameCraft: High-dynamic Interactive Game Video Generation with Hybrid History Condition](https://arxiv.org/abs/2506.17201) | 2025 | Game-world interactive video generation with large gameplay data. |
| [Hunyuan-GameCraft-2: Instruction-following Interactive Game World Model](https://arxiv.org/abs/2511.23429) | 2025 | Instruction-driven interactive game world modeling. |
| [Matrix-Game 2.0: An Open-Source, Real-Time, and Streaming Interactive World Model](https://arxiv.org/abs/2508.13009) | 2025 | Real-time streaming interactive world model. |
| [Matrix-Game 3.0: Real-Time and Streaming Interactive World Model with Long-Horizon Memory](https://arxiv.org/abs/2604.08995) | 2026 | Memory-augmented long-horizon interactive generation. |
| [WorldCam: Interactive Autoregressive 3D Gaming Worlds with Camera Pose as a Unifying Geometric Representation](https://arxiv.org/abs/2603.16871) | 2026 | Camera pose as geometric action representation; relevant to geometry/physical consistency. |
| [StableWorld: Towards Stable and Consistent Long Interactive Video Generation](https://arxiv.org/abs/2601.15281) | 2026 | Addresses long-horizon temporal degradation in interactive video generation. |
| [Infinite-World: Scaling Interactive World Models to 1000-Frame Horizons](https://rq-wu.github.io/projects/infinite-world/) | 2026 | Long-horizon memory and consistency; project reports arXiv 2602.02393. |
| [SANA-WM: Efficient Minute-Scale World Modeling with Hybrid Linear Diffusion Transformer](https://arxiv.org/abs/2605.15178) | 2026 | Efficient one-minute 720p camera-controllable world model. |
| [HY-World 2.0: A Multi-Modal World Model for Reconstructing, Generating, and Simulating 3D Worlds](https://arxiv.org/abs/2604.14268) | 2026 | 3D world generation/reconstruction/simulation with 3DGS. |
| [PhysForge: Generating Physics-Grounded 3D Assets for Interactive Virtual World](https://arxiv.org/abs/2605.05163) | 2026 | Physics-parameterized 3D asset generation; useful for building interactive physical environments. |

## 2. Physics-Grounded Video Generation and Physical Alignment

| Paper | Year | Physics entry point |
|---|---:|---|
| [VideoPhy: Evaluating Physical Commonsense for Video Generation](https://arxiv.org/abs/2406.03520) | 2024 | Benchmark/evaluator; early evidence that video models lack physical commonsense. |
| [T2V-Turbo: Breaking the Quality Bottleneck of Video Consistency Model with Mixed Reward Feedback](https://arxiv.org/abs/2405.18750) | 2024 | General reward-feedback video generation; useful precursor for physics-specific reward optimization. |
| [VideoDPO: Omni-Preference Alignment for Video Diffusion Generation](https://arxiv.org/abs/2412.14167) | 2024 | General video DPO/preference alignment; contrast with physically grounded DPO/RL. |
| [Prompt-A-Video: Prompt Your Video Diffusion Model via Preference-Aligned LLM](https://arxiv.org/abs/2412.15156) | 2024 | LLM-based prompt optimization for T2V; useful for prompt/control discussion. |
| [PhysHPO: Hierarchical Fine-grained Preference Optimization for Physically Plausible Video Generation](https://arxiv.org/abs/2508.10858) | 2025 | Preference optimization across instance/state/motion/semantic levels. |
| [PhysMaster: Mastering Physical Representation for Video Generation via Reinforcement Learning](https://arxiv.org/abs/2510.13809) | 2025 | RL alignment targeting physical representation rather than only output-level preference. |
| [PhysCorr: Dual-Reward DPO for Physics-Constrained Text-to-Video Generation with Automated Preference Selection](https://arxiv.org/abs/2511.03997) | 2025 | Physics-constrained DPO with separate physical and perceptual reward signals. |
| [PhysCtrl: Generative Physics for Controllable and Physics-Grounded Video Generation](https://arxiv.org/abs/2509.20358) | 2025 | Simulator-generated 3D point trajectories; force/material conditioning. |
| [VLIPP: Towards Physically Plausible Video Generation with Vision and Language Planning](https://arxiv.org/abs/2503.23368) | 2025 | VLM-assisted planning and physical commonsense refinement before video generation. |
| [NewtonGen: Physics-Consistent and Controllable Text-to-Video Generation via Neural Newtonian Dynamics](https://arxiv.org/abs/2509.21309) | 2025 | Learnable Neural Newtonian Dynamics as latent dynamical guidance. |
| [What about gravity in video generation? Post-Training Newton's Laws with Verifiable Rewards](https://arxiv.org/abs/2512.00425) | 2025 | Verifiable Newtonian rewards using optical-flow/mass proxies; NewtonBench-60K. |
| [ProPhy: Progressive Physical Alignment for Dynamic World Simulation](https://arxiv.org/abs/2512.05564) | 2025 | Mixture-of-Physics-Experts and VLM-transferred physical alignment. |
| [PhysChoreo: Physics-Controllable Video Generation with Part-Aware Semantic Grounding](https://arxiv.org/abs/2511.20562) | 2025 | Part-aware physical property reconstruction and editable simulation. |
| [PhysVideoGenerator: Towards Physically Aware Video Generation via Latent Physics Guidance](https://arxiv.org/abs/2601.03665) | 2026 | Uses latent physical guidance to steer video generation toward physically plausible dynamics. |
| [PhyPrompt: RL-based Prompt Refinement for Physically Plausible Text-to-Video Generation](https://arxiv.org/abs/2603.03505) | 2026 | Prompt-level physical specification via RL-trained refinement. |
| [Chain of Event-Centric Causal Thought for Physically Plausible Video Generation](https://arxiv.org/abs/2603.09094) | 2026 | Event-level causal decomposition before generation; useful for specification/inference taxonomy. |
| [PhysAlign: Physics-Coherent Image-to-Video Generation through Feature and 3D Representation Alignment](https://arxiv.org/abs/2603.13770) | 2026 | Aligns feature and 3D representations to improve image-conditioned physical coherence. |
| [PhysVideo: Physically Plausible Video Generation with Cross-View Geometry Guidance](https://arxiv.org/abs/2603.18639) | 2026 | Uses synchronized cross-view geometry guidance to improve 3D spatial coherence and plausibility. |
| [PhysVid: Physics Aware Local Conditioning for Generative Video Models](https://arxiv.org/abs/2603.26285) | 2026 | Local physical conditioning for improving physical plausibility in video generation. |
| [Phantom: Physics-Infused Video Generation via Joint Modeling of Visual and Latent Physical Dynamics](https://arxiv.org/abs/2604.08503) | 2026 | Jointly models visual dynamics and latent physical dynamics rather than treating physics only as a post-hoc reward. |
| [PhyCo: Learning Controllable Physical Priors for Generative Motion](https://arxiv.org/abs/2604.28169) | 2026 | Learns controllable priors for friction, restitution, deformation, and force from simulator-generated physical property maps and VLM reward feedback. |
| [PhyMotion: Structured 3D Motion Reward for Physics-Grounded Human Video Generation](https://arxiv.org/abs/2605.14269) | 2026 | Uses recovered 3D human state and MuJoCo simulation to score kinematic plausibility, contact/balance, and dynamic feasibility. |
| [Goal Force: Teaching Video Models To Accomplish Physics-Conditioned Goals](https://arxiv.org/abs/2601.05848) | 2026 | Force-vector goal specification and causal physical primitives. |
| [PhysRVG: Physics-Aware Unified Reinforcement Learning for Video Generative Models](https://arxiv.org/abs/2601.11087) | 2026 | RL/post-training for collision/rigid-body constraints; PhysRVGBench. |
| [PhyWorld: Physics-Faithful World Model for Video Generation](https://arxiv.org/abs/2605.19242) | 2026 | Two-stage post-training: continuation + physics preference DPO; per-law scoring. |
| [NEWTON: Agentic Planning for Physically Grounded Video Generation](https://arxiv.org/abs/2605.18396) | 2026 | Treats generation as one action in a tool-using planning loop; emphasizes sufficient, dynamic, verifiable physical conditioning. |
| [World-R1: Reinforcing 3D Constraints for Text-to-Video Generation](https://arxiv.org/abs/2604.24764) | 2026 | RL alignment with 3D-aware rewards; important geometric-consistency branch of physical alignment. |
| [Physical Simulator In-the-Loop Video Generation](https://arxiv.org/abs/2603.06408) | 2026 | Reconstructs 4D scene; simulator-guided trajectories during generation. |
| [RealWonder: Real-Time Physical Action-Conditioned Video Generation](https://arxiv.org/abs/2603.05449) | 2026 | Physics simulation as action-to-visual bridge; real-time interactive generation. |
| [AV-Phys Bench: Do Joint Audio-Video Generation Models Understand Physics?](https://arxiv.org/abs/2605.07061) | 2026 | Cross-modal physical commonsense for audio-video generation. |
| [Geo-Align: Video Generation Alignment via Metric Geometry Reward](https://arxiv.org/abs/2605.23903) | 2026 | RL with metric 3D/camera trajectory reward; geometry consistency. |
| [Mind the Generative Details: Direct Localized Detail Preference Optimization for Video Diffusion Models](https://arxiv.org/abs/2601.04068) | 2026 | Local region-level DPO; not physics-specific, but useful for fine-grained alignment methodology. |

## 3. 3D / 4D / Gaussian / Differentiable Physics World Models

| Paper | Year | Notes |
|---|---:|---|
| [Neural Scene Flow Fields for Space-Time View Synthesis of Dynamic Scenes](https://arxiv.org/abs/2011.13084) | 2020 | Dynamic NeRF with scene flow; representation precursor, not physical by itself. |
| [D-NeRF: Neural Radiance Fields for Dynamic Scenes](https://arxiv.org/abs/2011.13961) | 2020 | Canonical dynamic NeRF; useful contrast to physics-grounded dynamic fields. |
| [Nerfies: Deformable Neural Radiance Fields](https://arxiv.org/abs/2011.12948) | 2020 | Deformation-based dynamic reconstruction; physically unconstrained. |
| [HyperNeRF: A Higher-Dimensional Representation for Topologically Varying Neural Radiance Fields](https://arxiv.org/abs/2106.13228) | 2021 | Handles topology-changing dynamic scenes; good for representation discussion. |
| [PhysGaussian: Physics-Integrated 3D Gaussians for Generative Dynamics](https://arxiv.org/abs/2311.12198) | 2023 | What-you-see-is-what-you-simulate; MPM over Gaussian kernels. |
| [4D Gaussian Splatting for Real-Time Dynamic Scene Rendering](https://arxiv.org/abs/2310.08528) | 2023 | Efficient dynamic 3DGS baseline; representation-level dynamics without explicit physics. |
| [Dynamic 3D Gaussians: Tracking by Persistent Dynamic View Synthesis](https://arxiv.org/abs/2308.09713) | 2023 | Persistent Gaussians for dynamic scenes; useful for identity/persistence discussion. |
| [Deformable 3D Gaussians for High-Fidelity Monocular Dynamic Scene Reconstruction](https://arxiv.org/abs/2309.13101) | 2023 | Monocular dynamic 3DGS; contrast physical vs purely geometric motion fields. |
| [Mirage2Matter: A Physically Grounded Gaussian World Model from Video](https://arxiv.org/abs/2602.00096) | 2026 | 3DGS reconstruction + physically grounded simulation for embodied data generation. |
| [ContactGaussian-WM: Learning Physics-Grounded World Model from Videos](https://arxiv.org/abs/2602.11021) | 2026 | Unified Gaussian representation for visual appearance and collision geometry; differentiable rigid-body physics. |
| [Learning Physics-Grounded 4D Dynamics with Neural Gaussian Force Fields](https://arxiv.org/abs/2602.00148) | 2026 | Neural Gaussian Force Field; 3D Gaussian perception + physical dynamics. |
| [DynamicVerse: A Physically-Aware Multimodal Framework for 4D World Modeling](https://arxiv.org/abs/2512.03000) | 2025 | Multimodal 4D world modeling dataset/framework with large-scale physical annotations and generative baselines. |
| [PanoWorld: Geometry-Consistent Panoramic Video World Modeling](https://arxiv.org/abs/2605.15391) | 2026 | 360-degree video world modeling with depth and 3D trajectory consistency regularization. |
| [GeoWorld: Geometric World Models](https://arxiv.org/abs/2602.23058) | 2026 | Geometric world representation with hyperbolic latent structure and hierarchical JEPA-style learning. |
| [Geometry Forcing: Marrying Video Diffusion and 3D Representation for Consistent World Modeling](https://openreview.net/forum?id=ULXYZCms41) | 2026 | Aligns video diffusion latents with geometric foundation features through angular and scale objectives. |
| [Phys4D: Fine-Grained Physics-Consistent 4D Modeling from Video Diffusion](https://arxiv.org/abs/2603.03485) | 2026 | Lifts video diffusion into 4D physical representations via geometry/motion pretraining, simulation SFT, and RL correction. |
| [Neural Fields as World Models](https://arxiv.org/abs/2602.18690) | 2026 | Spatially structured neural-field dynamics as an isomorphic world-model alternative to compressed latent states. |
| [i-PhysGaussian: Implicit Physical Simulation for 3D Gaussian Splatting](https://arxiv.org/abs/2602.17117) | 2026 | Implicit MPM integrator for stable Gaussian physical simulation. |
| [Learning a Particle Dynamics Model with Real-world Videos](https://arxiv.org/abs/2605.23845) | 2026 | Learns particle dynamics from unlabeled real-world videos with Gaussian rendering supervision. |
| [DeformMaster: An Interactive Physics-Neural World Model for Deformable Objects from Videos](https://arxiv.org/abs/2605.09586) | 2026 | Video-derived interactive physics-neural world model for deformable objects with material experts and neural residuals. |
| [MatPhys: Learning Material-Aware Physics Parameters for Deformable Object Simulation from Videos](https://arxiv.org/abs/2605.19386) | 2026 | Infers part-level material-aware physical parameters for deformable simulation from monocular videos. |
| [DiffWind: Physics-Informed Differentiable Modeling of Wind-Driven Object Dynamics](https://arxiv.org/abs/2603.09668) | 2026 | Combines physical constraints with differentiable modeling for wind-driven object dynamics and invisible force fields. |
| [GAF: Gaussian Action Field as a Dynamic World Model for Robotic Manipulation](https://arxiv.org/abs/2506.14135) | 2025 | Motion-aware 4D Gaussian representation for action reasoning. |
| [GaussianDream: A Feed-Forward 3D Gaussian World Model for Robotic Manipulation](https://arxiv.org/abs/2605.20752) | 2026 | Future Gaussian prediction as dense supervision for manipulation policies. |
| [GEM-4D: Geometry-Enhanced Video World Models for Robot Manipulation](https://arxiv.org/abs/2605.22882) | 2026 | Dense 4D correspondence supervision for physically/geometry grounded video rollouts. |
| [Scan, Materialize, Simulate: A Generalizable Framework for Physically Grounded Robot Planning](https://arxiv.org/abs/2505.14938) | 2025 | 3DGS + segmentation + VLM material inference + physics simulator. |
| [PhysX-Anything: Simulation-Ready Physical 3D Assets from Single Image](https://physx-anything.github.io/) | 2025 | Generates simulation-ready physical 3D assets from a single image; useful for the asset-to-rollout discussion. |

## 4. Autonomous Driving World Models and Physical Consistency

| Paper | Year | Notes |
|---|---:|---|
| [DriveDreamer: Towards Real-world-driven World Models for Autonomous Driving](https://arxiv.org/abs/2309.09777) | 2023 | Early real-world driving diffusion world model. |
| [Drive-WM: Driving into the Future: Multiview Visual Forecasting and Planning with World Model](https://arxiv.org/abs/2311.17918) | 2023 | Multiview visual forecasting and planning. |
| [Vista: A Generalizable Driving World Model with High Fidelity and Versatile Controllability](https://arxiv.org/abs/2405.17398) | 2024 | High-fidelity controllable driving world model; rewards for action evaluation. |
| [DriveDreamer4D: World Models Are Effective Data Machines for 4D Driving Scene Representation](https://arxiv.org/abs/2410.13571) | 2024 | Uses video world model priors for 4D driving scene representation. |
| [GAIA-2: A Controllable Multi-View Generative World Model for Autonomous Driving](https://arxiv.org/abs/2503.20523) | 2025 | Structured conditioning: ego dynamics, agents, environment, road semantics. |
| [Enhancing Physical Consistency in Lightweight World Models](https://arxiv.org/abs/2509.12437) | 2025 | Physics-Informed BEV World Model for compact physical prediction. |
| [GenieDrive: Towards Physics-Aware Driving World Model with 4D Occupancy Guided Video Generation](https://arxiv.org/abs/2512.12751) | 2025 | 4D occupancy as physics-informed intermediate. |
| [Toward Physically Consistent Driving Video World Models under Challenging Trajectories / PhyGenesis](https://arxiv.org/abs/2603.24506) | 2026 | Challenging trajectory correction + physics-enhanced video generator. |
| [WorldLens: Full-Spectrum Evaluations of Driving World Models in Real World](https://arxiv.org/abs/2512.10958) | 2025 | Driving benchmark: generation, reconstruction, action-following, downstream tasks, human preference. |
| [Is Your Driving World Model an All-Around Player?](https://arxiv.org/abs/2605.10858) | 2026 | Updated WorldLens benchmark framing. |

### 4.1 Driving simulators and closed-loop evaluation

| Paper / Benchmark | Year | Notes |
|---|---:|---|
| [CARLA: An Open Urban Driving Simulator](https://arxiv.org/abs/1711.03938) | 2017 | Open urban driving simulator; basic physical/traffic substrate for many closed-loop studies. |
| [MetaDrive: Composing Diverse Driving Scenarios for Generalizable Reinforcement Learning](https://arxiv.org/abs/2109.12674) | 2021 | Procedural/data-driven driving scenarios with efficient physics. |
| [nuPlan: A closed-loop ML-based planning benchmark for autonomous vehicles](https://arxiv.org/abs/2106.11810) | 2021 | Large-scale closed-loop planning benchmark; important for action-consistency discussion. |
| [ScenarioNet: Open-Source Platform for Large-Scale Traffic Scenario Simulation and Modeling](https://arxiv.org/abs/2306.12241) | 2023 | Replays real-world scenarios in MetaDrive; bridges log data and interactive simulation. |
| [Bench2Drive: Towards Multi-Ability Benchmarking of Closed-Loop End-To-End Autonomous Driving](https://arxiv.org/abs/2406.03877) | 2024 | Closed-loop evaluation under many routes/weather/scenarios; useful contrast to open-loop video prediction. |
| [NAVSIM: Data-Driven Non-Reactive Autonomous Vehicle Simulation and Benchmarking](https://arxiv.org/abs/2406.15349) | 2024 | Middle ground between open-loop and closed-loop; simulation-derived safety/progress metrics. |
| [Bench2Drive-VL: Benchmarks for Closed-Loop Autonomous Driving with Vision-Language Models](https://arxiv.org/abs/2604.01259) | 2026 | Closed-loop benchmark for VLM-based driving; relevant to language-conditioned world models. |
| [Bench2Drive-Robust: Benchmarking Closed-Loop Autonomous Driving under Deployment Perturbations](https://arxiv.org/abs/2605.18059) | 2026 | Robustness under sensor/frame/latency/ego-state perturbations; important for interactive stability. |

## 5. Robotic / Embodied / Visuo-Tactile World Models

| Paper | Year | Notes |
|---|---:|---|
| [Learning Universal Policies via Text-Guided Video Generation](https://arxiv.org/abs/2302.00111) | 2023 | Policy-as-video formulation; early bridge from video generation to robot control. |
| [Learning Interactive Real-World Simulators / UniSim](https://arxiv.org/abs/2310.06114) | 2023 | Universal interactive simulator from heterogeneous data; foundational embodied world-model paper. |
| [RoboGen: Towards Unleashing Infinite Data for Automated Robot Learning via Generative Simulation](https://arxiv.org/abs/2311.01455) | 2023 | Generative simulation pipeline for robot skill learning. |
| [RoboDreamer: Learning Compositional World Models for Robot Imagination](https://arxiv.org/abs/2404.12377) | 2024 | Text/video world model for compositional robotic imagination. |
| [EVA: An Embodied World Model for Future Video Anticipation](https://arxiv.org/abs/2410.15461) | 2024 | Embodied video anticipation and EVA-Bench. |
| [Robot See Robot Do: Imitating Articulated Object Manipulation with Monocular 4D Reconstruction](https://arxiv.org/abs/2409.18121) | 2024 | 4D reconstruction for imitation and physical execution; useful bridge from visual reconstruction to action. |
| [Structured World Models from Human Videos](https://arxiv.org/abs/2308.10901) | 2023 | Learns affordance-space world models from human videos and adapts to robot interaction. |
| [DexSim2Real^2: Building Explicit World Model for Precise Articulated Object Dexterous Manipulation](https://arxiv.org/abs/2409.08750) | 2024 | Active one-step interaction builds explicit digital-twin world model for articulated objects. |
| [ManipDreamer: Boosting Robotic Manipulation World Model with Action Tree and Visual Guidance](https://arxiv.org/abs/2504.16464) | 2025 | Instruction decomposition + depth/semantic guidance for temporal/physical consistency. |
| [PIN-WM: Learning Physics-INformed World Models for Non-Prehensile Manipulation](https://arxiv.org/abs/2504.16693) | 2025 | Differentiable physics + Gaussian Splatting observational loss for few-shot rigid-body dynamics. |
| [RoboScape: Physics-informed Embodied World Model](https://arxiv.org/abs/2506.23135) | 2025 | Depth prediction + keypoint dynamics for robotic physical plausibility. |
| [ProTerrain: Probabilistic Physics-Informed Rough Terrain World Modeling](https://arxiv.org/abs/2510.19364) | 2025 | Physics-informed probabilistic terrain world model with uncertainty propagation. |
| [Ctrl-World: A Controllable Generative World Model for Robot Manipulation](https://arxiv.org/abs/2510.10125) | 2025 | Multi-view future generation for robot manipulation with controllability and physical-scene grounding. |
| [Robot Learning from a Physical World Model / PhysWorld](https://arxiv.org/abs/2511.07416) | 2025 | Video generation + physical reconstruction + residual RL for robot manipulation. |
| [MIND-V: Hierarchical Video Generation for Long-Horizon Robotic Manipulation with RL-based Physical Alignment](https://arxiv.org/abs/2512.06628) | 2025 | Hierarchical robotic video generation with V-JEPA physical foresight reward. |
| [RoboScape-R: Unified Reward-Observation World Models for Generalizable Robotics Training via RL](https://arxiv.org/abs/2512.03556) | 2025 | World model as RL proxy environment with endogenous rewards. |
| [World Models Can Leverage Human Videos for Dexterous Manipulation / DexWM](https://arxiv.org/abs/2512.13644) | 2025 | Uses human videos as a broad physical prior for dexterous hand-object world modeling. |
| [Visuo-Tactile World Models](https://arxiv.org/abs/2602.06001) | 2026 | Adds tactile grounding for contact physics; improves object permanence/laws of motion. |
| [Grounding Generated Videos in Feasible Plans via World Models](https://arxiv.org/abs/2602.01960) | 2026 | GVP-WM projects video-generated plans onto dynamically feasible latent trajectories; key bridge between video imagination and executable action. |
| [Learning Physics from Pretrained Video Models / PhysGen](https://arxiv.org/abs/2603.00110) | 2026 | Uses pretrained autoregressive video models as proxy physical simulators for continuous and sequential robot manipulation. |
| [Building Explicit World Model for Zero-Shot Open-World Object Manipulation](https://arxiv.org/abs/2603.13825) | 2026 | Constructs a physically grounded digital twin for zero-shot open-world manipulation. |
| [OmniVTA: Visuo-Tactile World Modeling for Contact-Rich Robotic Manipulation](https://arxiv.org/abs/2603.19201) | 2026 | Large visuo-tactile-action dataset and contact-aware world model. |
| [VTAM: Video-Tactile-Action Models for Complex Physical Interaction Beyond VLAs](https://arxiv.org/abs/2603.23481) | 2026 | Tactile stream for contact-rich physical interaction in action models. |
| [ABot-PhysWorld: Interactive World Foundation Model for Robotic Manipulation with Physics Alignment](https://arxiv.org/abs/2603.23376) | 2026 | 14B diffusion transformer; DPO-based physical alignment for manipulation. |
| [AGWM: Affordance-Grounded World Models for Environments with Compositional Prerequisites](https://arxiv.org/abs/2605.06841) | 2026 | Tracks dynamic action executability through a DAG of prerequisites; good for causal/action consistency. |
| [GaussianDream: A Feed-Forward 3D Gaussian World Model for Robotic Manipulation](https://arxiv.org/abs/2605.20752) | 2026 | Predicts future 3D Gaussians as dense world-model supervision for manipulation policies. |
| [OrbiSim: World Models as Differentiable Physics Engines for Embodied Intelligence](https://arxiv.org/abs/2605.16395) | 2026 | Reframes world models as differentiable physics engines spanning state transitions, visual observations, and RL optimization. |
| [WorldArena 2.0: Extending Embodied World Model Benchmarking on Modality, Functionality and Platform](https://arxiv.org/abs/2605.17912) | 2026 | Embodied benchmark expands to visuotactile, RL-environment, and real/sim platforms. |

### 5.1 Embodied simulation environments and manipulation benchmarks

These are not all world-model papers, but they define the physical environments, task suites, and evaluation assumptions that embodied world models inherit.

| Paper / Environment | Year | Notes |
|---|---:|---|
| [AI2-THOR: An Interactive 3D Environment for Visual AI](https://arxiv.org/abs/1712.05474) | 2017 | Interactive household environment for visual AI and embodied interaction. |
| [RLBench: The Robot Learning Benchmark & Learning Environment](https://arxiv.org/abs/1909.12271) | 2019 | 100 manipulation tasks with demonstrations; common evaluation substrate. |
| [Meta-World: A Benchmark and Evaluation for Multi-Task and Meta Reinforcement Learning](https://arxiv.org/abs/1910.10897) | 2019 | 50 manipulation tasks; multi-task/meta-RL benchmark. |
| [SAPIEN: A SimulAted Part-based Interactive ENvironment](https://arxiv.org/abs/2003.08515) | 2020 | Physics-rich articulated-object simulator; important for part-level physical interaction. |
| [robosuite: A Modular Simulation Framework and Benchmark for Robot Learning](https://arxiv.org/abs/2009.12293) | 2020 | MuJoCo-based modular robot learning framework. |
| [ManiSkill: Generalizable Manipulation Skill Benchmark with Large-Scale Demonstrations](https://arxiv.org/abs/2107.14483) | 2021 | Full-physics manipulation benchmark with diverse 3D assets. |
| [BEHAVIOR: Benchmark for Everyday Household Activities in Virtual, Interactive, and Ecological Environments](https://arxiv.org/abs/2108.03332) | 2021 | Long-horizon household activity benchmark with predicate goal definitions. |
| [Habitat-GS: A High-Fidelity Navigation Simulator with Dynamic Gaussian Splatting](https://arxiv.org/abs/2604.12626) | 2026 | 3DGS-based embodied simulator; bridges neural rendering and embodied evaluation. |

## 6. Physical Reasoning, Learned Simulators, and Classical Foundations

| Paper | Year | Why include |
|---|---:|---|
| [World Models](https://arxiv.org/abs/1803.10122) | 2018 | Canonical neural world-model paper; useful to define the term before visual/foundation-model usage. |
| [Learning Latent Dynamics for Planning from Pixels / PlaNet](https://arxiv.org/abs/1811.04551) | 2018 | Latent dynamics and planning from images; model-based RL lineage. |
| [Dream to Control: Learning Behaviors by Latent Imagination](https://arxiv.org/abs/1912.01603) | 2019 | Dreamer learns behaviors by latent imagination, central to agentic world models. |
| [Mastering Atari with Discrete World Models / DreamerV2](https://arxiv.org/abs/2010.02193) | 2020 | Discrete latent world model for Atari-scale control. |
| [Mastering Diverse Domains through World Models / DreamerV3](https://arxiv.org/abs/2301.04104) | 2023 | General world-model RL baseline across many domains; connects to scalability. |
| [Transformers are Sample-Efficient World Models / IRIS](https://arxiv.org/abs/2209.00588) | 2022 | Transformer world model for sample-efficient Atari. |
| [TD-MPC2: Scalable, Robust World Models for Continuous Control](https://arxiv.org/abs/2310.16828) | 2023 | Scalable implicit world models for continuous control; relevant to robot-control lineage. |
| [Simple, Good, Fast: Self-Supervised World Models Free of Baggage](https://arxiv.org/abs/2506.02612) | 2025 | Recent simplification/ablation of world-model components. |
| [Learning Transient Convective Heat Transfer with Geometry Aware World Models](https://arxiv.org/abs/2601.22086) | 2026 | Boundary case showing video-architecture-derived world models for transient thermal/fluid physics. |
| [A Compositional Object-Based Approach to Learning Physical Dynamics](https://arxiv.org/abs/1612.00341) | 2016 | Neural Physics Engine; object-factorized dynamics. |
| [Interaction Networks for Learning about Objects, Relations and Physics](https://arxiv.org/abs/1612.00222) | 2016 | General-purpose learnable physics engine via object-relation graphs. |
| [IntPhys: A Framework and Benchmark for Visual Intuitive Physics Reasoning](https://arxiv.org/abs/1803.07616) | 2018 | Possible/impossible physical events in videos. |
| [PHYRE: A New Benchmark for Physical Reasoning](https://arxiv.org/abs/1908.05656) | 2019 | 2D physical puzzle benchmark; sample efficiency/generalization. |
| [CLEVRER: CoLlision Events for Video REpresentation and Reasoning](https://arxiv.org/abs/1910.01442) | 2019 | Descriptive/explanatory/predictive/counterfactual physical video reasoning. |
| [CoPhy: Counterfactual Learning of Physical Dynamics](https://arxiv.org/abs/1909.12000) | 2019 | Counterfactual physical reasoning with interventions on initial conditions. |
| [CATER: Compositional Actions and Temporal Reasoning](https://arxiv.org/abs/1910.04744) | 2019 | Synthetic diagnostic dataset for long-horizon object/action temporal reasoning. |
| [Contrastive Learning of Structured World Models](https://arxiv.org/abs/1911.12247) | 2019 | Object-relation structured state embeddings trained contrastively; important object-centric world-model baseline. |
| [Hamiltonian Neural Networks](https://arxiv.org/abs/1906.01563) | 2019 | Conservation-law inductive bias. |
| [Symplectic ODE-Net: Learning Hamiltonian Dynamics with Control](https://arxiv.org/abs/1909.12077) | 2019 | Hamiltonian dynamics with control. |
| [Lagrangian Neural Networks](https://arxiv.org/abs/2003.04630) | 2020 | Energy-conserving dynamics from Lagrangian parameterization. |
| [Physically Native World Models: A Hamiltonian Perspective on Generative World Modeling](https://arxiv.org/abs/2605.00412) | 2026 | Frames visual world models as latent phase-space systems with Hamiltonian-inspired dynamics, control, and dissipation. |
| [LaWM: Least Action World Models for Long-Horizon Physical Consistency from Visual Observations](https://arxiv.org/abs/2605.08279) | 2026 | Uses a learned Lagrangian action functional and latent variational integrator as the transition rule for visual world models. |
| [DreamSAC: Learning Hamiltonian World Models via Symmetry Exploration](https://arxiv.org/abs/2603.07545) | 2026 | Uses Hamiltonian-based curiosity and symmetry exploration to learn invariant physical state from pixels. |
| [Learning to Simulate Complex Physics with Graph Networks](https://arxiv.org/abs/2002.09405) | 2020 | Graph Network-based Simulators for particles/fluids/deformables. |
| [DiffTaichi: Differentiable Programming for Physical Simulation](https://arxiv.org/abs/1910.00935) | 2019 | Differentiable physical simulation compiler; key substrate for simulation-in-the-loop learning. |
| [PlasticineLab: A Soft-Body Manipulation Benchmark with Differentiable Physics](https://arxiv.org/abs/2104.03311) | 2021 | Differentiable soft-body manipulation benchmark; useful for material/deformable physics. |
| [Brax: A Differentiable Physics Engine for Large Scale Rigid Body Simulation](https://arxiv.org/abs/2106.13281) | 2021 | Accelerator-friendly differentiable rigid-body simulation. |
| [Differentiable Implicit Soft-Body Physics](https://arxiv.org/abs/2102.05791) | 2021 | Differentiable implicit integration for soft-body physics; relevant to stable simulator gradients. |
| [Physion: Evaluating Physical Prediction from Vision in Humans and Machines](https://arxiv.org/abs/2106.08261) | 2021 | Rich physical prediction benchmark; establishes object-centric bottleneck. |
| [Kubric: A scalable dataset generator](https://arxiv.org/abs/2203.03570) | 2022 | PyBullet + Blender synthetic data engine with rich annotations; useful for physically controlled visual data. |
| [SlotFormer: Unsupervised Visual Dynamics Simulation with Object-Centric Models](https://arxiv.org/abs/2210.05861) | 2022 | Object-centric video prediction and planning; bridges slots to world modeling. |
| [PACS: A Dataset for Physical Audiovisual CommonSense Reasoning](https://arxiv.org/abs/2203.11130) | 2022 | Multimodal physical commonsense with audio. |
| [Physion++: Evaluating Physical Scene Understanding that Requires Online Inference of Different Physical Properties](https://arxiv.org/abs/2306.15668) | 2023 | Latent physical properties: mass, friction, elasticity, deformability. |
| [Conditional Object-Centric Learning from Video](https://arxiv.org/abs/2111.12594) | 2021 | Slot Attention extension using optical flow and object-location cues; useful for representation section. |
| [GRASP: Language Grounding and Situated Physics Understanding](https://arxiv.org/abs/2311.09048) | 2023 | Unity benchmark for video MLLMs; intuitive physics and grounding. |
| [Video-Driven Graph Network-Based Simulators](https://arxiv.org/abs/2409.15344) | 2024 | Infers physical properties from video to condition GNS. |
| [Learning Physical Dynamics for Object-centric Visual Prediction](https://arxiv.org/abs/2403.10079) | 2024 | Object-centric physical visual prediction. |
| [Rethinking Image-to-Video Adaptation: An Object-centric Perspective](https://arxiv.org/abs/2407.06871) | 2024 | Object-centric temporal reasoning via slot tokens; relevant for object/world decomposition. |
| [PhysGame: Uncovering Physical Commonsense Violations in Gameplay Videos](https://arxiv.org/abs/2412.01800) | 2024 | Physical commonsense benchmark for video LLMs using gameplay glitches. |
| [IntPhys 2: Benchmarking Intuitive Physics Understanding in Complex Synthetic Environments](https://arxiv.org/abs/2506.09849) | 2025 | Updated intuitive physics video benchmark. |
| [Soft Geometric Inductive Bias for Object Centric Dynamics](https://arxiv.org/abs/2512.15493) | 2025 | Geometric algebra as soft dynamics prior. |
| [Latent Particle World Models: Self-supervised Object-centric Stochastic Dynamics Modeling](https://arxiv.org/abs/2603.04553) | 2026 | Discovers particles/objects from video and models stochastic dynamics; relevant to object-particle bridge. |
| [HCLSM: Hierarchical Causal Latent State Machines for Object-Centric World Modeling](https://arxiv.org/abs/2603.29090) | 2026 | Object-centric decomposition plus hierarchical dynamics and causal graphs; include cautiously as recent preprint. |

## 7. General Video Generation Backbones to Contrast Against

These papers are not necessarily "physically grounded" methods. They are the visual generation substrate that motivates the survey's central critique: visual fidelity and temporal smoothness do not imply physical validity.

| Paper / System | Year | Why include |
|---|---:|---|
| [CogVideo: Large-scale Pretraining for Text-to-Video Generation via Transformers](https://arxiv.org/abs/2205.15868) | 2022 | Early open large-scale text-to-video transformer. |
| [Make-A-Video: Text-to-Video Generation without Text-Video Data](https://arxiv.org/abs/2209.14792) | 2022 | Transfers T2I knowledge and learns motion from unsupervised video. |
| [Imagen Video: High Definition Video Generation with Diffusion Models](https://arxiv.org/abs/2210.02303) | 2022 | Cascaded diffusion T2V system; claims 3D/world knowledge. |
| [Phenaki: Variable Length Video Generation From Open Domain Textual Description](https://arxiv.org/abs/2210.02399) | 2022 | Variable-length prompt-conditioned video; long-video consistency precursor. |
| [AnimateDiff: Animate Your Personalized Text-to-Image Diffusion Models](https://arxiv.org/abs/2307.04725) | 2023 | Motion module over T2I models; useful contrast for motion-prior vs physical-dynamics distinction. |
| [Stable Video Diffusion: Scaling Latent Video Diffusion Models to Large Datasets](https://arxiv.org/abs/2311.15127) | 2023 | Large-scale video latent diffusion; baseline family for many downstream works. |
| [VideoPoet: A Large Language Model for Zero-Shot Video Generation](https://arxiv.org/abs/2312.14125) | 2023 | Autoregressive multimodal video generation with audio/text/images. |
| [Latte: Latent Diffusion Transformer for Video Generation](https://arxiv.org/abs/2401.03048) | 2024 | DiT-style latent video generation baseline. |
| [Lumiere: A Space-Time Diffusion Model for Video Generation](https://arxiv.org/abs/2401.12945) | 2024 | Full temporal span generation; temporal coherence baseline. |
| [MagicTime: Time-lapse Video Generation Models as Metamorphic Simulators](https://arxiv.org/abs/2404.05014) | 2024 | Time-lapse/metamorphic generation; explicitly argues for real-world physical change. |
| [CogVideoX: Text-to-Video Diffusion Models with An Expert Transformer](https://arxiv.org/abs/2408.06072) | 2024 | Open strong T2V DiT family; often appears in benchmark comparisons. |
| [Open-Sora: Democratizing Efficient Video Production for All](https://arxiv.org/abs/2412.20404) | 2024 | Open video generation stack; useful for reproducible baseline discussion. |
| [SANA-WM](https://arxiv.org/abs/2605.15178) | 2026 | Efficient minute-scale world modeling; belongs to long-horizon scalable video world models. |

## 8. Evaluation Benchmarks for Physical / World Consistency

| Benchmark / Paper | Year | Evaluation focus |
|---|---:|---|
| [FETV: Fine-Grained Evaluation of Open-Domain Text-to-Video Generation](https://arxiv.org/abs/2311.01813) | 2023 | General T2V evaluation; temporal-aware but not physical-law-specific. |
| [EvalCrafter: Benchmarking and Evaluating Large Video Generation Models](https://arxiv.org/abs/2310.11440) | 2023 | General visual/content/motion/text alignment evaluation. |
| [VBench: Comprehensive Benchmark Suite for Video Generative Models](https://arxiv.org/abs/2311.17982) | 2023 | 16 dimensions including motion smoothness, flicker, spatial relationship. |
| [VideoPhy](https://arxiv.org/abs/2406.03520) | 2024 | Physical commonsense in text-to-video generation. |
| [T2VScore: Towards A Better Metric for Text-to-Video Generation](https://arxiv.org/abs/2401.07781) | 2024 | Better general T2V metric; useful contrast to law-grounded metrics. |
| [ChronoMagic-Bench](https://arxiv.org/abs/2406.18522) | 2024 | Metamorphic/time-lapse evaluation with physics/biology/chemistry categories. |
| [DEVIL: Evaluation of Text-to-Video Generation Models from a Dynamics Perspective](https://arxiv.org/abs/2407.01094) | 2024 | Dynamics range/controllability/quality; bridge from generic temporal metrics to physical dynamics. |
| [PhyGenBench: Towards World Simulator: Crafting Physical Commonsense-Based Benchmark for Video Generation](https://arxiv.org/abs/2410.05363) | 2024 | 160 prompts across 27 physical laws with hierarchical VLM/LLM evaluation. |
| [WorldSimBench](https://arxiv.org/abs/2410.18072) | 2024 | World simulators; explicit perceptual + implicit manipulative evaluation. |
| [VBench++: Comprehensive and Versatile Benchmark Suite for Video Generative Models](https://arxiv.org/abs/2411.13503) | 2024 | General benchmark extension; trustworthiness and image-to-video support. |
| [Neuro-Symbolic Evaluation of Text-to-Video Models using Formal Verification](https://arxiv.org/abs/2411.16718) | 2024 | Converts prompts to temporal logic and videos to automata; strong method for formal temporal/alignment evaluation. |
| [Physics-IQ](https://arxiv.org/abs/2501.09038) | 2025 | Physical principles: fluids, optics, solid mechanics, magnetism, thermodynamics. |
| [PhysBench: Benchmarking and Enhancing Vision-Language Models for Physical World Understanding](https://arxiv.org/abs/2501.16411) | 2025 | VLM physical-world understanding; important because VLM judges are often used in video/world-model evaluation. |
| [PhyCoBench: A Physical Coherence Benchmark for Evaluating Video Generation Models via Optical Flow-guided Frame Prediction](https://arxiv.org/abs/2502.05503) | 2025 | Physical coherence benchmark with optical-flow-guided frame prediction evaluator. |
| [Impossible Videos / IPV-Bench](https://arxiv.org/abs/2503.14378) | 2025 | Impossible and anti-reality video generation/understanding across physical, biological, geographical, and social laws. |
| [VBench-2.0: Advancing Video Generation Benchmark Suite for Intrinsic Faithfulness](https://arxiv.org/abs/2503.21755) | 2025 | Adds intrinsic faithfulness dimensions including physics and commonsense. |
| [We'll Fix it in Post: Improving Text-to-Video Generation with Neuro-Symbolic Feedback](https://arxiv.org/abs/2504.17180) | 2025 | Uses neuro-symbolic feedback for zero-training video refinement; relevant to inference-time correction. |
| [WorldScore: A Unified Evaluation Benchmark for World Generation](https://arxiv.org/abs/2504.00983) | 2025 | Unified world-generation benchmark across 3D/4D scene generation and video models; evaluates controllability, quality, and dynamics. |
| [WorldModelBench](https://arxiv.org/abs/2502.20694) | 2025 | Instruction-following + physics-adherence for video generation as world models. |
| [VideoPhy-2](https://arxiv.org/abs/2503.06800) | 2025 | Action-centric physical commonsense extension; useful for generated-video physics and NEWTON-style evaluation. |
| [T2VPhysBench](https://arxiv.org/abs/2505.00337) | 2025 | First-principles physical consistency in text-to-video; 12 physical laws. |
| [PhyWorldBench: A Comprehensive Evaluation of Physical Realism in Text-to-Video Models](https://arxiv.org/abs/2507.13428) | 2025 | Physical realism evaluation over fundamental, composite, and anti-physics scenarios. |
| [World Consistency Score](https://arxiv.org/abs/2508.00144) | 2025 | Object permanence, relation stability, causal compliance, flicker penalty. |
| [WorldBench: Disambiguating Physics for Diagnostic Evaluation of World Models](https://arxiv.org/abs/2601.21282) | 2026 | Concept-specific disentangled physical evaluation. |
| [WorldMark](https://arxiv.org/abs/2604.21686) | 2026 | Unified benchmark suite for interactive video world models. |
| [iWorld-Bench](https://arxiv.org/abs/2605.03941) | 2026 | Interactive world models with unified action generation framework. |
| [PhyGround](https://arxiv.org/abs/2605.10806) | 2026 | Criteria-grounded per-law physical reasoning; 13 physical laws and PhyJudge-9B. |
| [WorldArena 2.0](https://arxiv.org/abs/2605.17912) | 2026 | Embodied world-model evaluation across modality/function/platform. |
| [WorldLens](https://arxiv.org/abs/2512.10958) | 2025 | Driving world models: geometry, physics, behavior, human preference. |
| [AV-Phys Bench](https://arxiv.org/abs/2605.07061) | 2026 | Audio-video physical consistency. |
| [T2VWorldBench: Evaluating World Knowledge in Text-to-Video Generation](https://openaccess.thecvf.com/content/WACV2026/papers/Chen_T2VWorldBench_A_Benchmark_for_Evaluating_World_Knowledge_in_Text-to-Video_Generation_WACV_2026_paper.pdf) | 2026 | World-knowledge evaluation for T2V; include as bridge to physical commonsense. |
| [WoWBench / WoW: Towards a World omniscient World model Through Embodied Interaction](https://arxiv.org/abs/2509.22642) | 2025 | Physical consistency and causal reasoning from robot interaction trajectories. |
| [DeepPhy: Benchmarking Agentic VLMs on Physical Reasoning](https://arxiv.org/abs/2506.20332) | 2025 | Agentic VLM physical reasoning; relevant to embodied judge/planner reliability. |
| [PhysUniBench: A Multi-Modal Physics Reasoning Benchmark at Undergraduate Level](https://arxiv.org/abs/2506.17667) | 2025 | Scientific physics reasoning benchmark; useful boundary case, not visual world-model-specific. |
| [QuantiPhy: A Quantitative Benchmark Evaluating Physical Reasoning Abilities of Vision-Language Models](https://arxiv.org/abs/2512.19526) | 2025 | Quantitative kinematics in videos: size, velocity, acceleration; strong evidence against purely verbal plausibility. |
| [PDI-Bench: Quantitative Video World Model Evaluation for Geometric-Consistency](https://arxiv.org/abs/2605.15185) | 2026 | Quantitative projective-geometry residuals for generated videos; adds measurable geometry/scale consistency. |
| [MIND: Benchmarking Memory Consistency and Action Control in World Models](https://arxiv.org/abs/2602.08025) | 2026 | Open-domain closed-loop benchmark for memory consistency and action control; exposes long-horizon interactive drift. |
| [Physion-Eval: Evaluating Physical Realism in Generated Video via Human Reasoning](https://arxiv.org/abs/2603.19607) | 2026 | Expert human reasoning traces and localized physical glitches for generated videos. |
| [PhysInOne](https://arxiv.org/abs/2604.09415) | 2026 | Dataset + benchmark suite across many visual physics phenomena; useful for training and diagnostic physical reasoning. |
| [PhysBrain 1.0 Technical Report](https://arxiv.org/abs/2605.15298) | 2026 | Egocentric physical commonsense for VLA transfer; recent model-side attempt to inject physical reasoning. |

## 9. Draft Meta-Taxonomy for the Survey

### 9.1 By physical consistency level

1. Appearance continuity: no flicker, identity drift, texture collapse.
2. Temporal consistency: coherent evolution across frames and long horizons.
3. Geometric consistency: scale, camera motion, 3D structure, occlusion, view revisits.
4. Kinematic consistency: velocity, acceleration, trajectory smoothness.
5. Dynamic consistency: force, gravity, collision, contact, friction, momentum.
6. Material consistency: rigidity, elasticity, plasticity, granular/fluid behavior.
7. Conservation constraints: mass, volume, energy/momentum where applicable.
8. Causal/action consistency: actions produce physically plausible consequences.
9. Counterfactual consistency: plausible outcomes under changed initial/action conditions.
10. Interactive stability: no compounding drift under closed-loop action.

### 9.2 By where physics enters the pipeline

1. Data: simulator-generated data, physically curated real data, synthetic causal primitives.
2. Representation: objects, particles, 3DGS, occupancy, point trajectories, 4D correspondences.
3. Dynamics module: learned ODE/Hamiltonian/Lagrangian/GNS/Neural Newtonian dynamics.
4. Objective: physics losses, verifiable rewards, preference optimization, RL/DPO.
5. Inference: simulator-in-the-loop, test-time optimization, guided denoising.
6. Evaluation: law-specific benchmarks, VLM judges, human annotation, task success.

### 9.3 By application domain

1. General video generation as world simulation.
2. Interactive game/world generation.
3. 3D/4D reconstruction and dynamic scene simulation.
4. Autonomous driving and multi-agent traffic worlds.
5. Robotic manipulation and contact-rich embodied world models.
6. Multimodal physical grounding: tactile/audio/vision.

## 10. Priority Reading Plan

### 10.1 Must-read core set

1. Survey baselines: Physics-Informed CV; Physics Cognition in Video Generation; World Models for Embodied AI; Autonomous Driving World Model survey; 3D/4D World Modeling survey.
2. Concept anchors: World Models; PlaNet; Dreamer; Sora report; Genie; Cosmos.
3. Local seed papers: PhysCtrl; NewtonGen; PhysChoreo; ProPhy; Goal Force; PhysRVG; Mirage2Matter; RealWonder; PISVG.
4. 3D/physics simulation: PhysGaussian; ContactGaussian-WM; Neural Gaussian Force Fields; Physion/Physion++; GNS.
5. Evaluation spine: VideoPhy; Physics-IQ; T2VPhysBench; WorldModelBench; WorldBench; PhyGround; WorldMark; WorldLens.

### 10.2 Optional but useful support set

1. General video generators: CogVideo, Make-A-Video, Imagen Video, Phenaki, Stable Video Diffusion, VideoPoet, Lumiere, CogVideoX, Open-Sora.
2. General video benchmarks: VBench, VBench++, EvalCrafter, FETV, DEVIL, ChronoMagic-Bench.
3. Driving and embodied examples: DriveDreamer, Vista, Drive-WM, GAIA-2, GenieDrive, PhyGenesis, RoboScape, MIND-V, ABot-PhysWorld, Visuo-Tactile World Models.
4. Interaction/game worlds: Yume, Hunyuan-GameCraft, Matrix-Game, WorldCam, StableWorld, Infinite-World.

## 11. Immediate Writing Strategy

The paper should not claim to be the first world-model survey. The stronger and more defensible claim is:

> Existing surveys organize the field by architecture, domain, or modality. This survey organizes world models by **physical validity**: what physical regularities they preserve, where physical priors enter the modeling pipeline, and how such regularities are evaluated.

The most important deliverable for TPAMI should be a **Benchmark-Law Matrix**:

| Law / property | VideoPhy | Physics-IQ | T2VPhysBench | WorldModelBench | WorldBench | PhyGround | WorldMark | WorldLens |
|---|---|---|---|---|---|---|---|---|
| Gravity | yes | yes | yes | partial | yes | yes | limited | driving-specific |
| Collision/contact | yes | yes | yes | yes | yes | yes | interactive | traffic/contact |
| Object permanence | partial | partial | partial | yes | yes | yes | yes | yes |
| Friction/material | partial | yes | yes | partial | yes | yes | limited | road/vehicle |
| Fluid/optics/thermo | partial | yes | partial | limited | yes | yes | no | no |
| Action causality | limited | no | counterfactual | partial | partial | partial | yes | yes |
| Long-horizon stability | no | no | no | partial | partial | partial | yes | yes |

This matrix is the clearest way to turn the paper from a literature list into a survey contribution.


        ## Contributing

        Contributions are welcome. Please add papers with a stable URL, year, and a one-sentence reason why the work matters for physically consistent world models.
