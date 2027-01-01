# Example: LautFunk Podcast Studio

[Home](../README.md) · [Deutsch](podcast-studio.de.md) · [Project portfolio](projects.md) · [Handover template](../templates/handover.md)

**As of 1 January 2027:** Our own development, preview version for Windows. The project is not publicly available yet.

## What this is about

REAPER is an audio editing program. Ultraschall adds podcasting features to it.

LautFunk Podcast Studio helps with post-production. It works with an AI through its own MCP server. MCP stands for “Model Context Protocol”. It lets an AI use selected tools of a program.

## What the AI can and cannot do

| Through MCP, the AI can | The AI cannot |
| --- | --- |
| read tracks, markers and transcripts | cut audio |
| calculate shared pauses | apply text corrections itself |
| suggest text corrections and give reasons | run arbitrary REAPER commands |

A human sees the original and the suggestion, chooses and decides. Accepted text corrections can be undone.

## What has been checked

**Checked with real projects:**

- synchronisation with REAPER and Ultraschall
- local transcription for each speaker
- comparison of chapter markers
- AI correction suggestions through MCP: a first pass is done. The suggestions are still waiting for human review.

**Not accepted yet:**

- Automatic cutting has only been simulated so far.
- The check against the finished mix is still to come.

**Not measured:** We cannot yet say how much time or effort the tool saves.

## Why it could lower barriers

- **Less searching:** Find a passage in the text editor and jump straight to it in REAPER.
- **Less copying:** The AI reads the transcript directly. There is no need to paste it into a chat.
- **Small decisions:** Each suggestion can be accepted or rejected on its own.

Whether this really helps in everyday work is what we want to find out.

## Continuing after a break

After each stage, we record in a handover:

- what is done
- what was tested
- what is still open
- what comes next

A new session starts by reading this handover and comparing it with the actual state. Our [handover template](../templates/handover.md) follows the same principle.

## Privacy

Transcription runs on the user's own computer. For AI proofreading, the connected AI receives text, timings and speaker names, but no audio. If it is a cloud AI, this data may leave the computer.

We do not publish recordings, transcripts or guests' names here.

## Next steps

1. Review the existing correction suggestions.
2. Chapter markers and metadata: by hand, with AI suggestions, or a mix of both.
3. Check automatic cutting on a test copy, with a backup and undo.
