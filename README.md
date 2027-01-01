# LautFunk – Accessible development with AI

<a name="deutsch"></a>
<a name="english"></a>
[Deutsch](README.de.md) · [All documents](START-HERE.md#document-index) · [Contact](#contact)

We are Sascha and Sarah. We have published a blog and podcasts since 2018. Sascha builds the technology behind them with the help of AI.

**The problem:** When the AI quota runs out, work stops. Afterwards, the context has to be pieced together again.

**Our approach:** Verified checkpoints, clear handovers and human oversight.

**What we are looking for:** AI access for a six-month pilot. Partners receive monthly feedback and an honest final report. [See the partnership package](docs/partner-pilot-en.md)

## Why I do this

I am Sascha, a trained IT assistant with a background in electronics and computer science. Later I retrained and worked as a qualified geriatric nurse.

In 2016, I had a stroke. Afterwards I was looking for something new to do and started blogging and podcasting. My technical training came in handy: I built the blog and the podcasts myself.

I am dyslexic and have had physical limitations since the stroke. That is why I needed support with some problems. Then AI came along. I gladly accepted the help and have used it ever since.

I can usually manage two to three hours a day at the computer. More is simply not possible. When I am in the middle of an idea and the 5-hour limit is reached after just 20 minutes because the task was so complex, it is very frustrating. Often, that is also the end of my working day.

## Why this is a barrier

After an interruption, instructions, decisions and test results are scattered across different tools. To continue, someone has to find everything and check it again. That takes focus and energy.

Timing matters too. If the quota only refreshes once the available working time has passed, the task stays unfinished.

## Example: LautFunk Podcast Studio

We are developing our own tool for podcast post-production. It connects REAPER and Ultraschall to an AI through our own MCP server.

**What already works:** Transcribing conversations locally, finding pauses and suggesting text corrections. A human listens, reads and decides.

**What is still missing:** Automatic cutting has only been simulated so far. The AI cannot trigger any cuts itself.

After each stage, we record the current state, tests and next steps. That way, work can continue in a new session. [More about Podcast Studio](docs/podcast-studio.md)

## How we work

1. Define the task.
2. Work with AI.
3. Check the result and save it as a checkpoint.
4. If work is interrupted, pause. The checkpoint is kept.
5. Once AI access and working time are both available, continue from there.

A human checks and decides.

![Workflow: a verified checkpoint makes it possible to resume after a quota interruption. The steps are in the list above.](assets/diagrams/workflow-en.svg)

**Try it yourself:** [Handover template](templates/handover.md) · [Interruption log](templates/interruption-log.md)

<a name="ergebnisse"></a>
## Results so far

- **Media:** [Blog and podcasts](https://lautfunk.uber.space/) on psychology, society, philosophy, media criticism and technology. The [Probe Podcast](https://lautfunk.uber.space/probepodcast/) covers music production and audio technology.
- **Software:** [REAPER FX Plugins](https://github.com/lautfunk/Reaper-FX-Plugins) and our [fork of the Podlove Publisher Templates](https://github.com/lautfunk/podlove-publisher-templates). See the [project portfolio](docs/projects.md) for more.
- **Practical pilot in December 2026:** Seven days, four areas of work. Interactive assistance worked within the tested scope. Reliable operation without supervision has not been demonstrated. [Read about the pilot](docs/assistant-pilot-2026-12.md)

## Next steps

- Record interruptions in everyday work: how many, which tasks, and the effort needed to resume.
- Improve handovers and finish development already under way.
- Add chapter markers and metadata to Podcast Studio, and check automatic cutting on a test copy.
- Compare AI tools on identical tasks. The [test protocol](docs/benchmark.md) exists; the comparison has not been run yet.

The [roadmap](docs/roadmap.md) sets out the conditions for each step.

<a name="finanzierung"></a>
<a name="funding"></a>
## Funding and collaboration

| Planning level | Monthly | Annual |
| --- | ---: | ---: |
| Baseline: existing services and AI subscriptions | €80 | €960 |
| **Funding target: enough AI access for continuous development** | **€365** | **€4,380** |

In the funding target, larger AI plans replace the current subscriptions. If a current subscription is kept as well, the need increases. [Full breakdown and price sources](docs/sponsorship.md#funding-target)

**How you can help:**

- AI access or credits
- equipment loans or computing power
- expert feedback

The pilot is non-exclusive. We agree the details in advance. **[Get in touch](#contact)**

## What we do not claim

- **Measurements:** Sascha reports repeated interruptions. Their number and the time lost have not been measured yet.
- **Model comparison:** There are no results yet. The [software tests so far](docs/t01-reference-validation.md) do not rate any AI model.
- **Medicine:** We make no claims about medical efficacy.
- **Funding:** There is no confirmed institutional funding.
- **Independence:** Support does not buy favourable reviews, coverage, research findings, exclusivity or access to private systems.

LautFunk is not run for profit. Income goes back into the project.

<a name="kontakt"></a>
## Contact

**Collaboration or support:** [info@lautfunk.de](mailto:info@lautfunk.de), with a subject such as “LautFunk Accessibility – Collaboration”. Further details are on our [legal notice page](https://lautfunk.uber.space/impressum/) (in German).

**Technical feedback:** [GitHub Issues](https://github.com/lautfunk/lautfunk-ai-accessibility/issues). These are public, so please do not include private data.

Sascha and Sarah also work as editors for [TALNEWS](https://www.talnews.de/team6f56e549). LautFunk acts independently of it.

## License

Texts and diagrams: [CC BY 4.0](LICENSE). Templates: [CC0](templates/LICENSE). Code: [MIT](examples/status-demo/LICENSE). The blog, podcasts, other projects, name and logo are not included. [Details](docs/licensing.md)

---

<a name="dokumente"></a>
This repository is part of the *LautFunk AI-Assisted Development & Accessibility Initiative*. [All documents](START-HERE.md#document-index) · [Guidelines](AGENTS.md) · [Changelog](CHANGELOG.md)
