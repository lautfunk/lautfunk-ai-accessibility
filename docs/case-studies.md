# Engineering case studies — initial portfolio
[Projects](projects.md) · [Benchmark](benchmark.md)

These are non-sensitive engineering summaries, not comparative AI evaluations. Project stages reflect documented development evidence, not a fresh production audit.

| Case | Engineering problem and approach | Evidence boundary | Proposed synthetic demonstration |
|---|---|---|---|
| SFG | Reliable podcast delivery with validated static snapshots, preserving feed identities and media references | Existing deployment and next-version offline tests documented; new operational acceptance is separate | A valid feed and malformed replacement; reject the replacement and retain last-good feed |
| LIC | Monitoring and recoverable backups; staged validation, constrained access, deterministic recovery and explicit human approval | Existing version in use; synthetic backup and recovery tests documented, operational acceptance separate | Reject a corrupt manifest and preserve an existing generation; recover only after approval |
| LCC | Human-controlled live chat moderation, with optional AI assistance | Release-candidate development documentation; no claim of live acceptance | Classify synthetic messages and route uncertain cases to human review |
| LBE | Audio/video scheduling and playout; separate design and operational gates | Documented concept and design freeze; implementation not claimed | Validate a fictitious schedule with conflicts and a fallback |
| Editorial workflow | Versioned guidelines, human review and continuity across writing tasks | Established workflow; no claim of quantified accessibility gain | Resume a synthetic editing task using a short handover |

For each case, compare guidance-only and scoped execution on equivalent fixtures, document human interventions and interruption recovery, and require objective tests. No private code, repository links, logs, personal data or production credentials are included. The sample tasks are proposed, not implemented or measured.
