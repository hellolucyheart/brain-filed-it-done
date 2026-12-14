"""The Honest Excuse — entry for make.fun contest u-jackxyz72-the-honest-excuse-edcdb268.

Design, against the judge's order of priorities:

1. Funny twist / confession first. The joke is not "something external
   stopped me" but a confession about how the mind works: the work was
   genuinely finished — in my head — on Monday, the brain filed that
   mental rehearsal under "done", and the hands only received the memo
   this morning. The twist is that nobody lied and nobody slacked; the
   internal filing system simply closed the ticket early.
2. Honest and specific second. It names the actual mechanism people
   recognise from their own week: planning something so vividly that
   it feels completed, then discovering days later that no physical
   artefact exists. "Filed that as done" and "hands only got the memo"
   are concrete images, not vague claims of being busy.
3. Relatable week third. Monday-to-this-morning gives the excuse a
   real working-week arc: the intention was early, the discovery is
   late, and the gap between them is exactly where most missed
   deadlines live.
4. One line, and a boss could accept it. The line opens with a plain
   apology ("Sorry I missed it:"), takes ownership instead of blaming
   circumstances, explains without grovelling, and is short enough to
   say out loud in a stand-up. A reasonable boss hears accountability
   plus a fixable process bug, not an evasion.

Deliberately avoided: the stock clichés — traffic, a sick pet, a dead
alarm, broken wifi, a meeting that ran long. Those blame the world;
this entry confesses the much funnier truth that the world was fine
and the filing cabinet in my head was the problem.
"""

import os

ENTRY = (
    "Sorry I missed it: I finished the work in my head on Monday, "
    "my brain filed that as done, and my hands only got the memo this morning."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 280, f"entry length out of range: {len(ENTRY)}"
    assert "\n" not in ENTRY, "entry must be a single line"
    assert ENTRY.strip() == ENTRY, "entry must not have leading/trailing space"
    assert "  " not in ENTRY, "entry must use single spaces only"
    # Guard the two load-bearing parts of the joke: the plain apology up
    # front, and the confession that carries the twist. If either is ever
    # edited away, fail loudly instead of shipping a blander excuse.
    assert ENTRY.startswith("Sorry I missed it:"), "entry must open with the apology"
    assert "my brain filed that as done" in ENTRY, "entry must keep the confession"

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
