from __future__ import annotations

import csv
import html
from pathlib import Path


ROOT = Path(__file__).resolve().parent


def latex_escape(value: object) -> str:
    text = str(value)
    replacements = {
        "\\": r"\textbackslash{}",
        "&": r"\&",
        "%": r"\%",
        "$": r"\$",
        "#": r"\#",
        "_": r"\_",
        "{": r"\{",
        "}": r"\}",
        "~": r"\textasciitilde{}",
        "^": r"\textasciicircum{}",
    }
    return "".join(replacements.get(ch, ch) for ch in text)


def svg_escape(value: object) -> str:
    return html.escape(str(value), quote=False)


def normalize_entry_point(value: str) -> str:
    normalized = value.strip().lower()
    labels = {
        "data": "Data",
        "representation": "Representation",
        "dynamics": "Dynamics",
        "objective": "Objective",
        "control": "Control",
        "inference": "Inference",
        "evaluation": "Evaluation",
    }
    return labels.get(normalized, normalized.title())


def read_csv(name: str) -> list[dict[str, str]]:
    with (ROOT / name).open(newline="") as handle:
        return list(csv.DictReader(handle))


def svg_doc(width: int, height: int, body: list[str]) -> str:
    return "\n".join(
        [
            f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}">',
            "<defs>",
            '<marker id="arrow" markerWidth="10" markerHeight="10" refX="8" refY="3" orient="auto" markerUnits="strokeWidth">',
            '<path d="M0,0 L0,6 L9,3 z" fill="#334155"/>',
            "</marker>",
            '<style>text{font-family:Arial, sans-serif}.title{font-size:22px;font-weight:700;fill:#111827}.subtitle{font-size:12px;fill:#4b5563}.label{font-size:13px;font-weight:700;fill:#111827}.small{font-size:11px;fill:#334155}.tiny{font-size:10px;fill:#475569}</style>',
            "</defs>",
            '<rect width="100%" height="100%" fill="#ffffff"/>',
            *body,
            "</svg>",
        ]
    ) + "\n"


def write_svg(name: str, width: int, height: int, body: list[str]) -> None:
    (ROOT / name).write_text(svg_doc(width, height, body))


def text_lines(x: int, y: int, lines: list[str], cls: str = "small", step: int = 15, anchor: str = "start") -> list[str]:
    return [
        f'<text x="{x}" y="{y + i * step}" class="{cls}" text-anchor="{anchor}">{svg_escape(line)}</text>'
        for i, line in enumerate(lines)
    ]


def box(x: int, y: int, w: int, h: int, fill: str, stroke: str = "#cbd5e1", radius: int = 10) -> str:
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{radius}" fill="{fill}" stroke="{stroke}" stroke-width="1.2"/>'


