# Beispiel: LautFunk Podcast Studio

[Startseite](../README.de.md) · [English](podcast-studio.md) · [Projektportfolio](projects.de.md) · [Übergabe-Vorlage](../templates/handover.de.md)

**Stand 01.01.2027:** Eigenentwicklung, Vorschauversion für Windows. Das Projekt ist noch nicht öffentlich verfügbar.

## Worum es geht

REAPER ist ein Programm zur Audiobearbeitung. Ultraschall erweitert es um Funktionen für Podcasts.

Das LautFunk Podcast Studio hilft bei der Nachbearbeitung. Über einen eigenen MCP-Server arbeitet es mit einer KI zusammen. MCP steht für „Model Context Protocol“. Darüber kann eine KI freigegebene Werkzeuge eines Programms nutzen.

## Was die KI darf und was nicht

| Die KI kann über MCP | Die KI kann nicht |
| --- | --- |
| Spuren, Marken und Transkripte lesen | Audio schneiden |
| gemeinsame Pausen berechnen | Textkorrekturen selbst übernehmen |
| Textkorrekturen mit Begründung vorschlagen | beliebige REAPER-Befehle ausführen |

Der Mensch sieht Original und Vorschlag, wählt aus und entscheidet. Übernommene Textkorrekturen lassen sich rückgängig machen.

## Was schon geprüft ist

**An echten Projekten geprüft:**

- Abgleich mit REAPER und Ultraschall
- lokale Transkription pro Sprecher
- Vergleich der Kapitelmarken
- KI-Korrekturvorschläge über MCP: Ein erster Durchgang ist erfolgt. Die Vorschläge warten noch auf die menschliche Prüfung.

**Noch nicht abgenommen:**

- Der automatische Schnitt ist bisher nur simuliert.
- Die Kontrolle am fertigen Mix steht noch aus.

**Nicht gemessen:** Wir können noch nicht sagen, wie viel Zeit oder Aufwand das Werkzeug spart.

## Warum das Barrieren senken könnte

- **Weniger suchen:** Im Texteditor eine Stelle finden und in REAPER direkt dorthin springen.
- **Weniger übertragen:** Die KI liest das Transkript direkt. Es muss nicht in einen Chat kopiert werden.
- **Kleine Entscheidungen:** Jeder Vorschlag lässt sich einzeln annehmen oder ablehnen.

Ob das im Alltag wirklich hilft, wollen wir prüfen.

## Weiterarbeiten nach einer Pause

Nach jeder Etappe halten wir in einer Übergabe fest:

- was erledigt ist
- was getestet wurde
- was noch offen ist
- womit es weitergeht

Eine neue Sitzung beginnt mit dem Lesen dieser Übergabe. Danach wird sie mit dem tatsächlichen Stand verglichen. Unsere [Übergabe-Vorlage](../templates/handover.de.md) folgt demselben Prinzip.

## Datenschutz

Die Transkription läuft auf dem eigenen Rechner. Beim KI-Lektorat erhält die verbundene KI Text, Zeitangaben und Sprechernamen, aber kein Audio. Ist es eine Cloud-KI, können diese Daten den Rechner verlassen.

Aufnahmen, Transkripte und Namen von Gästen veröffentlichen wir hier nicht.

## Nächste Schritte

1. Die vorhandenen Korrekturvorschläge prüfen.
2. Kapitelmarken und Metadaten: von Hand, mit KI-Vorschlägen oder gemischt.
3. Den automatischen Schnitt an einer Testkopie prüfen, mit Sicherung und Rückgängig-Funktion.
