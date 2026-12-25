# LautFunk – AI-Assisted Development & Accessibility Initiative

**Independent media. Accessible development. Digital participation.**

<a name="deutsch"></a>
<a name="english"></a>
[Deutsch](README.de.md) · [Document index](START-HERE.md#document-index) · [Contact](#contact)

## In brief

We are Sascha and Sarah. We publish a blog and podcasts. We both do editorial work; Sascha develops the technology with the help of AI. AI supports writing, coding and problem solving. When access runs out, work must stop.

For us, the problem is more than an inconvenient rate limit. Interruptions can leave instructions, decisions, code changes and test results scattered across tools. Reconstructing that context manually creates extra cognitive and practical barriers. A later reset may not restore the opportunity to work. We explore how dependable AI assistance, clear handovers and human oversight can support digital participation.

**Illustrative example (not a measured incident):** A coding assistant reaches its limit halfway through debugging. The developer must stop and later reconstruct which changes were tested, which failure remains and what to do next. If the quota refresh comes when no working time is available, the task stays suspended.

```mermaid
flowchart TD
    A["Task with acceptance criteria"] --> B["AI-assisted work"]
    B --> C["Verified checkpoint"]
    C --> D{"Can work continue?"}
    D -->|Yes| E["Human review and next step"]
    D -->|No: quota limit| F["Pause; retain checkpoint"]
    F --> G["Access and working time available"]
    G --> C
```

**Diagram in words:** Define the task, work with AI and retain a verified checkpoint. If a limit interrupts the work, keep the checkpoint and resume from it when both access and working time return. Human review remains necessary.

**Status:** real media and software projects; qualitative practical observations; a controlled AI model benchmark is still planned.

## Where to start

- **AI providers and potential supporters:** [project brief](docs/overview-en.md), [funding and support](docs/sponsorship.md), [proposed partnership pilot](docs/partner-pilot-en.md).
- **Developers and research:** [practical pilot](docs/assistant-pilot-2026-12.md), [benchmark protocol](docs/benchmark.md), [synthetic status demo](examples/status-demo/README.md).
- **Accessibility and methodology:** [cognitive accessibility](docs/accessibility.md), [human-led engineering](docs/methodology.md).

<a name="ergebnisse"></a>
## Evidence to date

- **Independent media:** the [LautFunk blog and podcasts](https://lautfunk.uber.space/) have published work dating back to 2018. They address psychology, society, philosophy, media criticism, digital life and technology. The [Probe Podcast](https://lautfunk.uber.space/probepodcast/) covers music production, synthesizers and audio technology.
- **Existing software:** public [REAPER FX Plugins](https://github.com/lautfunk/Reaper-FX-Plugins) and the [Podlove Publisher Templates fork used by LautFunk](https://github.com/lautfunk/podlove-publisher-templates) are concrete references. Our [portfolio](docs/projects.md) distinguishes software in use, candidates and future ideas.
- **Seven days, four workflow areas:** the [17–23 December 2026 assistant pilot](docs/assistant-pilot-2026-12.md) documented successful interactive read tests within their scopes and selected verified editorial and organizational actions. Reliable unattended replacement of scheduled tasks was not established.
- **Reference software:** [T01 validation](docs/t01-reference-validation.md) passed five unit-test methods and six additional CLI cases on 15 December 2026. These are software checks, not AI model scores.

Sascha reports repeated quota interruptions during normal development work. Monthly interruption counts, affected task totals and lost work or recovery time have not been systematically measured. We will not infer missing figures or claim savings. See the [evidence and continuity measurement plan](docs/assistant-pilot-2026-12.md#continuity-measurement).

## Next steps

Complete current development stages and improve recoverable work packages and handovers. Develop comparable isolated tasks and evaluate correctness, interaction effort, interruption recovery and cost through the [planned LAAB benchmark](docs/benchmark.md). The [roadmap](docs/roadmap.md) defines prerequisites and acceptance conditions rather than unconfirmed completion dates.

<a name="finanzierung"></a>
<a name="funding"></a>
## Funding and collaboration

Our essential baseline keeps existing services and AI subscriptions running, but does not provide sufficient continuity for development. We seek sustainable access without unnecessary operating costs.

| Planning level | Monthly | Annual |
| --- | ---: | ---: |
| Essential baseline | €60 | €720 |
| **Initial sustainable funding target** | **€260** | **€3,120** |

The target covers higher-usage AI subscriptions, infrastructure and a small technical reserve, not unlimited AI use. Larger equipment needs are separate. [Budget and dated price references](docs/sponsorship.md).

We propose a **six-month, non-exclusive partnership pilot**, subject to separate agreement: sponsored AI access or equivalent allowances; structured monthly feedback; and a final report with findings, limitations and failures. Hardware evaluation loans, compute resources and expert feedback are also welcome. [Proposed partnership package](docs/partner-pilot-en.md). **[Contact us about collaboration or support](#contact).**

Our project is not profit-oriented. We reinvest project income in the work. Support does not buy favourable reviews, coverage, research conclusions, exclusive use, or access to private systems. We claim no institutional funding, medical efficacy or completed model comparison.

<a name="kontakt"></a>
## Contact

**Collaboration or support:** [info@lautfunk.de](mailto:info@lautfunk.de) (suggested subject: *LautFunk Accessibility – Collaboration*) · [Public contact page and editorial principles](https://lautfunk.uber.space/impressum/)

**Technical feedback:** [GitHub Issues](https://github.com/lautfunk/lautfunk-ai-accessibility/issues) are public; use them only for non-sensitive documentation or technical feedback. Do not share private material there.

Editorial reference: Sascha and Sarah contribute to [TALNEWS](https://www.talnews.de/team6f56e549); LautFunk acts independently, not on its behalf.

[GitHub profile](https://github.com/lautfunk) · [Licensing scope](docs/licensing.md) (the original synthetic status demo uses [MIT](examples/status-demo/LICENSE)) · [Contributor guidelines](AGENTS.md) · [Changelog](CHANGELOG.md)

<a name="dokumente"></a>
[All documents](START-HERE.md#document-index) · [German start page](README.de.md)
