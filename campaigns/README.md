# Campaign practice

Use one private diary per scenario edition, side and difficulty. Start it before play. The diary is the working record. A private issue can link to it for an unresolved decision or a review. Register controlled trials and automation in the lab. Publish validated walkthroughs in the engine repository. Never put scenario assets or binary saves in these records.

## Reopen and advise

Run from the private walkthrough checkout with Python 3, TOTENGINE_DIR pointing at the engine checkout, CIVTOT_HOME at the matching private installation and SEAT at the matching release seat executable. The examples use engine ebcf3c06. To build it in that checkout run `cargo build --release -p totui --example seat`. The two examples need the Alexander scenario or the staged Minoans Prince/Roving copy with Evnt-M respectively.

```sh
python3 tools/practice.py alexander-prince tree
python3 tools/practice.py alexander-prince show thebes
python3 tools/practice.py alexander-prince review thebes > /tmp/review.md
python3 tools/practice.py alexander-prince fork my-plan thebes 'Can we hold through T8 for less gold?'
```

At the prompt try `c`, `u`, `f`, `b 2 14 5`, `q 24` and `garrisons`. Enter one hand command per line. Use `e` to end a turn. Save the child with `:keep` or discard with `:cancel`. The parent remains unchanged. Fork again from any nonterminal child. Use `review my-plan` to see the resulting orders and visible position. For a second example use `minoans-prince show crossing`.

At a live prompt, `research` shows the current advance, beakers and city science. To inspect a saved node use `python3 tools/practice.py CAMPAIGN research NODE`. At each research question the prompt reports the legal choices. To answer it, use `research-next ID [ID ...]` to give advance IDs in priority order. The first offered advance in that list is chosen, and unrelated questions keep their own answers. Use `research-next clear` to withdraw the choice. Use `q CITY` for the legal improvement IDs and `improve CITY ID` to queue one by number.

For wartime city management, add `--check-turns` to `fork`. Turn checks refresh the board and hold `e` when a city is in disorder, has a shield deficit or would exhaust its food reserves at its current deficit. They show which units a city with a shield deficit supports. `turn-check` displays the same information before committing any orders. Set `--food-rows N` to the human food-box rows from the scenario's rules for growth warnings. For Ancient Empires 3500 BC, use `--food-rows 20`. A full food box with no happiness margin calls for an explicit growth decision. Use `end-reviewed REASON` to record the reason for proceeding after reviewing a warning.

A city budget in deficit and a build absent from the current production choices are warnings. Review queues after a discovery or a completion. Plan at least one spare shield in the home city of a unit on an expedition when production or worker assignments are about to change. Check the first turn after growth or capture for changes to worked tiles, particularly when hostile units can enter the city's radius.

Before a revolution, check each port, capital and expedition's home cities for available shields and review the next growth dates. Reassign units to cities that can support them through the transition. A checked fork waits for `government-pick ID` when government choices appear. Check city support again after the selection, before the next processing turn.

Use `research-plan ID [ID ...]` for priorities across successive discoveries. In a checked fork an unmatched research question waits for `research-pick ID`. Growth normally uses the food already in the box at the start of city processing. If the box is nearly full, reduce surplus before it fills or prepare happiness for the new citizen. If it is already full, review the city's mood and use an entertainer, a qualifying garrison, or luxury spending as needed. Use `work CITY SQUARE` to change a worker assignment and `q CITY` to verify its effect.

The usual hand prompt help also lists automation, file, Python and raw commands disabled here. For a diplomatic mission use `mission UNIT CITY NUMBER yes|no`. Yes accepts the confirmation including any diplomatic incident. Mission 3 is industrial sabotage. The engine includes City Walls (8) among possible random targets. This seat command cannot select a specific building. Check the result before attacking. No successful wall removal has been demonstrated here.

## Start a campaign

```sh
python3 tools/practice.py new-seat init
# Fill campaigns/new-seat/diary.md, then play and finish a record using WORKFLOW.md.
python3 tools/practice.py new-seat root crossroads RECORD_NAME 5 'Can we defend both ports?'
```

Root uses the first position of the requested turn, before new orders. Use a child for a mid-turn decision. Nodes store complete order prefixes with answers and settings. The tool replays each node before writing, checks the visible state on reopening and refuses name collisions. Use the same installation. A visible-state match does not prove hidden state or events are identical. A checkpoint in this tree is an orders replay, so no binary save is needed. The ordinary hand prompt also offers local save/load for fast private practice.

## Choosing what to expand

Keep the original, a cheap alternative and a materially different approach. Compare at the same turn after counterattacks. Drop infeasible lines, retain distinct tradeoffs and log why. Repeat promising decisions across new seeds. Never count sibling nodes as independent games.

After a clean hand win, consider genetic search only for interacting parameters such as reserve gold, escort count and departure turn. First compare hand rules and a small grid at the same simulation budget. Mutate legal policy parameters, evaluate on matched development seeds and penalize early defeats. Keep diverse survivors. Check that improvements persist through the deadline. Exclude all tuning seeds from judgment. No genetic search is enabled by this tool.
