# How we work with AI

<a name="deutsch"></a>
[Home](../README.md) · [Deutsch](methodology.de.md) · [Handover template](../templates/handover.md) · [Test protocol](benchmark.md)

A human sets the goal, checks the result and decides. The AI supports the work in between.

## The workflow

1. **Set the goal.** Sascha describes what should work in the end and what must not change.
2. **Read the current state.** The AI reads the valid instructions and the current state. What has already been verified is not repeated.
3. **Work in small steps.** Every change is manageable and clearly limited.
4. **Check straight away.** Tests show whether the change works. If the result is unclear, we stop instead of repeating blindly.
5. **Approve.** Before anything changes in running services, a human decides.
6. **Write a handover.** We record the state, open points and next step.

## How we protect our systems

- The AI only gets the permissions it needs for the task.
- We try new things separately from running services.
- We keep a way back to the previous state.
- Public examples use invented data.

Being able to read these documents does not give anyone access to private projects.

## How we compare tools

All tools get equivalent tasks without private data. We assess separately:

- Is the result correct?
- Is the explanation clear?
- How much does a person still have to do?
- How easy is it to resume?
- How reliable and safe is the tool?
- What does it cost?

We also record failed attempts, along with tool versions and settings. Details are in the [test protocol](benchmark.md).
