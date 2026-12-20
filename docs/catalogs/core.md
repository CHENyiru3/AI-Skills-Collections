# Core and Research Workflow Skills

This catalog covers the 9 active skills under `skills-market/core/`.

| Skill | Category | Focus |
| --- | --- | --- |
| [`auto-evolve`](../../skills-market/core/dev/auto-evolve/SKILL.md) | dev | Apply verified lessons from the current conversation to matching installed skills and sync the changes to this collection |
| [`first-principles-thinking`](../../skills-market/core/research/first-principles-thinking/SKILL.md) | research | Evaluate a research or design decision from explicit premises, competing explanations, and tests that could change the conclusion |
| [`research-sparring-partner`](../../skills-market/core/research/research-sparring-partner/SKILL.md) | research | Critique research ideas, weigh evidence and competing explanations, and design experiments that inform decisions |
| [`scientific-brainstorming`](../../skills-market/core/research/scientific-brainstorming/SKILL.md) | research | Generate, challenge, or compare candidate scientific research directions with explicit assumptions and evidence limits |
| [`scientific-coding-governance`](../../skills-market/core/research/scientific-coding-governance/SKILL.md) | research | Preserve scientific intent and meaningful results while implementing or debugging research analyses within an agreed scope |
| [`security-audit`](../../skills-market/core/security/security-audit/SKILL.md) | security | Audit Python source, dependency vulnerabilities or secret exposure, or implement requested security checks |
| [`skill-creator`](../../skills-market/core/dev/skill-creator/SKILL.md) | dev | Create or update a self-contained agent skill, design requested skill evaluations, or improve trigger precision |
| [`skill-cutter`](../../skills-market/core/dev/skill-cutter/SKILL.md) | dev | Critically audit or explicitly trim an existing agent skill to its behavioral core, including narrowing over-broad trigger metadata |
| [`socratic-tutor`](../../skills-market/core/learning/socratic-tutor/SKILL.md) | learning | Teach a topic through a diagnostic, one question at a time, spaced review, and a final assessment |

## Auto Evolve

Run `$auto-evolve` after a useful correction or a verified fix. It selects the
relevant installed skills, checks for existing guidance, and publishes only
reusable changes to this public collection. It verifies the installed copies
against the published changes. Running it again with no new lesson makes no
new commit.

Use `$auto-evolve preview` for a read-only review, or name a skill to limit
the update. For example, `$auto-evolve only update research-story` restricts
the review to that skill. The installation helper uses Git, Python 3 and PyYAML.

## Credits

Socratic Tutor comes from [Jane Street's agent skills](https://github.com/janestreet/agent_skills/tree/7c6715c29548a3b39d4a9545c698ee4fd17a7213/socratic-tutor). Its [MIT license](../../skills-market/core/learning/socratic-tutor/LICENSE.md) accompanies the import. Version 1.0.0 is the collection's baseline.
