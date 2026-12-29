---
layout: guide
title: "A Spec Kit alternative for existing codebases"
heading: "Looking for a Spec Kit alternative for a codebase you already have?"
eyebrow: "Comparison"
description: "Spec Kit supports existing projects, but on purpose it does not reconstruct what your code already does. When that is the thing you need, here are the options, including Archflow, and when to stay with Spec Kit."
permalink: /compare/spec-kit-alternative/
last_checked: "2026-12-11"
image: "/assets/video/studio-onboard-poster.jpg"
image_width: 1152
image_height: 720
---

Spec Kit is GitHub's spec-driven development toolkit, MIT-licensed, with around 155,000 stars. If you
searched for an alternative because you have an existing codebase, the first honest thing to say is
that you may not need one. Spec Kit has an official guide for exactly that case. What it will not do,
deliberately, is reconstruct the system you already have. Whether that matters depends on your repo.

*Spec Kit details below come from its README and its "existing projects" guide, read in November and
December 2026. It changes often. Verify before you quote me. I wrote Archflow, so weigh my side of
this accordingly.*

---

## What Spec Kit does with an existing project

Spec Kit's existing-projects guide opens with: *"You do not need to recreate an existing system from
specifications before using Spec Kit."* The path it describes:

1. Commit or stash your work, branch, and run `specify init --here --force --integration <key>` from
   the repository root. `--force` is needed for a non-empty directory and may replace files at the
   paths Spec Kit manages, so review the diff.
2. Run the constitution command with principles that are already true for your team, using your
   README, architecture decisions, contribution guide and CI configuration as evidence. The guide
   warns: *"Do not invent standards merely to fill the constitution template."*
3. Pick a bounded first change and run it through specify, clarify, plan, tasks, analyze, implement
   and converge.
4. Decide how specs will age: frozen per feature, a living `spec.md`, or reconciled as you learn.

Both `/speckit.specify` and `/speckit-specify` spellings appear in its docs; which one you type
depends on the integration you installed.

The key design choice is in two sentences from that guide. `init` *"does not rewrite your application
or infer specifications for existing behavior."* And the new spec *"defines the change you intend to
make, not a retroactive specification of every existing behavior."* The codebase stays
implementation context, read when a change needs it.

---

## When that is exactly right

- **You know the codebase.** You or your team can state its principles, so a good constitution takes
  an afternoon, not an investigation.
- **The work is a series of bounded changes.** A CSV export, a new endpoint, a migration slice. Each
  one gets a spec, a plan and tasks, and you never need a model of the whole system.
- **You want GitHub's toolkit.** It has the community, the integrations and the documentation, plus
  extensions for bug fixing and idea assessment.

If that is you, stay with Spec Kit. An alternative would add structure you do not need.

---

## When you need something else

Spec Kit's approach gets harder when nobody can write the constitution from memory: an inherited
repo, a prototype that became the product, a codebase where the docs stopped matching the code a
year ago. Then the missing step is the one Spec Kit leaves out on purpose, finding out what the
system already is before you change it.

You have three options.

**1. Stay on Spec Kit and add a brownfield extension.** The community Brownfield Bootstrap extension
adds `scan` (read-only analysis of structure, stack and architecture), `bootstrap` (a tailored
constitution, templates and `AGENTS.md`), `validate`, and `migrate`, which writes reverse-engineered
specs for existing features. It is listed as a community extension, "independently maintained", not
part of GitHub's project. There is also an open proposal in the Spec Kit repository for a similar
bootstrap command. If you like Spec Kit's workflow, try this first.

**2. Do the archaeology yourself.** Write the constitution and a short architecture note by reading
the code, with an agent's help. It is slow, but you end up understanding the system, and Spec Kit
works well from there.

**3. Use a framework that reconstructs the system first.** That is what Archflow is built around,
and the rest of this page is about it.

---

## What Archflow does instead

`/archflow:onboard` is the first command you run on an existing repository, and it reads before it
plans. It runs nine analysis passes in three dependency layers:

- **Layer 1:** a codebase audit, a deep-dive on any docs you already have, a design-system
  extraction, and a route and API extraction, in parallel.
- **Layer 2:** `product-strategist` writes the project context; `ux-designer` and
  `api-contract-architect` build on it.
- **Layer 3:** `dsl-generator` produces a styled component spec; `feature-planner` produces the
  roadmap, backlog and release files.

Then it **reconciles the work you have already shipped into a shipped release**, so your history is
filled in rather than empty, and it can import tickets from Jira, Notion or Linear via MCP in the
same pass. You get a gap report of what it could not reconcile. Nothing is written until you approve
it, and everything lands in `.archflow/` in the repo, so the next person who clones it gets the plan.

From there the API contract it extracted is binding: the frontend and backend agents both build
against it, and QA verifies against it. The [onboarding guide]({{ site.baseurl }}/guides/existing-codebase/)
walks through a run.

**The honest trade-off:** that is more up front than Spec Kit asks of you. A slower first run, more
files to review and more files to keep true. If your repo is well understood, that cost buys little.

---

## Side by side

| | Spec Kit | Archflow |
|---|---|---|
| Licence | MIT | MIT |
| Backed by | GitHub | One maintainer |
| Community | ~155,000 stars | 29 stars |
| Existing code, first step | `specify init --here`, then a constitution you write from evidence | `/archflow:onboard`: nine passes that reconstruct the system |
| Specs for existing behaviour | Not inferred, by design; a community extension can reverse-engineer them | Reconstructed into a contract, design system, roadmap and release history |
| Unit of work | One feature: spec, plan, tasks, implement | A release of stories with acceptance criteria |
| API contract | Per-feature plan | One binding contract for the whole system |
| Unattended runs | Not covered in its README | `/archflow:autopilot`, see [running Claude Code overnight]({{ site.baseurl }}/guides/run-claude-code-overnight/) |
| Visual workspace | None in the README | Studio (beta), local |

---

## How do I try Archflow?

From your project root:

```
npx archflow@latest install
```

Then, in your coding agent:

```
/archflow:onboard
```

It reads, analyzes and proposes; nothing is written until you approve it. The fair test is to run it
on the repo you were about to write a Spec Kit constitution for, and compare what it finds with what
you would have written.

---

*See also: [Archflow vs GSD]({{ site.baseurl }}/compare/archflow-vs-gsd/) ·
[Archflow vs BMAD-METHOD]({{ site.baseurl }}/compare/archflow-vs-bmad/) ·
[Taking a prototype to production]({{ site.baseurl }}/guides/prototype-to-product/)*

---

*Archflow is MIT and is built with itself — `.archflow/` is in its own repository.*
