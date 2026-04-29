# Test Cases

## Recognition Output Mapping

| Case | Input Label | Expected Output |
|---|---|---|
| 1 | `obstacle_1` | LED emits `1010101010` pattern with 100 ms interval |
| 2 | `obstacle_2` | LED remains ON |
| 3 | `unknown` | LED remains OFF |

## Feature Matching

| Case | Description | Expected Result |
|---|---|---|
| 1 | Feature close to obstacle_1 samples | Match `obstacle_1` |
| 2 | Feature close to obstacle_2 samples | Match `obstacle_2` |
| 3 | Low-similarity feature | Return `unknown` |

## AI Agent Evaluation

| Task | Evaluation Standard |
|---|---|
| Code explanation | Whether the model correctly identifies data flow and control flow |
| Bug analysis | Whether the model proposes testable causes rather than vague suggestions |
| Refactoring | Whether behavior remains unchanged after structure improvement |
| Documentation | Whether Chinese technical output is precise and directly usable |
