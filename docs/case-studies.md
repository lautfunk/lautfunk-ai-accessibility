# Engineering case studies — initial portfolio
[Home (EN)](../README.md) · [Startseite (DE)](../README.de.md) · [Deutsch](#deutsch) · [Projects](projects.md) · [Benchmark](benchmark.md)

These are non-sensitive engineering summaries, not comparative AI evaluations. Project stages reflect documented development evidence, not a fresh production audit.

| Case | Engineering problem and approach | Evidence boundary | Proposed synthetic demonstration |
|---|---|---|---|
| SFG | Reliable podcast delivery with validated static snapshots, preserving feed identities and media references | Existing deployment and next-version offline tests documented; new operational acceptance is separate | A valid feed and malformed replacement; reject the replacement and retain last-good feed |
| LIC | Monitoring and recoverable backups; staged validation, constrained access, deterministic recovery and explicit human approval | Existing version in use; synthetic backup and recovery tests documented, operational acceptance separate | Reject a corrupt manifest and preserve an existing generation; recover only after approval |
| LCC | Human-controlled live chat moderation, with optional AI assistance | Release-candidate development documentation; no claim of live acceptance | Classify synthetic messages and route uncertain cases to human review |
| LBE | Audio/video scheduling and playout; separate design and operational gates | Documented concept and design freeze; implementation not claimed | Validate a fictitious schedule with conflicts and a fallback |
| LogBook | Internal editorial work, deliberate release of selected material and recoverable operation | Internal editorial workflows exercised; operational and controlled-export acceptance remain separate | Prepare a fictional draft and test that an unapproved version cannot be exported |
| Editorial workflow | Versioned guidelines, human review and continuity across writing tasks | Established workflow; no claim of quantified accessibility gain | Resume a synthetic editing task using a short handover |

For each case, compare guidance-only and scoped execution on equivalent fixtures, document human interventions and interruption recovery, and require objective tests. No private code, repository links, logs, personal data or production credentials are included. The sample tasks are proposed, not implemented or measured.

## Deutsch

Die Fallstudien verdeutlichen den Zusammenhang zwischen der technischen Arbeit und praktischen Anforderungen des Medienprojekts. Sie beruhen auf dokumentierten Projektständen, nicht auf einem neuen Produktivaudit oder vergleichenden KI-Benchmark. 

- **SFG:** Zuverlässige Feedauslieferung; synthetische Aufgabe: fehlerhaften Feed ablehnen, letzte gültige Fassung erhalten.
- **LIC:** Monitoring, Sicherung und Wiederherstellung; synthetische Aufgabe: beschädigtes Manifest erkennen und vorhandenen Stand schützen.
- **LCC:** Menschlich beaufsichtigte Moderation; synthetische Aufgabe: erfundene Nachrichten einordnen und unklare Fälle eskalieren.
- **LBE:** Geplante Sendeorganisation; synthetische Aufgabe: fiktiven Programmplan auf Konflikte prüfen.
- **LogBook und Redaktion:** Interne Entwürfe und kontrollierte Freigaben; synthetische Aufgabe: fiktiven Entwurf bearbeiten, Freigabegrenzen erhalten und eine unterbrochene Arbeit wiederaufnehmen.

Die Beispiele sind Vorschläge, keine neu implementierten oder vermessenen Tests. Reife und offene Abnahmen: [Projektportfolio](projects.de.md). Methodische Anforderungen: [Benchmark](benchmark.de.md).