def arrow(x1: int, y1: int, x2: int, y2: int, color: str = "#334155", dashed: bool = False) -> str:
    dash = ' stroke-dasharray="5 4"' if dashed else ""
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{color}" stroke-width="1.6"{dash} marker-end="url(#arrow)"/>'


def write_lineage_figure() -> None:
    body: list[str] = [
        '<text x="28" y="36" class="title">From Visual Realism to Physical Validity</text>',
        '<text x="28" y="58" class="subtitle">Different world-model lineages converge on the same requirement: physically valid futures under intervention.</text>',
    ]
    items = [
        (40, 105, "Model-based RL", ["Latent imagination", "Planning from pixels", "Task dynamics"], "#e0f2fe"),
        (255, 105, "Neural simulators", ["Objects, particles", "Graph dynamics", "Differentiable physics"], "#dcfce7"),
        (470, 105, "Video generators", ["Large visual priors", "Long video synthesis", "Implicit dynamics"], "#fef3c7"),
        (685, 105, "Interactive worlds", ["Action-conditioned", "Memory and control", "Closed-loop drift"], "#fae8ff"),
        (900, 105, "Embodied systems", ["Robotics, driving", "Safety and utility", "Interventions"], "#ffe4e6"),
    ]
    for x, y, title, notes, fill in items:
        body.append(box(x, y, 165, 120, fill))
        body.append(f'<text x="{x + 16}" y="{y + 28}" class="label">{svg_escape(title)}</text>')
        body.extend(text_lines(x + 16, y + 52, notes))
    for x in [205, 420, 635, 850]:
        body.append(arrow(x, 165, x + 45, 165))
    body.append(box(305, 295, 470, 104, "#eef2ff", "#818cf8", 14))
    body.append('<text x="540" y="326" class="label" text-anchor="middle">Physically Consistent World Models</text>')
    body.extend(
        text_lines(
            540,
            352,
            ["visual realism + geometric state + dynamics + action causality + counterfactual validity"],
            "small",
            anchor="middle",
        )
    )
    for x in [122, 337, 552, 767, 982]:
        body.append(arrow(x, 228, 540, 292, "#64748b", True))
    write_svg("fig1_lineage_convergence_v0.svg", 1110, 430, body)


def write_layers_figure() -> None:
    body: list[str] = [
        '<text x="28" y="36" class="title">Layered Physical Consistency</text>',
        '<text x="28" y="58" class="subtitle">Lower layers are necessary but insufficient; higher layers become critical for action and closed-loop use.</text>',
    ]
    layers = [
        ("Closed-loop stability", "Survives repeated interaction", "#7c3aed"),
        ("Counterfactual validity", "Correct futures under changed mass, force, material, or obstacle", "#2563eb"),
        ("Action causality", "Actions produce plausible consequences", "#0891b2"),
        ("Conservation constraints", "Mass, volume, momentum, energy when applicable", "#059669"),
        ("Material behavior", "Rigid, elastic, plastic, granular, fluid, cloth", "#65a30d"),
        ("Dynamic consistency", "Gravity, force, contact, collision, friction", "#ca8a04"),
        ("Kinematic consistency", "Velocity, acceleration, smooth trajectories", "#ea580c"),
        ("Geometric consistency", "Depth, scale, support, occlusion, camera motion", "#dc2626"),
        ("Temporal coherence", "No jitter, discontinuity, or looping artifacts", "#be123c"),
        ("Appearance continuity", "Identity, texture, count, and shape persistence", "#475569"),
    ]
    y = 88
    for idx, (name, note, color) in enumerate(layers):
        x = 72 + idx * 18
        w = 790 - idx * 36
        body.append(f'<rect x="{x}" y="{y + idx * 38}" width="{w}" height="31" rx="8" fill="{color}" opacity="0.13" stroke="{color}"/>')
        body.append(f'<text x="{x + 18}" y="{y + idx * 38 + 21}" class="label">{svg_escape(name)}</text>')
        body.append(f'<text x="{x + 230}" y="{y + idx * 38 + 21}" class="small">{svg_escape(note)}</text>')
    body.append('<text x="900" y="140" class="label">Key reading</text>')
    body.extend(
        text_lines(
            900,
            170,
            [
                "Visual quality lives near the bottom.",
                "Planning and control require the top.",
                "A benchmark should state which layers",
                "it actually measures.",
            ],
        )
    )
    write_svg("fig2_physical_consistency_layers_v0.svg", 1120, 510, body)


def write_pipeline_figure() -> None:
    body: list[str] = [
        '<text x="28" y="36" class="title">Where Physics Enters a World-Model Pipeline</text>',
        '<text x="28" y="58" class="subtitle">The strongest systems will likely combine several entry points rather than choosing only one.</text>',
    ]
    nodes = [
        (40, 128, "Data", ["simulators", "real videos", "interaction logs"], "#dbeafe"),
        (205, 128, "Representation", ["objects", "particles", "3DGS", "sim states"], "#dcfce7"),
        (390, 128, "Dynamics", ["ODEs", "force fields", "differentiable physics"], "#fef3c7"),
        (575, 128, "Generation", ["video", "4D rollout", "action future"], "#fae8ff"),
        (760, 128, "Inference", ["sim-in-loop", "TTO", "agentic repair"], "#ffe4e6"),
        (945, 128, "Evaluation", ["law tests", "closed loop", "quant probes"], "#e0e7ff"),
    ]
    for x, y, title, notes, fill in nodes:
        body.append(box(x, y, 140, 122, fill))
        body.append(f'<text x="{x + 70}" y="{y + 29}" class="label" text-anchor="middle">{svg_escape(title)}</text>')
        body.extend(text_lines(x + 16, y + 57, notes, "small", 17))
    for x in [180, 365, 550, 735, 920]:
        body.append(arrow(x, 190, x + 25, 190))
    body.append(box(320, 315, 520, 80, "#f8fafc", "#94a3b8", 14))
    body.append('<text x="580" y="344" class="label" text-anchor="middle">Objectives connect across the pipeline</text>')
    body.extend(text_lines(580, 369, ["losses, rewards, RL, DPO, preferences, formal constraints"], "small", anchor="middle"))
    body.append(arrow(580, 315, 460, 252, "#64748b", True))
    body.append(arrow(580, 315, 650, 252, "#64748b", True))
    body.append(arrow(840, 190, 600, 315, "#64748b", True))
    write_svg("fig3_physics_entry_pipeline_v0.svg", 1130, 430, body)


def write_representation_spectrum() -> None:
    body: list[str] = [
        '<text x="28" y="36" class="title">Representation Spectrum for Physical World Models</text>',
        '<text x="28" y="58" class="subtitle">The core tradeoff is visual scale versus physical auditability. Hybrid representations try to keep both.</text>',
    ]
    xs = [60, 225, 390, 555, 720, 885]
    labels = [
        ("Pixels", "high visual coverage"),
        ("Latent tokens", "scalable but entangled"),
        ("Objects / slots", "identity and relations"),
        ("Particles / fields", "fluids, cloth, granular"),
        ("3D / 4D Gaussians", "renderable state"),
        ("Simulator states", "poses, contacts, materials"),
    ]
    colors = ["#fee2e2", "#ffedd5", "#fef3c7", "#dcfce7", "#dbeafe", "#ede9fe"]
    for i, (x, (title, note)) in enumerate(zip(xs, labels)):
        body.append(f'<circle cx="{x + 55}" cy="178" r="55" fill="{colors[i]}" stroke="#94a3b8"/>')
        body.append(f'<text x="{x + 55}" y="174" class="label" text-anchor="middle">{svg_escape(title)}</text>')
        body.append(f'<text x="{x + 55}" y="195" class="tiny" text-anchor="middle">{svg_escape(note)}</text>')
        if i < len(xs) - 1:
            body.append(arrow(x + 112, 178, xs[i + 1] - 5, 178))
    body.append('<line x1="115" y1="286" x2="940" y2="286" stroke="#94a3b8" stroke-width="2"/>')
    body.append(arrow(120, 286, 112, 286, "#94a3b8"))
    body.append(arrow(940, 286, 1000, 286, "#94a3b8"))
    body.append('<text x="115" y="318" class="label" text-anchor="middle">visual fidelity and data scale</text>')
    body.append('<text x="950" y="318" class="label" text-anchor="middle">physical interpretability and control</text>')
    body.append(box(330, 355, 430, 60, "#f8fafc", "#94a3b8", 14))
    body.append('<text x="545" y="381" class="label" text-anchor="middle">Survey thesis</text>')
    body.append('<text x="545" y="403" class="small" text-anchor="middle">physical world models need renderable, learnable, and simulatable state</text>')
    write_svg("fig4_representation_spectrum_v0.svg", 1080, 450, body)


def write_method_design_space(method_rows: list[dict[str, str]]) -> None:
    counts: dict[str, int] = {}
    for row in method_rows:
        for part in row["Physics entry point"].replace("+", "/").split("/"):
            key = normalize_entry_point(part)
            if key:
                counts[key] = counts.get(key, 0) + 1
    ordered = ["Representation", "Dynamics", "Objective", "Control", "Inference", "Data", "Evaluation"]
    max_count = max(counts.values()) if counts else 1
    body: list[str] = [
        '<text x="28" y="36" class="title">Method Design Space: How Physics Is Injected</text>',
        '<text x="28" y="58" class="subtitle">Counts come from the editable method taxonomy; bars are not rankings, but show where current work is concentrated.</text>',
    ]
    x0, y0 = 70, 105
    for idx, key in enumerate(ordered):
        value = counts.get(key, 0)
        w = int(460 * value / max_count)
        y = y0 + idx * 42
        body.append(f'<text x="{x0}" y="{y + 19}" class="label">{key}</text>')
        body.append(f'<rect x="{x0 + 145}" y="{y}" width="470" height="24" rx="6" fill="#f1f5f9" stroke="#cbd5e1"/>')
        body.append(f'<rect x="{x0 + 145}" y="{y}" width="{w}" height="24" rx="6" fill="#2563eb" opacity="0.74"/>')
        body.append(f'<text x="{x0 + 630}" y="{y + 18}" class="small">{value}</text>')
    body.append(box(720, 110, 330, 250, "#f8fafc", "#94a3b8", 14))
    body.append('<text x="885" y="140" class="label" text-anchor="middle">Three questions for every method</text>')
    body.extend(
        text_lines(
            750,
            175,
            [
                "1. Where is physical state represented?",
                "   language, latent, object, field, simulator",
                "2. When is physics enforced?",
                "   before, during, after, or only evaluation",
                "3. How falsifiable is the claim?",
                "   quantitative, simulator, human, VLM, task",
            ],
            "small",
            18,
        )
    )
    write_svg("fig7_method_design_space_v0.svg", 1100, 430, body)


def write_failure_modes_grid() -> None:
    body: list[str] = [
        '<text x="28" y="36" class="title">Failure Modes of Physically Inconsistent World Models</text>',
        '<text x="28" y="58" class="subtitle">A taxonomy of what can go wrong even when generated frames look visually plausible.</text>',
    ]
    failures = [
        ("Appearance", "identity, texture, count drift"),
        ("Geometry", "scale, depth, support, occlusion"),
        ("Kinematics", "teleportation, impossible acceleration"),
        ("Dynamics", "gravity, collision, friction errors"),
        ("Material", "liquid as solid, cloth as metal"),
        ("Action", "intervention ignored or wrong effect"),
        ("Counterfactual", "changed conditions do not matter"),
        ("Closed loop", "state collapse under repeated use"),
    ]
    colors = ["#fee2e2", "#ffedd5", "#fef3c7", "#dcfce7", "#dbeafe", "#ede9fe", "#fae8ff", "#e2e8f0"]
    for idx, (title, note) in enumerate(failures):
        row, col = divmod(idx, 4)
        x = 55 + col * 260
        y = 105 + row * 140
        body.append(box(x, y, 220, 95, colors[idx], "#cbd5e1", 12))
        body.append(f'<text x="{x + 110}" y="{y + 31}" class="label" text-anchor="middle">{svg_escape(title)} failure</text>')
        body.append(f'<text x="{x + 110}" y="{y + 58}" class="small" text-anchor="middle">{svg_escape(note)}</text>')
        body.append(f'<circle cx="{x + 30}" cy="{y + 70}" r="9" fill="#ef4444" opacity="0.75"/>')
        body.append(f'<line x1="{x + 22}" y1="{y + 62}" x2="{x + 38}" y2="{y + 78}" stroke="#ffffff" stroke-width="2"/>')
        body.append(f'<line x1="{x + 38}" y1="{y + 62}" x2="{x + 22}" y2="{y + 78}" stroke="#ffffff" stroke-width="2"/>')
    write_svg("fig6_failure_modes_grid_v0.svg", 1120, 410, body)


def write_evaluation_loop() -> None:
    body: list[str] = [
        '<text x="28" y="36" class="title">Evaluation Loop for Physical World Models</text>',
        '<text x="28" y="58" class="subtitle">Physical evaluation should diagnose properties, observables, judges, and interventions instead of reporting one aggregate score.</text>',
    ]
    nodes = [
        (80, 130, "Property set", ["gravity", "contact", "material", "causality"], "#dbeafe"),
        (330, 130, "Observable proxy", ["tracks", "depth", "state", "tactile"], "#dcfce7"),
        (580, 130, "Judge type", ["metric", "simulator", "human", "VLM"], "#fef3c7"),
        (830, 130, "Intervention", ["action", "force", "mass", "obstacle"], "#fae8ff"),
        (455, 300, "Failure slices", ["short vs long horizon", "rigid vs deformable", "in-distribution vs counterfactual"], "#ffe4e6"),
    ]
    for x, y, title, notes, fill in nodes:
        body.append(box(x, y, 170, 100, fill))
        body.append(f'<text x="{x + 85}" y="{y + 28}" class="label" text-anchor="middle">{svg_escape(title)}</text>')
        body.extend(text_lines(x + 20, y + 54, notes, "small", 15))
    body.append(arrow(250, 180, 330, 180))
    body.append(arrow(500, 180, 580, 180))
    body.append(arrow(750, 180, 830, 180))
    body.append(arrow(915, 230, 615, 300, "#64748b", True))
    body.append(arrow(455, 350, 160, 230, "#64748b", True))
    body.append(box(265, 420, 610, 55, "#f8fafc", "#94a3b8", 14))
    body.append('<text x="570" y="452" class="label" text-anchor="middle">Report property coverage, horizon, judge calibration, and failure modes</text>')
    write_svg("fig8_evaluation_loop_v0.svg", 1100, 510, body)


def write_summary_takeaways() -> None:
    body: list[str] = [
        '<text x="28" y="36" class="title">Survey-Level Takeaways</text>',
        '<text x="28" y="58" class="subtitle">A compact summary slide for the paper narrative.</text>',
    ]
    takeaways = [
        ("1", "Visual realism is not physical validity", "High-quality frames can still violate force, contact, material, or causality."),
        ("2", "State matters", "Physics needs objects, geometry, particles, fields, Gaussians, or simulator variables."),
        ("3", "Evaluation must be law-specific", "Benchmarks should map to explicit physical properties and observables."),
        ("4", "Intervention is the harder test", "Robotics, driving, and interactive worlds reveal errors hidden in passive videos."),
        ("5", "The future is hybrid", "Foundation visual priors need falsifiable physical state and simulator-aware correction."),
    ]
    for idx, (num, title, note) in enumerate(takeaways):
        y = 95 + idx * 72
        body.append(f'<circle cx="70" cy="{y + 18}" r="20" fill="#2563eb" opacity="0.82"/>')
        body.append(f'<text x="70" y="{y + 24}" font-family="Arial, sans-serif" font-size="16" font-weight="700" fill="#ffffff" text-anchor="middle">{num}</text>')
        body.append(f'<text x="110" y="{y + 13}" class="label">{svg_escape(title)}</text>')
        body.append(f'<text x="110" y="{y + 36}" class="small">{svg_escape(note)}</text>')
    write_svg("fig9_survey_takeaways_v0.svg", 930, 500, body)


def write_representative_method_map() -> None:
    body: list[str] = [
        '<text x="28" y="36" class="title">Representative Papers by Physical-Grounding Strategy</text>',
        '<text x="28" y="58" class="subtitle">A reading map for turning a broad paper pool into a survey narrative.</text>',
    ]
    groups = [
        (
            45,
            105,
            "Implicit physical alignment",
            "#e0f2fe",
            [
                "PhyCo / PhyMotion",
                "ProPhy / PhysBench",
                "VLM or reward-based correction",
                "strong coverage, weak guarantees",
            ],
        ),
        (
            330,
            105,
            "Explicit physical control",
            "#dcfce7",
            [
                "NewtonGen / PhysCtrl",
                "PISVG / RealWonder",
                "force, mass, action, trajectory",
                "control depends on state fidelity",
            ],
        ),
        (
            615,
            105,
            "Structured physical state",
            "#fef3c7",
            [
                "ContactGaussian / DynamicVerse",
                "Mirage2Matter / PhysGen-Robot",
                "particles, Gaussians, simulator vars",
                "auditable but harder to scale",
            ],
        ),
        (
            900,
            105,
            "Interactive world models",
            "#fae8ff",
            [
                "Genie / WorldCam / StableWorld",
                "DriveDreamer / GAIA-2 / VISTA",
                "actions reveal hidden inconsistency",
                "closed-loop drift is the stress test",
            ],
        ),
    ]
    for x, y, title, fill, notes in groups:
        body.append(box(x, y, 230, 188, fill, "#cbd5e1", 12))
        body.append(f'<text x="{x + 115}" y="{y + 30}" class="label" text-anchor="middle">{svg_escape(title)}</text>')
        body.extend(text_lines(x + 22, y + 65, notes, "small", 22))
    for x in [275, 560, 845]:
        body.append(arrow(x, 198, x + 55, 198))
    body.append(box(260, 350, 700, 82, "#f8fafc", "#94a3b8", 14))
    body.append('<text x="610" y="380" class="label" text-anchor="middle">How to read the literature</text>')
    body.append('<text x="610" y="406" class="small" text-anchor="middle">Methods differ less by architecture name than by state, enforcement time, and falsifiable physical claim.</text>')
    write_svg("fig10_representative_method_map_v0.svg", 1180, 470, body)


def write_research_roadmap() -> None:
    body: list[str] = [
        '<text x="28" y="36" class="title">Roadmap: From Plausible Videos to Actionable Physical Simulators</text>',
        '<text x="28" y="58" class="subtitle">A research agenda organized around what must become measurable, controllable, and stable.</text>',
    ]
    milestones = [
        ("Physical data", "video + depth + tactile + action + simulator state"),
        ("Physical state", "objects, contacts, materials, fields, energy, mass"),
        ("Physical dynamics", "hybrid learned rules + differentiable or black-box solvers"),
        ("Physical evaluation", "law-specific probes, calibrated judges, counterfactual tests"),
        ("Closed-loop trust", "interactive stability, task utility, safety under perturbation"),
    ]
    x0 = 75
    for idx, (title, note) in enumerate(milestones):
        x = x0 + idx * 205
        body.append(f'<circle cx="{x}" cy="150" r="34" fill="#2563eb" opacity="{0.88 - idx * 0.06:.2f}"/>')
        body.append(f'<text x="{x}" y="157" font-family="Arial, sans-serif" font-size="18" font-weight="700" fill="#ffffff" text-anchor="middle">{idx + 1}</text>')
        body.append(f'<text x="{x}" y="215" class="label" text-anchor="middle">{svg_escape(title)}</text>')
        for line_idx, line in enumerate(text_lines(x, 242, [note], "small", anchor="middle")):
            body.append(line)
        if idx < len(milestones) - 1:
            body.append(arrow(x + 42, 150, x + 162, 150))
    body.append(box(105, 325, 850, 86, "#fff7ed", "#fb923c", 14))
    body.append('<text x="530" y="354" class="label" text-anchor="middle">TPAMI-level claim</text>')
    body.append('<text x="530" y="380" class="small" text-anchor="middle">The field should report physical validity as property coverage under horizon, intervention, and judge type, not as generic realism.</text>')
    write_svg("fig11_research_roadmap_v0.svg", 1050, 455, body)


def write_concept_svgs(method_rows: list[dict[str, str]]) -> None:
    write_lineage_figure()
    write_layers_figure()
    write_pipeline_figure()
    write_representation_spectrum()
    write_failure_modes_grid()
    write_method_design_space(method_rows)
    write_evaluation_loop()
    write_summary_takeaways()
    write_representative_method_map()
    write_research_roadmap()


def write_benchmark_heatmap(rows: list[dict[str, str]]) -> None:
    properties = [
        "Gravity",
        "Object permanence",
        "Geometry/scale",
        "Contact/support",
        "Collision response",
        "Friction/material",
        "Momentum/energy",
        "Deformation/elasticity",
        "Fluid dynamics",
        "Optics/reflection",
        "Action causality",
        "Counterfactual validity",
        "Long-horizon stability",
        "Closed-loop evaluation",
    ]
    cell_w = 38
    cell_h = 22
    left = 190
    top = 150
    right_pad = 28
    bottom_pad = 56
    width = left + len(properties) * cell_w + right_pad
    height = top + len(rows) * cell_h + bottom_pad
    palette = {
        0: "#f7f7f7",
        1: "#d8ecf6",
        2: "#83b8d8",
        3: "#1e5b94",
    }
    text_palette = {0: "#2a2a2a", 1: "#1f3340", 2: "#102837", 3: "#ffffff"}

    lines = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}">',
        '<rect width="100%" height="100%" fill="#ffffff"/>',
        '<text x="24" y="34" font-family="Arial, sans-serif" font-size="18" font-weight="700">Benchmark-Law Matrix</text>',
        '<text x="24" y="56" font-family="Arial, sans-serif" font-size="12" fill="#555">0 none, 1 indirect, 2 explicit, 3 quantitative or interactive</text>',
    ]
    for idx, prop in enumerate(properties):
        x = left + idx * cell_w + cell_w / 2
        y = top - 10
        label = prop.replace(" ", "\n")
        lines.append(
            f'<g transform="translate({x:.1f},{y:.1f}) rotate(-55)">'
            f'<text font-family="Arial, sans-serif" font-size="10" text-anchor="start" fill="#333">{svg_escape(label).replace(chr(10), " ")}</text>'
            "</g>"
        )

    for r_idx, row in enumerate(rows):
        y = top + r_idx * cell_h
        label = f"{row['Benchmark']} ({row['Year']})"
        lines.append(
            f'<text x="{left - 8}" y="{y + 15}" font-family="Arial, sans-serif" '
            f'font-size="10" text-anchor="end" fill="#222">{svg_escape(label)}</text>'
        )
        for c_idx, prop in enumerate(properties):
            value = int(row[prop])
            x = left + c_idx * cell_w
            lines.append(
                f'<rect x="{x}" y="{y}" width="{cell_w - 1}" height="{cell_h - 1}" '
                f'fill="{palette[value]}" stroke="#ffffff" stroke-width="1"/>'
            )
            lines.append(
                f'<text x="{x + cell_w / 2:.1f}" y="{y + 15}" font-family="Arial, sans-serif" '
                f'font-size="10" text-anchor="middle" fill="{text_palette[value]}">{value}</text>'
            )

    legend_x = left
    legend_y = height - 30
    for value in range(4):
        x = legend_x + value * 78
        lines.append(f'<rect x="{x}" y="{legend_y}" width="18" height="14" fill="{palette[value]}" stroke="#ccc"/>')
        lines.append(
            f'<text x="{x + 24}" y="{legend_y + 11}" font-family="Arial, sans-serif" '
            f'font-size="11" fill="#333">{value}</text>'
        )
    lines.append("</svg>")
    (ROOT / "benchmark_law_heatmap_v0.svg").write_text("\n".join(lines) + "\n")


