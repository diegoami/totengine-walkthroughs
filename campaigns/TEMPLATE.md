# Campaign diary — [scenario / side / level]

Open this before the first move. Read the last decision and evidence before every subsequent session.

## Current decision

- What order are we unsure about? Which observation would change our mind?
- Latest reproducible node, visible fingerprint, next hand experiment, person reviewing.
- Victory condition, deadline, points still needed, fallback if a target is razed.

## Reproduction

Record source edition, event set, installation checksums, scenario path, seat, difficulty and barbarian overrides, engine commit, corrections, rivals, seed and record ID. Link previous diaries and lab experiments. Keep game files and binary saves outside git. List development seeds separately from untouched evaluation seeds.

## Knowledge before committing forces

| Claim | Rule, observation or hypothesis | Evidence and scope | Counterexample or next check |
|---|---|---|---|
| | | | |

Read the briefing and event conditions. Inspect the starting position with conditions, objectives, garrisons and support. Identify missing observations. Check actual production eligibility, route duration, passenger arrival, diplomatic options and likely counterattacks in short practice runs. Record what the player could know at decision time separately from hindsight.

## Intermediate goals

Work backward from the victory turn. Give each milestone a turn, a measurable outcome after enemy moves, cost limit, fallback and reason it predicts success.

| Turn | Holdings and force required | Reserve and replacement time | Continue if | Reconsider if |
|---|---|---|---|---|
| Opening | | | | |
| First objective | | | | |
| Reinforcement | | | | |
| Deadline | | | | |

## Before ending a turn or launching an attack

- Check disorder, growth, happiness, martial law and unit support after moving guards. Separate ordinary unrest from an enemy incitement. Check income after upkeep and one-off sales.
- Check empty towns, reachable threats, defensive terrain, enemy movement, an escape route and a replacement garrison. Identify unexplored tiles. Scout before exposing a stack.
- Confirm the actual defenders, fortifications, damage, movement left, attack order, siege units, occupier and counterattack reserve. Compare bypass, assault, incitement and sabotage. Verify availability, target and actual effect before relying on any mission.
- Verify passengers before sailing, after sailing, after landing and after enemy moves. Recheck support if a home city falls.

## Attempt log — append, including failures

| Node / parent | Information available and prediction | One decision changed | Outcome, cost and losses | Continue, stop or retest and why |
|---|---|---|---|---|
| | | | | |

On a setback keep the original line. Find the earliest decision where prevention was possible using then-visible information. Fork there and keep an unchanged comparison. Test one alternative through the same enemy response period. Record failed orders too. Replaying a lucky attack until it succeeds teaches nothing about the decision. All takebacks are practice.

## Review request

Give the reviewer the parent position first. Ask for the earliest preventable mistake, alternate orders, predicted turn and observable result, cost, fallback and confidence. Log the suggestion and reviewer, then fork a named child. Compare against the original and reply with observed differences. Never execute a reviewer's text automatically.

## Promotion and handoff

Write down what to repeat, what to avoid, untested assumptions, remaining blockers and the next node. Carry a rule forward only within the tested settings. Retest on fresh development seeds. A clean uninterrupted hand win precedes new automation. Freeze the policy and register separate evaluation seeds, controls and thresholds in the lab before judging.
