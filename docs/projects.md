# LautFunk project portfolio

[Home](../README.md) · [Deutsch](projects.de.md) · [Collaboration](collaboration.md) · [Funding](sponsorship.md)

LautFunk combines independent media production and practical software engineering. Our projects provide examples of the tasks that accessible development tools should support: planning, programming, testing, documentation, debugging, deployment preparation and operational review. The portfolio is a high-level description, not a disclosure of private implementations.

## Editorial work: the reason the technology exists

LautFunk's independent blog and podcast network are central to the project. They give subjects room for sustained reflection, discussion and criticism rather than treating content solely as a distribution product.

| Editorial area | Focus |
| --- | --- |
| Psychology and everyday life | Analytical and reflective writing on human behaviour, emotions, relationships, identity and social attitudes, including critical examination of stigma. This is editorial work, not clinical advice. |
| Society, philosophy and media criticism | Ethical questions, social structures, democratic participation, media responsibility, public discourse and critical evaluation of narratives. |
| Digital life | Social platforms, online communities, digital ownership, privacy, technology, artificial intelligence and the ways these shape ordinary life. |
| Music and creativity | Music production, electronic instruments, synthesizers, sound design, home-studio workflows, interviews and critical examination of music technology and its industry. |

The blog offers space for developed argument and source-based analysis where appropriate; the podcasts complement it through conversations, interviews, monologues, commentary and exploration of different perspectives. The published formats include Die Abschweifung, Grenzwertig, Unverblümt, Rektal Digital and the Monolog Podcast, alongside the music-focused Probe Podcast and its own blog. Topics overlap deliberately: technical questions also have social, psychological and cultural dimensions.

Public references: [LautFunk blog and editorial profile](https://lautfunk.uber.space/), [podcast formats and episode archive](https://lautfunk.uber.space/shows/), [media criticism archive](https://lautfunk.uber.space/category/lautfunk-blog-beitrag/medienkritik/) and [Probe Podcast](https://lautfunk.uber.space/probepodcast/). This describes documented editorial themes; it does not endorse all published opinions or claim scholarly or clinical validation.

## Existing development and documented concepts

| Project | Purpose | Documented maturity (22–24 December 2026) |
| --- | --- | --- |
| Static Feed Gateway (SFG) | Reliable podcast feed delivery through validated static snapshots, preserving established feed identities and media links | An earlier version is in use; the next version has offline test evidence. Production acceptance is separate. |
| Infrastructure Center (LIC) | A central monitoring and diagnostic view, with reliable backup and recovery workflows | An existing version is in use. Backup and recovery development has synthetic test evidence; end-to-end operational acceptance remains separate. |
| Control Center (LCC) | Human-supervised, optionally AI-assisted live-chat moderation and community workflows | Release candidate; installation and live-service acceptance are separate from development testing. |
| LogBook | Internal journal and editorial workspace; accessible drafting and deliberate external release of selected material | Internal editorial work has been exercised; operational acceptance, independent recovery and controlled export remain separate. No public journal launch is claimed. |
| Writing Style | Reusable author-aware editorial guidance and publication preparation | Guidance and profiles are in use; further evaluation and profile development are limited to actual editorial needs. |
| [Podcast Studio](podcast-studio.md) | Podcast post-production with REAPER and Ultraschall; local transcription, pause detection and AI text suggestions through our own MCP server | Preview version in development (as of 1 January 2027). Read-only functions checked with real projects; automatic cutting only simulated. |
| Web platform | Resource-conscious static media, development and documentation sites | Shared static publishing concept; implementation and approval of the selective export path remain pending. |
| Broadcast Engine (LBE) | Planned audio and video scheduling, playout and broadcast workflows | Documented design; implementation and practical acceptance are still pending. |

## Development directions and future ideas

These are research and planning directions, not release commitments or deployed services.

- **Feed delivery:** investigate distributed validation and event-driven updates to reduce unnecessary rendering and preserve podcast compatibility.
- **Infrastructure operations:** a unified view of service health, networking, backup status, historical metrics and optional privacy-preserving AI-assisted diagnostics.
- **Community and broadcasting:** improve operator supervision and evaluate optional AI-assisted content organization, with broadcasting independent of model availability.
- **Federated publishing:** explore independent Fediverse services and interoperability with existing publishing tools.
- **LogBook and publishing:** preserve the internal editorial workspace; investigate a human-approved export of selected development and documentation material rather than exposing the journal itself.
- **Open Development Assist (LODA):** concept for accessible, human-directed development assistance and recoverable work. Funding and requirements clarification precede implementation; no released product is claimed.
- **Mail infrastructure:** explore resilient, self-managed communication workflows and recoverable storage.
- **Accessible engineering research:** investigate reproducible, non-sensitive tasks for comparing coding assistants, including terminal and browser interaction, continuity after interruptions and human review effort.
- **Shared engineering methods:** evaluate reusable components, resource-efficient implementations and local versus hosted AI where justified by measured results.

## A connected media and technology ecosystem

Podcast production is the starting point for many engineering requirements: stable feeds for listeners, reliable delivery, accessible editorial workflows, supervision of live communities, backups and understandable operating status. Reusable components and documentation should reduce duplicated maintenance, and new projects are staged behind acceptance of existing work. The technical work supports media independence; AI-assisted development supports the people doing that work. LautFunk is not profit-oriented and reinvests project income in the project.

See the [practical assistant pilot](assistant-pilot-2026-12.md) and [support needs](sponsorship.md).

## Why this portfolio matters for accessibility

Planning and explanations are only part of engineering. Some tasks require interaction with a terminal, remote development environment or administrative web interface. Assisted execution, clear checkpoints, accessible error messages, scoped permissions and recoverable handovers can reduce the burden of these interactions. An interruption caused by usage limits may leave an operational task unfinished. We aim to study these barriers without granting unrestricted control or publishing sensitive operational data.

## Editorial background

LautFunk also engages in independent journalistic and editorial work. Sascha and Sarah both contribute as editors to the German news magazine TALNEWS, which lists LautFunk on its [editorial team page](https://www.talnews.de/team6f56e549). Sascha is responsible for LautFunk’s editorial publications and is a member of the German Association of Press Journalists (DVPJ), as stated in the [LautFunk legal notice](https://lautfunk.uber.space/impressum/). Sascha holds a press card and Sarah an editorial identification card (as reported by the maintainers). These roles do not imply authority to act on behalf of TALNEWS. Editorial independence remains essential; support does not guarantee coverage or favorable reviews.

## Public references

- [LautFunk website](https://lautfunk.uber.space/)
- [LautFunk GitHub profile](https://github.com/lautfunk)
- [REAPER FX Plugins](https://github.com/lautfunk/Reaper-FX-Plugins)
- [Podlove Publisher Templates fork used by LautFunk](https://github.com/lautfunk/podlove-publisher-templates)

Public repositories are separate from private development projects. Their individual licenses and contribution terms apply. This repository does not change those terms or grant access to private projects. Maturity statements reflect documented project status rather than fresh production measurements. No sponsorship, clinical outcome or formal research partnership is claimed.
