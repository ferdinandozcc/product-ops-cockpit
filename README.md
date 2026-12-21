# Product Ops Cockpit

<a href="https://ferdinandozcc.github.io/product-ops-cockpit/"><img src="docs/header.gif" alt="A short tour of the cockpit: the week's status, a crisis week, who has to be told and the leadership update" width="100%"></a>

The weekly governance rhythm of a PMO, as a prototype you can click through. It shows what the forum decides this week and who needs to know.

**[▶ Open the live demo](https://ferdinandozcc.github.io/product-ops-cockpit/)** · fictional data for a core-insurance software vendor · [![End-to-end tests](https://github.com/ferdinandozcc/product-ops-cockpit/actions/workflows/e2e.yml/badge.svg)](https://github.com/ferdinandozcc/product-ops-cockpit/actions/workflows/e2e.yml)

<picture><source media="(prefers-color-scheme: dark)" srcset="docs/readme/scorecard-dark.svg"><img src="docs/readme/scorecard-light.svg" alt="10 views of one weekly rhythm, from intake to the leadership update. 4 weeks to try, calm, crisis, release week and quarter planning. 45 browser tests in CI, every tab in every scenario, no console errors. 1 HTML file, no build step, no dependencies, no outside calls." width="100%"></picture>

Start with the [crisis week](https://ferdinandozcc.github.io/product-ops-cockpit/#crisis/stakeholders). A dependency slips, and the page shows which customer commitments are now at risk and whether each stakeholder has been told.

## How it works

<picture><source media="(prefers-color-scheme: dark)" srcset="docs/readme/flow-dark.svg"><img src="docs/readme/flow-light.svg" alt="What the forum does every week. Intake (one front door, five required fields), Stage gates (what must be true, and who decides), Steering forum (every decision ends in an owner and a date), Dependencies (need date against forecast, by customer), Stakeholders (what was promised, to whom, told or not)." width="100%"></picture>

## Use it for your team

<picture><source media="(prefers-color-scheme: dark)" srcset="docs/readme/adapt-dark.svg"><img src="docs/readme/adapt-light.svg" alt="Your portfolio. A small domain model and three state machines drive every view. Swap the sample data for yours. Your gates. What must be true to move a stage and who decides, written down so decisions don&#x27;t climb by default. Your meeting budget. The time the PMO adds against the status meetings it retires. It has to give back more than it takes. Your numbers. Its companion, pmo-data-foundation, computes forecasts, capacity and DORA from live delivery data." width="100%"></picture>

## Try it

Open `index.html` in a browser. To run the tests:

```bash
pip install -r requirements-dev.txt && python -m playwright install chromium
python -m pytest
```

A prototype on sample data. The agents in this demo are deterministic rules, not model calls. The meeting budget and the figures marked "target" are design targets, not measured results.

## The detail

<details><summary><b>Five minutes, and where to look</b></summary>

| Open | What to look for |
|---|---|
| [Crisis week, Stakeholders](https://ferdinandozcc.github.io/product-ops-cockpit/#crisis/stakeholders) | A dependency slips. The page shows which customer commitments are now at risk and whether each stakeholder has been told |
| [Crisis week, Steering forum](https://ferdinandozcc.github.io/product-ops-cockpit/#crisis/steering-forum) | Every decision ends in an action with an owner and a date, and time to decision is measured |
| [Crisis week, Agents](https://ferdinandozcc.github.io/product-ops-cockpit/#crisis/agents) | Agents propose, a person approves, and every approval is logged |
| [`tests/test_e2e.py`](tests/test_e2e.py) | 45 browser tests in CI: every tab in every scenario renders without console errors, deep links work, the weekly simulation runs, and the page fits a phone |

</details>

<details><summary><b>How it relates to pmo-data-foundation</b></summary>

[pmo-data-foundation](https://github.com/ferdinandozcc/pmo-data-foundation) computes the numbers: forecasts, capacity, DORA, and a steering pack checked against the data. This cockpit shows what the forum does with them each week. The foundation answers *what do the numbers say*; the cockpit answers *what do we decide this week, and who needs to know*.

</details>

<details><summary><b>Lean by design</b></summary>

A PMO earns its place by giving people time back, so the cockpit is built around a few limits on itself.

- **A meeting budget.** The Operating rhythm tab counts the time the PMO adds against the status meetings it retires, so the PMO has to give back more time than it takes.
- **Who decides, written down.** Stage gates say what must be true to move a stage and who decides, so decisions don't climb to the forum by default.
- **Open to the people affected.** The commitments register shows what was promised, to whom, and whether they've been told this week.
- **A prototype on purpose.** It exists to be tried by the people who'd use it and kept only where it helps. It doesn't read the foundation's facts yet.

The idea of a lean centre that serves the teams, and of changes that are safe to try, echoes Joost Minnaar and Pim de Morree's *Corporate Rebels* (2019).

</details>

<details><summary><b>What each tab shows</b></summary>

| Tab | Shows |
|---|---|
| Overview | A scorecard of 12 measures computed from the portfolio state, and a radar of stalled initiatives and late dependencies |
| Intake | One front door with five required fields before anything is scored |
| Stage gates | What must be true to move stage, and who decides |
| Steering forum | An agenda built from open decisions, actions tracked to closure, time to decision |
| Dependencies | Need date against forecast date for each cross-team dependency, release readiness, and the customer implementations behind each release |
| Stakeholders | A commitments register (what was promised, to whom, confidence this week against last, told or not) and a quarterly pulse survey |
| Operating rhythm | The forums with their inputs and outputs, and a meeting budget: time the PMO adds against status meetings it retires |
| Leadership update | A draft built from the current state, approved by a person before it goes out |
| Agents | Four rule-based agents with an approval log |
| Under the hood | The domain model, its state machines, and the source system behind each field |

Four scenarios (calm week, crisis, release week, quarter planning) and a *Simulate the week* button show how the measures react as the state changes. Every tab has its own link, for example `#release/dependencies`.

</details>

<details><summary><b>How it's built</b></summary>

One self-contained HTML file with no build step, dependencies or external calls. A small domain model (initiatives, dependencies, releases, decisions, actions, commitments, intake items, requests) and three state machines drive every view, so each number on the page is derived from the same state. The images in this file are drawn by `tools/readme_art.py`, with a check in CI.

</details>
