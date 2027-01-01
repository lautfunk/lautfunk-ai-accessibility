# Template: handover

[Home](../README.md) · [Deutsch](handover.de.md) · [Methodology](../docs/methodology.md)

This template records a verified checkpoint, so that a person or another AI can continue later.

**How to use it:** Copy the block and fill it in, ideally after every verified step. Do not wait for an interruption, because by then it is often too late. Leave anything unknown as “unknown”. Do not enter passwords or private data.

```markdown
# Handover: [task]

As of: [date, time]
Version: [branch and commit, or file name]

## Goal
[What should work in the end?]

## Next step
[One specific action]

## Done and verified
- [Change] – checked with: [test or visual check], result: [result]

## Changed but not yet verified
- [Change]

## Open bugs
- [What happens? What has been tried?]

## Decisions
- [Decision] – reason: [reason]

## Boundaries
- Do not change: [files, systems]
- Ask first before: [actions that need approval]
```

## When you resume

1. Read the handover.
2. Check that the version listed is still current.
3. Test unverified changes first.
4. Only then start the next step.

---

This template is free to use, no credit needed ([CC0 1.0](LICENSE)).
