# Human-led engineering methodology

[Overview](../README.md) · [Accessibility](accessibility.md)

## Workflow

1. A human maintainer defines the goal, constraints and acceptance criteria.
2. The AI assistant reads the relevant versioned project instructions and current state.
3. Work is divided into small, reviewable changes with explicit scope.
4. Changes are checked using appropriate tests, review and reproducible evidence.
5. The maintainer reviews the result and authorizes any operational change.
6. Decisions, limitations and next steps are documented for continuity.

Git repositories serve as versioned references; they do not grant any provider access by themselves. Private repositories, credentials, operational systems and sensitive data require separate, limited authorization.

## Provider-neutral evaluation

We aim to compare tools on equivalent, non-sensitive tasks rather than assume that one model is universally best. Potential evaluation measures include:

- Task completion and correctness against acceptance criteria.
- Human review effort, retries and recovery from interruptions.
- Quality of explanations and accessibility of the interface.
- Test reproducibility, security boundaries and context continuity.
- Time, usage allowances and cost, where measured comparably.

Record tool and model versions, relevant settings, baseline and task scope. Separate measured results from estimates; avoid publishing sensitive prompts or proprietary source. No comparison results are claimed at this initial stage.

## Security and verification

AI assistance is not a substitute for human authorization or independent tests. Use least privilege, isolate experiments, preserve rollback options and avoid uncontrolled production actions. Prefer synthetic fixtures for public examples. Document uncertainty and unsuccessful attempts as well as successes.
