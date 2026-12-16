# LautFunk project portfolio

[Overview](../README.md) · [Deutsch](projects.de.md) · [Collaboration](collaboration.md)

LautFunk combines independent media production and practical software engineering. Our projects provide examples of the tasks that accessible development tools should support: planning, programming, testing, documentation, debugging, deployment preparation and operational review. The portfolio is a high-level description, not a disclosure of private implementations.

## Existing development and documented concepts

| Project | Purpose | Documented maturity (December 2026) |
| --- | --- | --- |
| Static Feed Gateway (SFG) | Reliable podcast feed delivery through validated static snapshots, preserving established feed identities and media links | An earlier version is in use; the next version has offline test evidence. Production acceptance is separate. |
| Infrastructure Center (LIC) | A central monitoring and diagnostic view, with reliable backup and recovery workflows | An existing version is in use. Backup and recovery development has synthetic test evidence; end-to-end operational acceptance remains separate. |
| Control Center (LCC) | Human-supervised, optionally AI-assisted live-chat moderation and community workflows | Release candidate; installation and live-service acceptance are separate from development testing. |
| Broadcast Engine (LBE) | Planned audio and video scheduling, playout and broadcast workflows | Documented design; implementation and practical acceptance are still pending. |

## Development directions and future ideas

These are research and planning directions, not release commitments or deployed services.

- **Feed delivery:** investigate distributed validation and event-driven updates to reduce unnecessary rendering and preserve podcast compatibility.
- **Infrastructure operations:** a unified view of service health, networking, backup status, historical metrics and optional privacy-preserving AI-assisted diagnostics.
- **Community and broadcasting:** improve operator supervision and evaluate optional AI-assisted content organization, with broadcasting independent of model availability.
- **Federated publishing:** explore independent Fediverse services and interoperability with existing publishing tools.
- **Logbook and community:** explore an accessible journal and discussion environment with carefully scoped privacy and participation controls.
- **Mail infrastructure:** explore resilient, self-managed communication workflows and recoverable storage.
- **Accessible engineering research:** investigate reproducible, non-sensitive tasks for comparing coding assistants, including terminal and browser interaction, continuity after interruptions and human review effort.
- **Shared engineering methods:** evaluate reusable components, resource-efficient implementations and local versus hosted AI where justified by measured results.

## Why this portfolio matters for accessibility

Planning and explanations are only part of engineering. Some tasks require interaction with a terminal, remote development environment or administrative web interface. Assisted execution, clear checkpoints, accessible error messages, scoped permissions and recoverable handovers can reduce the burden of these interactions. An interruption caused by usage limits may leave an operational task unfinished. We aim to study these barriers without granting unrestricted control or publishing sensitive operational data.

## Editorial background

LautFunk also engages in independent journalistic and editorial work. Sascha and Sarah both contribute as editors to the German news magazine TALNEWS, which lists LautFunk on its [editorial team page](https://www.talnews.de/team6f56e549). Sascha is responsible for LautFunk’s editorial publications and is a member of the German Association of Press Journalists (DVPJ), as stated in the [LautFunk legal notice](https://lautfunk.uber.space/impressum/). Sascha holds a press card and Sarah an editorial identification card (as reported by the maintainers). These roles do not imply authority to act on behalf of TALNEWS. Editorial independence remains essential; support does not guarantee coverage or favorable reviews.

## Public references

- [LautFunk website](https://lautfunk.de/)
- [LautFunk GitHub profile](https://github.com/lautfunk)
- [REAPER FX Plugins](https://github.com/lautfunk/Reaper-FX-Plugins)
- [Podlove Templates](https://github.com/lautfunk/Podlove-Templates)
- [Podlove Publisher Templates](https://github.com/lautfunk/podlove-publisher-templates)

Public repositories are separate from private development projects. Their individual licenses and contribution terms apply. This repository does not change those terms or grant access to private projects. Maturity statements reflect documented project status rather than fresh production measurements. No sponsorship, clinical outcome or formal research partnership is claimed.
