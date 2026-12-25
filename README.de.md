# LautFunk – AI-Assisted Development & Accessibility Initiative

**Unabhängige Medien. Barrierearme Entwicklung. Digitale Teilhabe.**

[English](README.md) · [Dokumentenverzeichnis](START-HERE.de.md#dokumentenverzeichnis) · [Kontakt](#kontakt)

## Kurz erklärt

Wir sind Sascha und Sarah. Wir machen einen Blog und Podcasts. Wir arbeiten beide redaktionell. Sascha entwickelt die Technik mit Hilfe von KI. Wenn das KI-Kontingent aufgebraucht ist, muss er die Arbeit unterbrechen.

Das ist mehr als ein lästiges Nutzungslimit. Nach einer Unterbrechung müssen Anweisungen, Entscheidungen und Testergebnisse oft aus verschiedenen Werkzeugen zusammengesucht und erneut geprüft werden. Der manuelle Wiederaufbau des Arbeitskontexts kann eine kognitive Barriere sein. Ein späterer Kontingentreset ersetzt nicht unbedingt das verlorene Arbeitsfenster. Deshalb untersuchen wir, wie verlässliche KI-Assistenz, verständliche Übergaben und menschliche Kontrolle digitale Teilhabe ermöglichen können.

**Beispiel zur Veranschaulichung (kein gemessener Einzelfall):** Ein KI-Assistent erreicht mitten in der Fehlersuche sein Kontingentlimit. Die Arbeit muss warten. Bei der Wiederaufnahme ist zu klären, welche Änderungen getestet wurden, welcher Fehler noch offen ist und wie es weitergeht. Fällt der Reset außerhalb des nutzbaren Arbeitsfensters, bleibt die Aufgabe unterbrochen.

```mermaid
flowchart TD
    A["Aufgabe mit Abnahmekriterien"] --> B["KI-gestützte Arbeit"]
    B --> C["Geprüfter Zwischenstand"]
    C --> D{"Weiterarbeiten möglich?"}
    D -->|Ja| E["Menschliche Prüfung und nächster Schritt"]
    D -->|Nein: Kontingentlimit| F["Pause; Zwischenstand erhalten"]
    F --> G["KI-Zugang und Arbeitszeit wieder verfügbar"]
    G --> C
```

**Diagramm in Worten:** Aufgabe festlegen, mit KI arbeiten und einen geprüften Zwischenstand sichern. Bei einem Kontingentabbruch bleibt dieser erhalten. Sobald sowohl KI-Zugang als auch Arbeitszeit verfügbar sind, daran anknüpfen. Die menschliche Prüfung bleibt erforderlich.

**Stand:** Reale Medien- und Softwareprojekte, dokumentierte Praxiserfahrungen; ein kontrollierter KI-Modellvergleich ist noch geplant.

## Wo möchten Sie einsteigen?

- **KI-Anbieter und mögliche Unterstützer:** [Kurzvorstellung](docs/overview-de.md), [Finanzierung](docs/sponsorship.md#deutsch), [vorgeschlagenes Kooperationspaket](docs/partner-pilot-de.md).
- **Entwicklung und Forschung:** [Assistenz-Praxistest](docs/assistant-pilot-2026-12.md#deutsch), [Benchmark-Protokoll](docs/benchmark.de.md), [synthetisches Statusbeispiel](examples/status-demo/README.md).
- **Barrierefreiheit und Methodik:** [Kognitive Barrierefreiheit](docs/accessibility.md#deutsch), [Arbeitsmethodik](docs/methodology.md#deutsch).

## Ergebnisse

- **Unabhängige Medienarbeit:** Der [LautFunk-Blog und die Podcasts](https://lautfunk.uber.space/) enthalten Veröffentlichungen seit 2018. Themen sind Psychologie, Gesellschaft, Philosophie, Medienkritik, digitales Leben und Technik. Der [Probe Podcast](https://lautfunk.uber.space/probepodcast/) widmet sich Musikproduktion, Synthesizern und Audiotechnik.
- **Bestehende Software:** Die öffentlichen [REAPER FX Plugins](https://github.com/lautfunk/Reaper-FX-Plugins) und der [von LautFunk genutzte Fork der Podlove Publisher Templates](https://github.com/lautfunk/podlove-publisher-templates) sind konkrete Referenzen. Das [Projektportfolio](docs/projects.de.md) unterscheidet eingesetzte Software, Entwicklungskandidaten und Zukunftsideen.
- **Sieben Tage, vier Fachbereiche:** Der [Assistenz-Praxistest vom 17.–23.12.2026](docs/assistant-pilot-2026-12.md#deutsch) dokumentiert erfolgreiche interaktive Lesetests innerhalb ihres jeweiligen Umfangs und ausgewählte rückgelesene Redaktions- und Organisationsaktionen. Die zuverlässige unbeaufsichtigte Ablösung der bisherigen zeitgesteuerten Aufgaben wurde nicht nachgewiesen.
- **Referenzsoftware:** Bei der [T01-Prüfung](docs/t01-reference-validation.md) am 15.12.2026 bestanden fünf Unit-Testmethoden und sechs ergänzende CLI-Fälle. Das sind Softwaretests, keine Modellvergleichsergebnisse.

Sascha berichtet aus der Entwicklungspraxis von wiederholten Kontingentunterbrechungen. Monatliche Unterbrechungszahlen, Anzahl betroffener Aufgaben sowie verlorene Arbeits- und Wiederanlaufzeiten wurden noch nicht systematisch erfasst. Fehlende Werte werden nicht geschätzt und keine Zeitersparnisse behauptet. Siehe [Evidenz und Messkonzept zur Arbeitskontinuität](docs/assistant-pilot-2026-12.md#messung-der-arbeitskontinuität).

## Nächste Schritte

Wir möchten laufende Entwicklungen abschließen, übertragbare Arbeitspakete und sichere Übergaben verbessern. Mit dem [geplanten LAAB-Benchmark](docs/benchmark.de.md) wollen wir vergleichbare isolierte Aufgaben bereitstellen und Korrektheit, Bedienaufwand, Wiederaufnahme und Kosten untersuchen. Der [Fahrplan](docs/roadmap.de.md) nennt Voraussetzungen und Abnahmekriterien statt unbestätigter Fertigstellungstermine.

<a name="finanzierung"></a>
## Finanzierung und Kooperation

Der Grundbedarf deckt die bestehenden Dienste und regulären KI-Abos, reicht jedoch nicht für kontinuierliche Entwicklung. Wir suchen verlässlichen Zugang ohne unnötige laufende Mehrkosten.

| Planungsgröße | Monat | Jahr |
| --- | ---: | ---: |
| Grundbedarf | 60 € | 720 € |
| **Erstes nachhaltiges Finanzierungsziel** | **260 €** | **3.120 €** |

Das Ziel umfasst leistungsfähigere KI-Zugänge, Infrastruktur und einen kleinen technischen Puffer. Es garantiert keine unbegrenzte Nutzung. Größere Hardware bleibt gesondert. [Detaillierter Etat mit Preisreferenzen](docs/sponsorship.md#angestrebter-nachhaltiger-finanzierungsbedarf-planungsziel-24122026).

Wir schlagen eine **sechsmonatige, nicht exklusive Pilotkooperation** nach gesonderter Vereinbarung vor: gesponserte KI-Zugänge oder gleichwertige Guthaben; monatliches strukturiertes Feedback und ein Abschlussbericht mit Ergebnissen, Grenzen und Fehlern. Hardware-Leihstellungen, Rechenressourcen und fachlicher Austausch sind ebenfalls willkommen. [Konkretes Kooperationspaket](docs/partner-pilot-de.md). **[Kontakt für Kooperation oder Unterstützung](#kontakt).**

LautFunk arbeitet nicht profitorientiert. Projekteinnahmen fließen wieder in das Projekt. Unterstützung kauft keine positive Bewertung, Berichterstattung, Forschungsergebnisse, Exklusivität oder Zugriff auf private Systeme. Wir behaupten keine bestätigte institutionelle Förderung, medizinische Wirksamkeit oder abgeschlossene Modellbewertung.

## Kontakt

**Kooperation oder Unterstützung:** [info@lautfunk.de](mailto:info@lautfunk.de) (Betreffvorschlag: *LautFunk Accessibility – Kooperation*) · [Öffentliche Kontaktseite und redaktionelle Leitlinien](https://lautfunk.uber.space/impressum/)

**Technisches Feedback:** [GitHub Issues](https://github.com/lautfunk/lautfunk-ai-accessibility/issues) sind öffentlich. Dort können nicht vertrauliche Anregungen zu Dokumentation oder Technik eingebracht werden. Private Daten gehören nicht dorthin.

Redaktionelle Referenz: Sascha und Sarah arbeiten als Redakteure für [TALNEWS](https://www.talnews.de/team6f56e549). LautFunk handelt unabhängig und nicht im Namen von TALNEWS.

[GitHub-Profil](https://github.com/lautfunk) · [Lizenzumfang](docs/licensing.md#deutsch) (das originale synthetische Statusbeispiel verwendet [MIT](examples/status-demo/LICENSE)) · [Richtlinien](AGENTS.md) · [Änderungshistorie](CHANGELOG.md)

[Alle Unterlagen](START-HERE.de.md#dokumentenverzeichnis) · [Englische Startseite](README.md)