def write_benchmark_latex(rows: list[dict[str, str]]) -> None:
    properties = [
        "Gravity",
        "Object permanence",
        "Geometry/scale",
        "Contact/support",
        "Collision response",
        "Friction/material",
        "Momentum/energy",
        "Deformation/elasticity",
        "Fluid dynamics",
        "Optics/reflection",
        "Action causality",
        "Counterfactual validity",
        "Long-horizon stability",
        "Closed-loop evaluation",
    ]
    short = ["Gra", "Obj", "Geo", "Sup", "Col", "Fri", "Mom", "Def", "Flu", "Opt", "Act", "Ctr", "Hor", "CL"]
    lines = [
        r"\begin{table*}[t]",
        r"\centering",
        r"\scriptsize",
        r"\setlength{\tabcolsep}{2.4pt}",
        r"\caption{Benchmark-law matrix. Scores: 0 = not covered, 1 = indirect/weak, 2 = explicit, 3 = quantitative or interactive.}",
        r"\label{tab:benchmark_law_matrix}",
        r"\begin{tabular}{l l l " + "c" * len(properties) + "}",
        r"\toprule",
        "Benchmark & Year & Judge & " + " & ".join(short) + r" \\",
        r"\midrule",
    ]
    for row in rows:
        values = [row[prop] for prop in properties]
        lines.append(
            f"{latex_escape(row['Benchmark'])} & {row['Year']} & {latex_escape(row['Judge type'])} & "
            + " & ".join(values)
            + r" \\"
        )
    lines.extend(
        [
            r"\bottomrule",
            r"\end{tabular}",
            r"\vspace{0.4em}",
            r"\begin{minipage}{0.98\linewidth}",
            r"\footnotesize Gra: gravity; Obj: object permanence; Geo: geometry/scale; Sup: contact/support; Col: collision response; Fri: friction/material; Mom: momentum/energy; Def: deformation/elasticity; Flu: fluid dynamics; Opt: optics/reflection; Act: action causality; Ctr: counterfactual validity; Hor: long-horizon stability; CL: closed-loop evaluation.",
            r"\end{minipage}",
            r"\end{table*}",
            "",
        ]
    )
    (ROOT / "benchmark_law_matrix_latex_v0.tex").write_text("\n".join(lines))


