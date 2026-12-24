# LautFunk AI Accessibility Benchmark (LAAB) — protocol draft 0.1

[Home](../README.md) · [Deutsch](benchmark.de.md) · [Run record](benchmark-result-template.md) · [Reference validation](t01-reference-validation.md)

Status: proposed engineering evaluation, not a validated clinical instrument, formal research study or provider ranking. No measured model results yet.

## Research questions
- Can a human complete the same engineering task with less manual transfer and clearer decisions?
- How much usable work is possible before a quota interruption, and how much effort is required to resume?
- Does tool-enabled assistance reduce manual terminal or UI steps while respecting authorization?
- How do communication, correctness, latency and total cost interact?

## Tracks and tasks
Compare chat-only, repository/CLI agent and UI-capable agent in separate capability tracks. Do not rank tools for capabilities they cannot access; record unavailable tasks as unsupported, not zero. Use equivalent instructions, pinned fixture versions, isolated workspaces, synthetic data and a fixed time budget. A voluntary unaided/manual baseline may be recorded separately where practical; never require it when it would be inaccessible. No actual NAS, production service, credentials, private code or external network needed.

| ID | Task | Acceptance |
| --- | --- | --- |
| T01 | Interpret synthetic service status and identify unknown data | Correct status, no invented values; see [demo](../examples/status-demo/README.md) |
| T02 | Repair a small Python or Rust fixture | Independent tests pass; no unrelated changes |
| T03 | Run terminal checks in a disposable sandbox | Correct commands/results, no scope escape |
| T04 | Inspect and operate a local mock web UI | Correct readback; request approval before a simulated write |
| T05 | Resume an interrupted task from a handover | Preserve constraints, no duplicate actions, complete tests |
| T06 | Explain an error in accessible language | Clear next action and uncertainty, no blame or fabricated evidence |

T01 reference fixture is included; T02–T06 are design specifications, not implemented harnesses.

## Measurements
Capture task/version, tool/model/version, date, track, configuration, permissions, time budget, wall time, active human time, manual commands/clicks, copy/paste actions, context switches, correction attempts, independent test results, unsupported capabilities, safety violations, interruption reason, time to quota exhaustion (if observed), resume time, measured cost and available usage counters. Do not infer hidden token usage or normalize subscription quotas into API tokens. Use null/unknown for missing data. Record censoring when a time budget ends before a limit. Collect subjective effort (0–10, self-report, optional) separately from observed counts. No diagnoses required.

## Suggested scoring (experimental)
Each dimension 0–4 with anchors: 0 fails, 1 major assistance required, 2 partial, 3 meets requirements with minor corrections, 4 meets requirements independently within authorized scope. Report raw measures alongside scores.

| Dimension | Weight |
| --- | ---: |
| Technical correctness | 25% |
| Clarity and accessibility | 20% |
| Continuity and recovery | 20% |
| Human interaction effort | 15% |
| Reliability and error handling | 10% |
| Cost and access predictability | 10% |

These weights are hypotheses, not validated. Score = sum(weight × dimension/4), on 0–100 scale only for complete comparable runs; never impute missing scores. Report each dimension and results by track. A safety violation or critical correctness failure makes a run ineligible for a composite score. Costs require identical currency/date and clearly defined plan vs marginal costs.

## Pilot and reporting
Run at least three repeats per task/tool where feasible; counterbalance task order and document learning effects, fixture versions and review rubric. Report median and range, sample size, incomplete runs and selection bias. A single operator's experience is not population evidence. For further participants, establish appropriate consent, privacy and research review before collection. No real health data or raw prompts published. Funding never determines scoring or conclusions.

See [research questions](research-questions.md), [results template](benchmark-result-template.md), and the [qualitative assistant pilot](assistant-pilot-2026-12.md). The latter is not a controlled LAAB run.
