# Example: podcast editing with AI in REAPER

[Home](../README.md) · [Deutsch](reaper-example.de.md) · [Handover template](../templates/handover.md)

**As of 1 January 2027:** This is a planned use case. LautFunk has not tested this workflow yet. There are no measurements.

## What this is about

REAPER is an audio editing program. Ultraschall adds podcasting features to it.

An MCP server connects an AI to a program. Instead of only giving advice, the AI can carry out individual steps itself. MCP stands for “Model Context Protocol”.

## Why it could lower barriers

| Without a direct connection | With an MCP server |
| --- | --- |
| The AI explains the way through the menus. The person searches and clicks. | The person describes the goal. The AI carries out the step. |
| Values are copied by hand between the chat and REAPER. | The AI reads values directly from the project. |
| After a break, the person has to find out what is already done. | The AI can read the project state and compare it with the handover. |

Whether this really helps in everyday work is what we want to find out.

## Possible workflow

1. Make a copy of the REAPER project.
2. The AI looks for long pauses and checks the loudness. It changes nothing.
3. The AI suggests cuts and chapter markers.
4. A human listens to those passages and decides.
5. The AI carries out only the approved steps.
6. The verified state goes into the handover.

### What the handover could look like

This example is fictional:

```markdown
# Handover: editing the sample episode

Version: sample-episode-edit-02.rpp (working copy)

## Next step
Find pauses after minute 30 and suggest them as a list.

## Done and verified
- Shortened pauses up to minute 30 – checked with: listening, result: fine

## Changed but not yet verified
- Added three chapter markers

## Boundaries
- Do not change: original recordings
- Ask first before: any further cut and the export
```

If the quota runs out, it is clear where to continue.

## Available software

- **[ReaperMCP](https://github.com/xDarkzx/Reaper-MCP)** is a project by other developers under the Apache 2.0 license. According to its project page, it can set markers, edit audio and analyse silence and loudness, among other things. Other MCP servers for REAPER exist.
- **[Ultraschall](https://ultraschall.fm/)** has its own [programming interface](https://github.com/Ultraschall/ultraschall-lua-api-for-reaper). The ReaperMCP project page does not mention Ultraschall. Whether the two work together remains to be tested.

Naming these projects is not an endorsement. We have no partnership with them.

## What we will clarify before a test

- **Safety:** Work on copies only. Check that every step can be undone.
- **Privacy:** Find out which project data is sent to the AI provider. Start with a test recording that contains nothing private.
- **Usability:** Setup and error messages have to be understandable too.
- **Measurement:** Record manual steps, corrections and the effort to resume, with and without the MCP server. The [interruption log](../templates/interruption-log.md) and the [test protocol](benchmark.md) are there for this.