def write_method_latex(rows: list[dict[str, str]]) -> None:
    lines = [
        r"\begin{table*}[t]",
        r"\centering",
        r"\scriptsize",
        r"\setlength{\tabcolsep}{3pt}",
        r"\caption{Representative method taxonomy by representation, physical signal, and entry point.}",
        r"\label{tab:method_taxonomy}",
        r"\begin{tabular}{p{0.16\linewidth} p{0.06\linewidth} p{0.13\linewidth} p{0.15\linewidth} p{0.13\linewidth} p{0.17\linewidth} p{0.13\linewidth}}",
        r"\toprule",
        r"Method & Year & Domain & Representation & Entry point & Main strength & Main limitation \\",
        r"\midrule",
    ]
    for row in rows:
        lines.append(
            " & ".join(
                latex_escape(row[key])
                for key in [
                    "Method",
                    "Year",
                    "Domain",
                    "Primary representation",
                    "Physics entry point",
                    "Main strength",
                    "Main limitation",
                ]
            )
            + r" \\"
        )
    lines.extend([r"\bottomrule", r"\end{tabular}", r"\end{table*}", ""])
    (ROOT / "method_taxonomy_latex_v0.tex").write_text("\n".join(lines))


def write_tables_markdown(bench_rows: list[dict[str, str]], method_rows: list[dict[str, str]]) -> None:
    lines = [
        "# Generated Survey Tables",
        "",
        "Generated from `benchmark_law_matrix_v0.csv` and `method_taxonomy_v0.csv`.",
        "",
        "## Assets",
        "",
        "- `benchmark_law_heatmap_v0.svg`: visual heatmap for the benchmark-law matrix.",
        "- `fig1_lineage_convergence_v0.svg`: lineage/convergence concept map.",
        "- `fig2_physical_consistency_layers_v0.svg`: layered physical consistency summary.",
        "- `fig3_physics_entry_pipeline_v0.svg`: where physics enters the pipeline.",
        "- `fig4_representation_spectrum_v0.svg`: representation spectrum summary.",
        "- `fig6_failure_modes_grid_v0.svg`: failure-mode taxonomy.",
        "- `fig7_method_design_space_v0.svg`: method design-space summary with taxonomy counts.",
        "- `fig8_evaluation_loop_v0.svg`: physical evaluation reporting loop.",
        "- `fig9_survey_takeaways_v0.svg`: compact survey-level takeaways.",
        "- `fig10_representative_method_map_v0.svg`: representative paper map by grounding strategy.",
        "- `fig11_research_roadmap_v0.svg`: research roadmap from plausible video to actionable simulator.",
        "- `benchmark_law_matrix_latex_v0.tex`: LaTeX-ready benchmark-law matrix.",
        "- `method_taxonomy_latex_v0.tex`: LaTeX-ready method taxonomy.",
        "",
        "## Benchmark-Law Legend",
        "",
        "- `0`: not covered.",
        "- `1`: weak or indirect coverage.",
        "- `2`: explicit coverage.",
        "- `3`: quantitative, interactive, or closed-loop coverage.",
        "",
        "## Coverage Summary",
        "",
    ]
    properties = [
        "Gravity",
        "Object permanence",
        "Geometry/scale",
        "Contact/support",
        "Collision response",
        "Friction/material",
        "Momentum/energy",
        "Deformation/elasticity",
        "Fluid dynamics",
        "Optics/reflection",
        "Action causality",
        "Counterfactual validity",
        "Long-horizon stability",
        "Closed-loop evaluation",
    ]
    lines.append("| Property | Mean score | Explicit-or-better benchmarks |")
    lines.append("|---|---:|---:|")
    for prop in properties:
        vals = [int(row[prop]) for row in bench_rows]
        mean = sum(vals) / len(vals)
        explicit = sum(v >= 2 for v in vals)
        lines.append(f"| {prop} | {mean:.2f} | {explicit}/{len(vals)} |")
    lines.extend(["", "## Method Entry-Point Counts", ""])
    counts: dict[str, int] = {}
    for row in method_rows:
        for part in row["Physics entry point"].replace("+", "/").split("/"):
            key = normalize_entry_point(part)
            if key:
                counts[key] = counts.get(key, 0) + 1
    lines.append("| Entry point | Count |")
    lines.append("|---|---:|")
    for key, value in sorted(counts.items(), key=lambda item: (-item[1], item[0])):
        lines.append(f"| {key} | {value} |")
    (ROOT / "tables_v0.md").write_text("\n".join(lines) + "\n")


def main() -> None:
    bench_rows = read_csv("benchmark_law_matrix_v0.csv")
    method_rows = read_csv("method_taxonomy_v0.csv")
    write_concept_svgs(method_rows)
    write_benchmark_heatmap(bench_rows)
    write_benchmark_latex(bench_rows)
    write_method_latex(method_rows)
    write_tables_markdown(bench_rows, method_rows)


if __name__ == "__main__":
    main()
