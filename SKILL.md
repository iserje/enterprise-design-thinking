---
name: enterprise-design-thinking
description: Use IBM Enterprise Design Thinking to define or assess an outcome for someone using or operating a system. Apply it when a workflow changes, a user need is uncertain, or a team requests a Hill or Playback.
---

# Enterprise Design Thinking

Start with the decision facing the team. What will someone be able to do after this change, and what evidence would make us choose a different approach? Use the smallest activity that helps answer that question. For routine maintenance with an established outcome, continue the ordinary engineering workflow.

## Frame the problem

When the brief starts with a business target or a proposed feature, write one sentence describing the person, the obstacle in their current task, and its consequence. Keep explicit delivery constraints alongside it. If the obstacle is unclear, use the Five Whys to trace it back to a human need. Stop where evidence runs out and turn that link into a research question. A subject expert can explain the domain; identify which claims still need observation of the person doing the work.

## Observe, reflect, make

**Observe.** Describe one real task from trigger to outcome. Identify who performs it, where they encounter difficulty, and what they do today. Cite the ticket, observation, support case, or other source behind each consequential claim. A feature request establishes what someone asked for; its underlying motivation may still be a hypothesis.

**Reflect.** Express the intended outcome as a Hill in one sentence: who needs to accomplish what, and what improvement would matter to them? Preserve explicit product constraints. Label proposed targets and unknown baselines. If two plausible explanations point to different designs, identify the observation that would distinguish them.

When several approaches are plausible, diverge before choosing: consider how people who perform, support, or depend on the task might frame it differently. Label inferred perspectives as assumptions. Converge by comparing options against the Hill, constraints, and cost of learning. Record the trade-off that determined the choice.

**Make.** Choose an artifact that exposes the uncertain decision. For example, if an analyst needs to explain a cost increase, show a sample report and ask them to trace the increase to a charge they could investigate. A totals check establishes arithmetic accuracy. Watching the analyst choose and explain their next action provides evidence about the workflow. In planning mode, use a scenario or plan artifact within the authorized scope.

Before trying the artifact, state which observation would lead you to revise it. After feedback, identify what surprised you, change the relevant part, and test that assumption again if it still matters. For a planning-only task, describe the next experiment and leave its execution with the authorized owner.

## Playback and handoff

For a Playback, tell the before-and-after story, show the artifact, and ask a question whose answer could change the decision. Invite a real Sponsor User’s perspective through the team’s authorized process. Identify other affected roles when their needs conflict. At kickoff, use the Playback to agree on the problem. During delivery, show the changed experience and ask what still gets in the way. Record feedback with its source, the resulting decision, and who will follow through. If no session has happened, label the question pending. Never attribute simulated reactions to real people.

Carry the Hill, evidence references, open assumption, and observable acceptance check in the existing handoff. Tailor your contribution to the active role:

- **Planning:** Define the scenario and expected outcome. Propose the cheapest way to learn what matters before committing to a design.
- **Critic:** Ask whether the acceptance check could pass while the person still fails at their task. If so, describe that failure and the smallest correction. Use the existing verdict criteria.
- **Agent:** Exercise the approved scenario on the implemented change. Record what happened and whether the evidence came from a test, a demonstration, or an observed user.
- **Reviewer:** Compare that evidence with the Hill for the exact snapshot. Name the conclusion it supports and any decision-critical gap. Pending feedback warrants a blocker only when the decision requires it and the existing verdict criteria are met.

## Choose an activity

Use the [toolkit activity guide](references/toolkit.md) when a decision calls for a specific exercise. For example, when a handoff is unclear, map the current workflow; when a proposed fix is uncertain, test that handoff on a prototype. Pass the observation, unresolved question, and decision into review. A simulated walkthrough can expose a design hypothesis; record participant evidence only when someone actually took part.

## Offline reading

Start with the bundled activity guide. For workshop details, look in `references/local/` for the activity or brief by its lowercase, hyphenated title (for example, `references/local/research-plan.md`). When present, cite the source title and page heading from the local extract. These files contain slide text; use the original PDF when an exercise depends on a diagram or template layout. When an extract is absent, use the bundled guidance and identify any source-specific detail that still needs verification.

[IBM framework](https://www.ibm.com/training/enterprise-design-thinking/framework) · [IBM toolkit](https://www.ibm.com/training/enterprise-design-thinking/toolkit)
