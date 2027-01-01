# Beispiel: Podcast-Schnitt mit KI in REAPER

[Startseite](../README.de.md) · [English](reaper-example.md) · [Übergabe-Vorlage](../templates/handover.de.md)

**Stand 01.01.2027:** Das ist ein geplantes Anwendungsbeispiel. LautFunk hat diesen Ablauf noch nicht getestet. Es gibt keine Messwerte.

## Worum es geht

REAPER ist ein Programm zur Audiobearbeitung. Ultraschall erweitert es um Funktionen für Podcasts.

Ein MCP-Server verbindet eine KI mit einem Programm. Die KI gibt dann nicht nur Tipps, sondern kann einzelne Schritte selbst ausführen. MCP steht für „Model Context Protocol“.

## Warum das Barrieren senken könnte

| Ohne direkte Verbindung | Mit MCP-Server |
| --- | --- |
| Die KI erklärt den Weg durch die Menüs. Der Mensch sucht und klickt. | Der Mensch beschreibt das Ziel. Die KI führt den Schritt aus. |
| Werte von Hand zwischen Chat und REAPER übertragen. | Die KI liest Werte direkt aus dem Projekt. |
| Nach einer Pause selbst nachsehen, was schon erledigt ist. | Die KI kann den Projektstand auslesen und mit der Übergabe vergleichen. |

Ob das im Alltag wirklich hilft, wollen wir prüfen.

## Möglicher Ablauf

1. Eine Kopie des REAPER-Projekts anlegen.
2. Die KI sucht lange Pausen und prüft die Lautstärke. Sie verändert dabei nichts.
3. Die KI schlägt Schnitte und Kapitelmarken vor.
4. Der Mensch hört die Stellen an und entscheidet.
5. Die KI setzt nur die freigegebenen Schritte um.
6. Der geprüfte Stand kommt in die Übergabe.

### So könnte die Übergabe aussehen

Dieses Beispiel ist erfunden:

```markdown
# Übergabe: Schnitt der Beispielfolge

Version: beispielfolge-schnitt-02.rpp (Arbeitskopie)

## Nächster Schritt
Pausen ab Minute 30 suchen und als Liste vorschlagen.

## Erledigt und geprüft
- Pausen bis Minute 30 gekürzt – geprüft mit: angehört, Ergebnis: in Ordnung

## Geändert, aber noch nicht geprüft
- Drei Kapitelmarken gesetzt

## Grenzen
- Nicht verändern: Originalaufnahmen
- Vorher fragen bei: jedem weiteren Schnitt und beim Export
```

Läuft das Kontingent ab, ist klar, wo es weitergeht.

## Welche Software es gibt

- **[ReaperMCP](https://github.com/xDarkzx/Reaper-MCP)** ist ein Projekt anderer Entwickler unter der Apache-2.0-Lizenz. Laut Projektseite kann es unter anderem Marken setzen, Audio schneiden sowie Stille und Lautstärke analysieren. Es gibt weitere MCP-Server für REAPER.
- **[Ultraschall](https://ultraschall.fm/)** hat eine eigene [Programmierschnittstelle](https://github.com/Ultraschall/ultraschall-lua-api-for-reaper). Auf der Projektseite von ReaperMCP wird Ultraschall nicht erwähnt. Ob beides zusammen funktioniert, ist zu prüfen.

Die Nennung ist keine Empfehlung. Es besteht keine Kooperation mit diesen Projekten.

## Was wir vor einem Test klären

- **Sicherheit:** Nur mit Kopien arbeiten. Prüfen, ob sich jeder Schritt rückgängig machen lässt.
- **Datenschutz:** Klären, welche Projektdaten an den KI-Anbieter gehen. Zuerst mit einer Testaufnahme ohne private Inhalte arbeiten.
- **Bedienbarkeit:** Auch Einrichtung und Fehlermeldungen müssen verständlich sein.
- **Messung:** Handgriffe, Korrekturen und Wiedereinstieg festhalten, mit und ohne MCP-Server. Dafür gibt es das [Protokoll für Unterbrechungen](../templates/interruption-log.de.md) und das [Testprotokoll](benchmark.de.md).
