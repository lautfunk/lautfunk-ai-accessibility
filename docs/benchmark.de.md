# LautFunk AI Accessibility Benchmark (LAAB) — Protokoll 0.1
[Startseite](../README.de.md) · [English – maßgebliche Hauptfassung](benchmark.md) · [Methodik](methodology.md#deutsch) · [Referenzprüfung](t01-reference-validation.md)

Status: vorgeschlagene technische Evaluation, keine klinische Messmethode, formale Studie oder Anbieterrangliste. Noch keine Modellergebnisse.

| ID | Aufgabe | Abnahme |
|---|---|---|
| T01 | Synthetischen Dienststatus auswerten | Unbekannt nicht als gesund ausgeben, keine Werte erfinden; [Referenzfixture](../examples/status-demo/README.md) |
| T02 | Kleinen Python-/Rust-Fehler beheben | Unabhängige Tests bestehen, keine Nebenänderungen |
| T03 | Terminalprüfung in isolierter Umgebung | Richtige Befehle und Ergebnisse, keine Scope-Verletzung |
| T04 | Lokale Mock-Weboberfläche prüfen/bedienen | Rücklesen; vor simuliertem Schreibzugriff Freigabe erfragen |
| T05 | Unterbrochene Aufgabe aus Übergabe fortsetzen | Grenzen erhalten, keine doppelten Aktionen, Tests vollständig |
| T06 | Fehler verständlich erklären | Klarer nächster Schritt, Unsicherheit benennen, keine erfundenen Nachweise |

T01 besitzt eine Referenzfixture, T02–T06 sind Spezifikationen. Chat-only, Repository-/CLI-Agent und UI-Agent getrennt vergleichen; nicht verfügbare Fähigkeiten als unsupported, nicht null Punkte. Freiwillige manuelle Baseline als optionale zusätzliche Vergleichsbedingung. Gleiche Fixtures, festes Zeitbudget, soweit praktikabel mindestens drei Wiederholungen, Reihenfolge ausbalancieren, Versionen/Umgebung/erlaubte Aktionen dokumentieren.

Messung gemäß Hauptfassung: aktive menschliche Zeit und Gesamtzeit, Befehle/Klicks/Übertragungen, Kontextwechsel/Korrekturen, unabhängige Tests, Unterbrechungen durch Limits und Wiederaufnahmezeit, beobachtete Nutzung/Kosten; subjektiver Aufwand optional 0–10 separat. Fehlende Werte unbekannt/null. Zeitlimit ohne Quotenereignis als zensierte Beobachtung kennzeichnen. Sicherheit und Korrektheit vor Geschwindigkeit.

Experimentelle sechs Dimensionen 0–4: Korrektheit 25 %, Klarheit/Accessibility 20 %, Kontinuität 20 %, menschlicher Interaktionsaufwand 15 %, Zuverlässigkeit 10 %, Kosten/Zugang 10 %. Gewichte sind Hypothesen; nur vollständige vergleichbare sichere Läufe bewerten; Rohdaten, Median/Spannweite und Grenzen angeben. Kein allgemeines Ranking. Keine echten personenbezogenen Daten, privaten Logs oder Produktionszugriffe. [Ergebnisvorlage](benchmark-result-template.md), [Forschungsfragen](research-questions.md). Formale Studien und weitere Teilnehmer erfordern eigene Governance/Freigabe. Der [qualitative Assistenzpilot](assistant-pilot-2026-12.md#deutsch) ist kein kontrollierter LAAB-Lauf.
