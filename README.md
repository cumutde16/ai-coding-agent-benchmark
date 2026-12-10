# AI Coding Agent Benchmark

A lightweight, reproducible Python harness for comparing coding-agent solutions against identical acceptance criteria. The initial public implementation was developed on December 10, 2026.

## Quick start

Python 3.10+; no third-party dependencies.

```bash
python -m unittest discover -s tests -v
python benchmark.py examples/reference.py examples/flawed.py --output report.json
python benchmark.py examples/rolling_reference.py --task rolling_mean
```

## Evaluation workflow

1. Give each coding agent the same task brief (see `tasks/`) without exposing expected answers if measuring independent performance.
2. Save each solution as a Python file exposing `solve(data)`.
3. Run the benchmark with the same task and candidate files.
4. Review failed cases, then inspect maintainability, complexity and unnecessary changes using the rubric below.
5. Record model/tool version, prompt, date, human intervention and repeated runs before drawing comparisons.

## Rubric

| Dimension | Evidence |
|---|---|
| Functional correctness | Passed acceptance cases / total cases |
| Reliability | Execution errors, timeouts, invalid output |
| Maintainability | Manual review of clarity, duplication and naming |
| Efficiency | Complexity review; elapsed subprocess time is diagnostic only |
| Instruction following | Manual review against the task brief |

## Demonstration results

| Candidate | Passed | Score |
|---|---:|---:|
| Reference deduplication | 5/5 | 100% |
| Deliberately flawed sorted-set solution | 3/5 | 60% |
| Reference rolling mean | 5/5 | 100% |

These are local demonstration implementations, not outputs attributed to any commercial AI model. The JSON report records the actual deduplication demonstration run. Four harness tests passed locally.

## Limitations and security

This is an initial benchmark prototype, not a statistically representative model ranking. It tests two small deterministic tasks, uses public acceptance cases, and does not automate API calls. Manual review dimensions are not included in the numeric score. Subprocess execution is **not a security sandbox**: only run trusted code, or use an isolated disposable environment without credentials or network access for untrusted candidates. Runtime includes interpreter startup and is not a reliable model latency measurement.
