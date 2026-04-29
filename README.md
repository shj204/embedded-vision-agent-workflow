# Embedded Vision AI Agent Workflow

> Prototype repository for validating AI Agent-assisted embedded vision development, technical documentation, and experiment workflow automation.

## Project Status

This project is currently in the **prototype validation stage**. It is not presented as a commercial product or a production system. The repository documents a practical workflow where AI coding agents and large language models are used to assist embedded vision development, code debugging, experiment documentation, and technical writing.

## Core Scenario

The prototype focuses on a low-cost embedded vision workflow:

- image acquisition and sample collection;
- local feature extraction and feature-library maintenance;
- cosine-similarity-based target matching;
- GPIO / LED / serial output control;
- Arduino / MicroPython / Python-assisted prototyping;
- AI Agent-assisted code analysis, refactoring, testing, and documentation.

The current direction is suitable for student research, embedded AI experiments, graduation-design prototypes, and AI Agent workflow evaluation.

## Why AI Agent Is Used

Embedded projects usually involve fragmented problems across hardware, firmware, logs, wiring, algorithms, and documentation. AI Agent tools are used here to reduce repetitive development cost in the following tasks:

1. reading and explaining existing MicroPython / Arduino code;
2. generating test cases for feature matching and serial communication;
3. analyzing runtime logs and exception traces;
4. refactoring hardware-control logic into clearer modules;
5. drafting experiment records, README files, diagrams, and paper sections;
6. comparing multiple model outputs for Chinese technical writing and code repair.

## Planned MiMo Token Plan Usage

If granted Xiaomi MiMo Token Plan quota, the project will evaluate MiMo-V2.5 / MiMo-V2.5-Pro in the following workflow:

| Area | Planned Usage |
|---|---|
| Long-context code reading | Analyze complete firmware, scripts, logs, and documentation together |
| Agent coding | Use Cursor / Cline / OpenCode-style workflows for iterative code repair |
| Debugging | Generate hypotheses for hardware and runtime failures |
| Documentation | Produce Chinese technical descriptions, experiment summaries, and paper sections |
| Model comparison | Compare MiMo against GPT / DeepSeek / Doubao / Qwen-style workflows |
| Multimodal expansion | Explore image-to-description and visual evidence organization workflows |

## Repository Structure

```text
.
├── README.md
├── docs/
│   ├── project_overview.md
│   ├── ai_agent_workflow.md
│   ├── mimo_token_plan.md
│   └── experiment_log_template.md
├── src/
│   ├── k230d_micropython/
│   │   └── prototype_main.py
│   └── arduino_nano/
│       └── led_signal_receiver.ino
├── scripts/
│   └── cosine_similarity_demo.py
├── examples/
│   ├── feature_library.example.json
│   └── test_cases.md
└── evidence/
    ├── application_snapshots/
    └── screenshots_to_replace/
```

## Notes for Reviewers

This repository is intentionally transparent about its stage: it is a prototype workflow, not a scaled product. The value of the project is in demonstrating a concrete and repeatable AI Agent development scenario that can consume long-context model capacity in code, documentation, logs, and experiment materials.

## License

MIT License.
