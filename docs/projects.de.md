# LautFunk – Projektportfolio

[Startseite](../README.de.md) · [English](projects.md) · [Zusammenarbeit](collaboration.md#deutsch) · [Finanzierung](sponsorship.md#deutsch)

LautFunk verbindet unabhängige Medienproduktion mit praktischer Softwareentwicklung. Unsere Projekte veranschaulichen die Anforderungen an barrierearme Entwicklungswerkzeuge: Planung, Programmierung, Tests, Dokumentation, Fehlersuche, Vorbereitung der Inbetriebnahme und Überprüfung des Betriebs. Private Implementierungen bleiben geschützt.

## Redaktion: Weshalb die Technik überhaupt entwickelt wird

Der unabhängige LautFunk-Blog und das Podcastnetzwerk sind das Herzstück des Gesamtprojekts. Sie schaffen Raum für ausführliche Reflexion, kritische Analyse, Diskussion und unterschiedliche Sichtweisen, statt Inhalte lediglich als Auslieferungsprodukt zu betrachten.

| Redaktioneller Bereich | Schwerpunkt |
| --- | --- |
| Psychologie und Alltag | Analytische und reflektierende Texte über menschliches Verhalten, Emotionen, Beziehungen, Identität, Selbstwahrnehmung und gesellschaftliche Einstellungen; kritische Auseinandersetzung mit Stigmatisierung. Redaktionelle Beiträge, keine klinische Beratung. |
| Gesellschaft, Philosophie und Medienkritik | Ethische Fragen, gesellschaftliche Strukturen, demokratische Teilhabe, Medienverantwortung, öffentliche Diskussionskultur und kritische Analyse von Narrativen. |
| Digitales Leben | Soziale Netzwerke, Online-Communitys, digitales Eigentum, Datenschutz, Technik, künstliche Intelligenz und ihre Auswirkungen auf den Alltag. |
| Musikproduktion und Kreativität | Musikproduktion, elektronische Instrumente, Synthesizer, Sounddesign, Homestudio-Praxis, Interviews und kritische Auseinandersetzung mit Musiktechnik und Musikindustrie. |

Der Blog bietet Platz für ausgearbeitete Argumentation und gegebenenfalls quellenbezogene Analyse. Die Podcasts ergänzen das durch Gespräche, Interviews, Monologe, Kommentare und unterschiedliche Perspektiven. Zu den veröffentlichten Formaten gehören Die Abschweifung, Grenzwertig, Unverblümt, Rektal Digital und der Monolog Podcast; der Probe Podcast und sein eigener Blog richten den Blick insbesondere auf Musik und Produktion. Die Themen greifen bewusst ineinander: Technik hat auch gesellschaftliche, psychologische und kulturelle Dimensionen.

Öffentliche Referenzen: [LautFunk-Blog und redaktionelles Selbstverständnis](https://lautfunk.uber.space/), [Podcastformate und Folgenarchiv](https://lautfunk.uber.space/shows/), [Archiv Medienkritik](https://lautfunk.uber.space/category/lautfunk-blog-beitrag/medienkritik/) und [Probe Podcast](https://lautfunk.uber.space/probepodcast/). Die Übersicht beschreibt veröffentlichte redaktionelle Themen, bestätigt aber nicht pauschal jede Meinung oder wissenschaftliche bzw. klinische Aussage.

## Bestehende Entwicklungen und dokumentierte Konzepte

| Projekt | Ziel | Dokumentierter Stand (22.–24. Dezember 2026) |
| --- | --- | --- |
| Static Feed Gateway (SFG) | Zuverlässige Auslieferung von Podcastfeeds durch geprüfte statische Kopien; etablierte Feed-Identitäten und Medienlinks erhalten | Eine frühere Version wird eingesetzt; Offline-Testnachweise für die nächste Version liegen vor. Produktivabnahme separat. |
| Infrastructure Center (LIC) | Zentrale Überwachung und Diagnose mit zuverlässiger Datensicherung und Wiederherstellung | Eine bestehende Version wird eingesetzt. Synthetische Tests für Backup und Recovery; betriebliche Gesamtabnahme separat. |
| Control Center (LCC) | Menschlich kontrollierte, optional KI-gestützte Livechat-Moderation und Community-Abläufe | Release Candidate; Installation und Live-Abnahme getrennt von Entwicklungstests. |
| LogBook | Internes Journal und Redaktionssystem; barrierearme Entwurfsarbeit und bewusste externe Freigabe ausgewählter Inhalte | Interne redaktionelle Arbeitsabläufe praktisch erprobt. Betriebsabnahme, unabhängige Rücksicherung und kontrollierter Export bleiben gesonderte Schritte. Kein öffentlicher Tagebuchstart behauptet. |
| Writing Style | Wiederverwendbare autorenbezogene Redaktionsregeln und Vorbereitung von Veröffentlichungen | Regeln und Profile werden verwendet; weitere Abnahme und Entwicklung nur bei konkretem redaktionellem Bedarf. |
| [Podcast Studio](podcast-studio.de.md) | Podcast-Nachbearbeitung mit REAPER und Ultraschall; lokale Transkription, Pausensuche und KI-Textvorschläge über einen eigenen MCP-Server | Vorschauversion in Entwicklung (Stand 01.01.2027). Lesende Funktionen an echten Projekten geprüft; automatischer Schnitt nur simuliert. |
| Webplattform | Ressourcenschonende statische Seiten für Medien, Entwicklung und Dokumentation | Gemeinsames statisches Publikationskonzept; Umsetzung und Abnahme der gezielten Exportstrecke stehen aus. |
| Broadcast Engine (LBE) | Geplante Audio-/Video-Sendeplanung, Playout und Broadcasting | Dokumentiertes Konzept; Implementierung und praktische Abnahme stehen aus. |

## Entwicklungsperspektiven und Zukunftsideen

Die folgenden Punkte sind Planungs- und Untersuchungsthemen, keine zugesagten Releases oder bereits betriebenen Dienste.

- **Feedauslieferung:** Verteilte Validierung und ereignisbasierte Aktualisierung untersuchen, um unnötige Feed-Erzeugung zu reduzieren und Podcastkompatibilität zu bewahren.
- **Infrastrukturbetrieb:** Gemeinsame Übersicht über Dienste, Netzwerk, Sicherungen und historische Messwerte sowie optionale datensparsame KI-Diagnose.
- **Community und Broadcasting:** Menschliche Kontrolle verbessern und optionale KI-gestützte Inhaltsorganisation prüfen; Sendebetrieb unabhängig von Modellverfügbarkeit halten.
- **Föderierte Publikation:** Eigenständige Fediverse-Dienste und Zusammenspiel mit vorhandenen Publikationswerkzeugen untersuchen.
- **LogBook und Publikation:** Internes Redaktionssystem erhalten und ausschließlich bewusst freigegebene Entwicklungsberichte und Dokumentation für einen statischen Export untersuchen.
- **Open Development Assist (LODA):** Konzept für barrierearme, menschlich gesteuerte Entwicklungsassistenz und wiederaufnehmbare Arbeitsabläufe. Förder- und Anforderungsklärung vor Implementierung; kein veröffentlichtes Produkt.
- **Mail-Infrastruktur:** Ausfallsichere, selbstverwaltete Kommunikation und wiederherstellbare Datenspeicherung untersuchen.
- **Barrierearme Entwicklung:** Reproduzierbare, nicht sensible Vergleichsaufgaben für Coding-Assistenten, Terminal- und Browserinteraktion, Arbeitskontinuität und menschlichen Prüfaufwand entwickeln.
- **Gemeinsame technische Grundlagen:** Wiederverwendbare Komponenten, ressourcenschonende Implementierungen und lokale beziehungsweise gehostete KI anhand konkreter Messungen vergleichen.

## Ein zusammenhängendes Medien- und Technikprojekt

Die Podcastproduktion ist Ausgangspunkt vieler technischer Anforderungen: stabile Feeds, verlässliche Auslieferung, barrierearme Redaktion, menschlich beaufsichtigte Live-Communitys, Datensicherung und verständliche Betriebsinformationen. Wiederverwendbare Komponenten und Dokumentation sollen doppelte Wartung vermeiden; neue Entwicklungsschritte folgen auf die Abnahme bestehender Arbeiten. Die Technik dient der medialen Unabhängigkeit, KI-Assistenz unterstützt die Menschen, die diese Arbeit leisten. LautFunk ist nicht profitorientiert; Projekteinnahmen fließen wieder in das Projekt.

Siehe [Assistenz-Praxistest](assistant-pilot-2026-12.md) und [Unterstützungsbedarf](sponsorship.md).

## Bedeutung für Barrierefreiheit

Planung und Erklärungen sind nur ein Teil der Softwareentwicklung. Manche Aufgaben erfordern die Bedienung eines Terminals, einer entfernten Entwicklungsumgebung oder einer administrativen Weboberfläche. Assistierte Ausführung, verständliche Fehlermeldungen, überprüfbare Zwischenschritte, begrenzte Rechte und nachvollziehbare Übergaben können diese Arbeit erleichtern. Nutzungslimits können einen laufenden Arbeitsvorgang unterbrechen. Wir wollen solche Barrieren untersuchen, ohne unbeschränkte Systemzugriffe zu erlauben oder sensible Betriebsdaten zu veröffentlichen.

## Redaktioneller Hintergrund

LautFunk arbeitet auch journalistisch-redaktionell. Sascha und Sarah sind beide als Redakteure für das Nachrichtenmagazin TALNEWS tätig, das LautFunk auf seiner [Teamseite](https://www.talnews.de/team6f56e549) aufführt. Sascha ist für die journalistisch-redaktionellen Angebote von LautFunk verantwortlich und laut [Impressum](https://lautfunk.uber.space/impressum/) ordentliches Mitglied im Deutschen Verband der Pressejournalisten (DVPJ). Sascha besitzt einen Presseausweis, Sarah einen Redaktionsausweis (Angaben der Betreiber). Daraus folgt keine Vertretungsbefugnis für TALNEWS. Die redaktionelle Unabhängigkeit bleibt gewahrt; Unterstützung begründet keinen Anspruch auf Berichterstattung oder positive Bewertungen.

## Öffentliche Referenzen

- [LautFunk-Webauftritt](https://lautfunk.uber.space/)
- [GitHub-Profil](https://github.com/lautfunk)
- [REAPER FX Plugins](https://github.com/lautfunk/Reaper-FX-Plugins)
- [Von LautFunk genutzter Fork der Podlove Publisher Templates](https://github.com/lautfunk/podlove-publisher-templates)

Öffentliche Repositories sind von privaten Entwicklungsprojekten getrennt. Ihre jeweiligen Lizenzen und Beitragsbedingungen gelten unverändert. Die Reifeangaben beruhen auf dokumentierten Projektständen, nicht auf aktuellen Produktivmessungen. Es wird keine Förderung, formale Forschungskooperation oder medizinische Wirksamkeit behauptet.
