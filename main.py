"""
Candidates considered:

1. "Reproduce the bug first, read the error carefully, and change
   one thing at a time until it is fixed." (100 chars) This was V1.
   Sound, and useless: three pieces of general advice everyone
   already nods at, no specific trap, no move that changes what
   you do next. It would save nobody an hour.

2. "Before fixing anything, make the bug fail on command and note
   the exact input, version, and state — if you can't reproduce it,
   you're debugging a rumor." (about 150 chars) Memorable, and the
   "rumor" turn is good, but reproduce-first is the most crowded
   advice in debugging; a judge comparing rules has seen it many
   times, and it does not help when the bug reproduces perfectly
   against code that is not actually running.

3. "When the error makes no sense, print the values you assumed
   instead of rereading the code that was supposed to set them."
   (about 120 chars) A real move against wrong assumptions, but
   "print the values" is close to the vague add-more-logs advice
   the brief warns against, and it names no single trap.

4. "Bisect before you theorize: the commit that broke it explains
   more than an hour of staring at the diff that didn't." A good
   habit, but bisecting is slow, well known, and useless for the
   environment-drift failures agents hit constantly.

Why V1 was revised: it targeted no trap at all. The costliest
debugging trap for both developers and AI coding agents is editing
code the running process never loaded — wrong container, cached
build, stale server, unrestarted worker — then "fixing" correct
code for hours because the symptom never changes. V1 said nothing
about it.

Final line (173 characters, one sentence, gate max 200): it opens
on the exact symptom that should trigger it (a correct-looking fix
that changes nothing), orders the counterintuitive stop (stop
editing), and gives one concrete same-day move — log the commit
hash at startup and compare it with the code you think is running.
The closing image, stale builds impersonating stubborn bugs, makes
the rule recallable mid-incident, and it is high-leverage: one
ten-second check can end an hours-long false debugging session.

Revision critique (this pass): that line has a hole. A commit hash
only proves which commit was checked out; it says nothing about
uncommitted edits, and an unrestarted worker can print a matching
hash from an old start while still running pre-fix code in memory.
So the proof needs a second, independent witness: the process
start time. If the process started before your latest change, no
hash can save it. Draft V2 adds start time and makes the comparison
explicit ("compare both with your latest save"), keeping the
closing image. Checking whether it still fits and still reads as
one breath.

V2 measured 204 characters — over the 200 gate — and "latest save"
is fuzzy (a save is not a commit, and neither witness is compared
against a named thing). V3 cuts "correct-looking" (the symptom
"a fix changes nothing" already implies it should have worked) and
states the failure condition precisely instead of asking for a
vague comparison: hash differs, or start time predates the change.
Either one alone convicts the stale build; that OR is the actual
decision rule a debugger needs mid-incident. The closing contrast
(stale build, not stubborn bug) keeps the recall hook in fewer
words than "love impersonating". V3 measured 196 characters, one
sentence, inside the 200 gate — final.
"""

import os

LINE = "If a fix changes nothing, stop editing: make the running process print its commit hash and start time—if the hash differs or the start predates your change, it's a stale build, not a stubborn bug."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
