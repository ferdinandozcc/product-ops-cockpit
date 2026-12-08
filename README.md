# Product Ops Cockpit

![Product Ops Cockpit, crisis week: governance scorecard computed from the portfolio state](hero.png)

The weekly governance rhythm of a lean, data-driven PMO, as an interactive prototype: intake, stage gates with decision rights, a steering forum that tracks decisions to closure, dependencies and releases with customer impact, stakeholder commitments, and a leadership update drafted from the live state, with an AI agent layer where agents propose and a person approves.

**Live demo:** https://ferdinandozcc.github.io/product-ops-cockpit/
**Companion repo:** [pmo-data-foundation](https://github.com/ferdinandozcc/pmo-data-foundation) ([live](https://ferdinandozcc.github.io/pmo-data-foundation/)), the PMO system underneath: data model and metrics, forecasts, capacity by team, skill and work stream, decision rights for a matrix, planning scenarios, early warning, release plan, AI impact and a 120-day plan.

*Fictional core-insurance software vendor, sample data only.*

[![End-to-end tests](https://github.com/ferdinandozcc/product-ops-cockpit/actions/workflows/e2e.yml/badge.svg)](https://github.com/ferdinandozcc/product-ops-cockpit/actions/workflows/e2e.yml)

## If you have 5 minutes

| Look at | Why it matters |
|---|---|
| [Crisis week, Stakeholders tab](https://ferdinandozcc.github.io/product-ops-cockpit/#crisis/stakeholders) | A dependency slips; the cockpit shows which customer commitments are now at risk and whether each stakeholder was told before they found out. |
| [Steering forum](https://ferdinandozcc.github.io/product-ops-cockpit/#crisis/steering-forum) | Every decision ends in an action with an owner and a date; time to decision is measured, so the forum can't quietly stall. |
| [Agents](https://ferdinandozcc.github.io/product-ops-cockpit/#crisis/agents) | Agents propose, a person approves, and every approval is logged. The same rule as the [grounded steering pack](https://github.com/ferdinandozcc/pmo-data-foundation#if-you-have-5-minutes). |
| [`tests/test_e2e.py`](tests/test_e2e.py) | 45 browser tests in CI: every tab in every scenario renders with zero console errors, deep links, the weekly simulation, and phone width. |

## Why two repos

One PMO, two halves that link to each other:

| | pmo-data-foundation | Product Ops Cockpit |
|---|---|---|
| Question it answers | What do the numbers say, who decides what, and what's the plan? | What happens in the forum this week, and who is kept informed? |
| Content | Data model, metrics, forecasts, capacity by team, skill and work stream, decision rights, OKR planning and trade-off scenarios, early warning and RAID drafts, release plan, AI impact, first 120 days | A week simulated (calm, crisis, release, planning), intake, gates, the steering forum with time to decision, commitments register and stakeholder pulse, meeting budget, leadership update, agent approval log |
| Rhythm | Rebuilt on every change by CI; feeds the forums | Run every week by the PMO and the forum |

The foundation decides what goes into the forum; the cockpit shows the forum keeping its promises.

## What it does

- **Governance scorecard** (12 tiles) computed from the portfolio state: objectives, capacity, dependencies on time, release readiness, value reviews, intake readiness, forum actions on time, at-risk commitments already communicated, requests answered, stakeholder pulse, leadership update, decisions stuck in the forum.
- **Portfolio radar** that flags stalled initiatives and late dependencies.
- **Intake**: one front door, five fields (problem, objective, expected value, effort, owner) before anything is scored.
- **Stage gates with guards and decision rights**: nothing moves to Build without an objective, net capacity and a baseline; the forum prioritises and decides capacity trade-offs, Engineering Managers assign people, Product and Engineering own go/no-go.
- **Steering forum**: the agenda builds itself from open decisions; every decision ends in an action with an owner and a date, tracked to closure; time to decision is measured.
- **Dependencies and releases**: need date vs forecast date for every cross-team dependency, release readiness, and the **customer implementations that depend on each release**, so a slip is communicated to insurers the same week.
- **Stakeholders**: who needs what from the PMO, a **commitments register** (what was promised, to whom, confidence this week vs last, told or not) and a quarterly **stakeholder pulse**: do you trust the numbers, do you know what was decided and why, how much time does the PMO cost you.
- **Operating rhythm**: the cadence of forums with inputs and outputs, a **meeting budget** (time the PMO adds vs status meetings it retires), reports retired, templates in use and the training plan for data and AI literacy.
- **Leadership update** drafted from the state; a person approves before it goes out.
- **Agent layer**: portfolio watcher, dependency watcher, commitment guard and update drafter in the demo, each with an eval target, reading aggregated data only, with an **approval log** of who approved what and when.
- **Under the hood**: data sources mapped to Jira, Confluence, Git and CI/CD, finance and time tracking, Power BI; the domain model and its state machines.

Four scenarios (calm week, crisis, release week, quarter planning) and a "Simulate the week" button show how the cockpit reacts as the state changes.

## How it's built

A single self-contained HTML file. No build step, no dependencies, no external calls. A small domain model (initiatives, dependencies, releases, decisions, actions, commitments, intake items, requests) and three state machines drive everything, so the scorecard is correct by construction.

## Honest scope

This is a **prototype with sample data**. The agents in the published demo are deterministic; the real ones run locally against an API. Figures marked "target", and the meeting budget, are design targets, not measured results. It exists to show the operating model and the context-first approach to AI, not as a production tool.

## Run it locally

Open `index.html` in any browser.
