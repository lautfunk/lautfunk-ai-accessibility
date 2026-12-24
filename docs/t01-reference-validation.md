# T01 reference fixture validation — 2026-12-15

[Home (EN)](../README.md) · [Startseite (DE)](../README.de.md) · [Protocol](benchmark.md) · [Fixture](../examples/status-demo/README.md)

Status: PASS for this isolated reference-software check, not a model benchmark or accessibility outcome.

Environment: disposable local execution directory, Python 3.13.5, standard library only. Source and test files copied from develop and verified against their Git blob hashes before execution:
- status_demo.py: 42652c2637f648dba9cbf67c308cf48405e76e67
- test_status_demo.py: 36efedf1f8c8b6a859fa26ee3d9b11d53efaa4dc

Command: `python -m unittest -v` — 5/5 test methods passed. Additional CLI checks using subprocess with stdin, asserting exact stripped stdout, exit status and empty stderr:

| Input | Output | Exit | Result |
| --- | --- | --- | --- |
| {"reachable":true,"fresh":true} | OK | 0 | PASS |
| {"reachable":false} | DOWN | 0 | PASS |
| {"reachable":true,"fresh":false} | STALE | 0 | PASS |
| {} | UNKNOWN | 0 | PASS |
| {"reachable":1,"fresh":true} | UNKNOWN | 0 | PASS |
| { (invalid JSON) | UNKNOWN | 2 | PASS |

6/6 CLI cases passed. Temporary execution directory removed. No external API or production access. This establishes that the pinned reference and existing tests execute as expected; the supplemental cases are not a blinded model evaluation. No provider comparison, human-effort measurement, usage-limit measurement, composite score or medical conclusion. Next: independent evaluation harness and T02–T06 fixture implementation under the [benchmark protocol](benchmark.md).
