# AI Agent Workflow

## Workflow Summary

The project uses AI Agent tools as a development assistant rather than as a black-box replacement for engineering work. The expected workflow is iterative:

1. developer writes or collects firmware / script / log material;
2. AI Agent reads the relevant code and project notes;
3. AI Agent proposes debugging hypotheses or refactoring plans;
4. developer verifies the changes on hardware or local scripts;
5. useful results are recorded into experiment logs;
6. documentation and paper sections are generated from verified records.

## Typical Prompt Types

### Code Understanding

```text
Read this MicroPython file and summarize the camera, feature-matching, and GPIO-control workflow. Identify functions that should be separated into modules.
```

### Debugging

```text
The LED output pattern is unstable after the recognition result changes. Based on this code and log, list the most likely causes and propose a minimal patch.
```

### Refactoring

```text
Refactor the recognition-result handling logic into a state machine. Keep the behavior unchanged and explain the state transitions.
```

### Experiment Documentation

```text
Generate an experiment log from these test results. Include objective, setup, input samples, expected behavior, observed behavior, and conclusion.
```

## Why Long Context Matters

Small snippets are insufficient for this project because debugging often depends on several files and records at once:

- firmware code;
- feature-library format;
- serial protocol notes;
- hardware pin mapping;
- test logs;
- experiment screenshots;
- paper draft sections.

Long-context models are useful because they can analyze these materials together and reduce repeated explanation cost.
