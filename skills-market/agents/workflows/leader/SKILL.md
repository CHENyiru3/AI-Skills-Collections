---
name: leader
description: Draft a task brief, a /goal prompt, or parallel assignments when the user wants to delegate work to another agent. Exclude direct implementation, general prompt writing, and handoff-only requests.
license: MIT
metadata:
  version: "1.0.0"
  upstream-repository: "https://github.com/KKKKhazix/khazix-skills"
  upstream-commit: "d7d6b2b20e6372e9be012d57897b7113d49b4f96"
---

# Leader

Write a brief another agent can follow without the original conversation.
Drafting it does not authorize starting agents or doing the assigned work.

## Establish the facts

Read any supplied handoff and check what still holds. Inspect relevant tests,
schemas, designs, and scripts. Run safe, authorized checks to measure the
baseline. Verify that each command does real work. Flag unverified premises
and commands for Task 0.

Ask only about unresolved choices that change scope, acceptance, cost, or
authority. Group them in one round of up to five questions with recommended
defaults. Skip questions when the evidence suffices. Silence grants no permission.

## Write one brief per assignment

1. **Outcome.** Explain why the work matters, what should change, and which
   requirement takes priority if two conflict.
2. **Decisions and assumptions.** Separate requirements from suggestions.
   If the user suggests caching to reduce latency, preserve the latency goal
   and treat caching as a hypothesis unless required. State the cost of a
   wrong assumption.
3. **Boundaries.** Name allowed changes, protected files, and out-of-scope
   actions. Point to existing specifications by path.
4. **Baseline and Task 0.** Give measured results and their sources. Have the
   agent verify prerequisites and untested commands first. If a premise fails,
   record the evidence and continue only with independent work.
5. **Tasks and safeguards.** Order tasks by dependency. Pair each with a check
   and expected result. After three consecutive failures of the same check,
   record the blocker and move to independent work. If results regress,
   undo only the agent's own changes where safe and report what happened.
6. **Completion.** Define two checks. One proves the intended outcome and
   the other confirms the key constraint held. Specify what evidence to
   return, what needs human judgment, and when to stop with partial results.

For implementation, require checks that exercise real behavior and inspect
the result. Reject shortcuts such as skipping tests, weakening assertions,
or mocking the behavior under test. If a check could silently pass, require
a safe, isolated example that fails as expected and passes after restoration.

For research, replace pass/fail targets with a question, a time or source
budget, and dated sources or reproducible observations. Accept a supported
negative finding. Require the best answer and remaining uncertainty at the limit.

For explicitly requested parallel work, give each agent the shared goal,
interfaces, and integration order. Assign each writable path, including shared
files, to one owner. Recheck affected results after integration.

## Deliver and review

Give one usage line and one copyable block per assignment. If the host supports
`/goal`, use it once and respect the host's limit
([4,000 characters for Claude Code](https://code.claude.com/docs/en/goal)).
Otherwise provide plain text. Preserve existing permissions.

When results return for review, rerun the acceptance checks and independently
spot-check likely failure cases. If access is missing, provide a reviewer prompt
and identify what remains unverified. Report the verdict, evidence, gaps, and
next step in five lines or fewer.

## Work with `$handoff`

For longer assignments, have the agent resume from existing progress notes.
If project logs are in scope, update `PROGRESS.md` after milestones and create
`BLOCKED.md` only for actual blockers.

Use `$leader` together with `$handoff` for an explicit session transfer. Finish
the brief first. Then use `$handoff` to pass on the brief, verified progress,
blockers, and next action. Follow its file and privacy rules, return the
verified path, and stop.

If a session switch is planned but a transfer has not been requested, deliver
the brief and ask, “Should I use `$handoff` to pass this brief and the verified
state to the next agent?” A brief alone needs no handoff file.
