# 2026-11-20: symptoms from the leads, line-diff triage, macro, unpaired and nesting passes (doc8)

**Done:** went through the rules written down by the passes after doc7 (sa_modern#3595): lds sa_modern#3591, nol2 sa_modern#3592, lhd sa_modern#3594,
lds2 sa_modern#3598, mac sa_modern#3599, unp sa_modern#3601 and nst sa_modern#3602. I checked each against docs/decompiling.md and docs/symptoms, and wrote
up the ones not covered from the result tables, the diffs and the measurements:

- locals: [a rowless global address load sits on its first use's row](../symptoms/README.md) (lds),
  [`=K` at entry tells an initialiser from a default arm](../symptoms/README.md) (lds, lds2),
  [a one-column declaration row with a global's load is a macro initialiser](../symptoms/README.md) and
  [an unused local's scope from its block's address range](../symptoms/README.md) (nol2);
- tools: [copy the compact exe over the reference after a failed build](../symptoms/README.md) (nol2),
  [what the residual line-diff hunks are](../symptoms/README.md) (lhd, unp, nst, mac),
  [r15c's call_line and merged `ldrd` rows](../symptoms/README.md) (lds2);
- order: [what cl keeps in source order](../symptoms/README.md) (lhd, unp, nst) and
  [what moves free](../symptoms/README.md) (unp, nst);
- flow: [`== true` costs 3 bytes](../symptoms/README.md) (lhd),
  [the early return's sense keeps the block order](../symptoms/README.md),
  [a one-case switch](../symptoms/README.md),
  [an if's last test on the condition's start](../symptoms/README.md) and
  [cl drops NULL tests on pointers already used](../symptoms/README.md) (nst),
  [libGTASA's small-switch jump table is a chain on PC](../symptoms/README.md) (mac),
  [locals one block below a tested pointer, and const locals' entries, show an if block](../symptoms/README.md) (lds2);
- calls: [PC's CPad::GetPad is out of line](../symptoms/README.md) (mac).

**Learned:** the line-diff sweep has run out of mechanical classes. After subtracting what Android's text shares, mobile
code and pairing noise, what is left is structure that has to be read one function at a time: of nst's 75 functions,
29 changed, 17 already fit and 15 couldn't be decided. The structural rules that came out of reading it are mostly about where cl
13 is indifferent (arm order, `else continue`, NULL guards it folds) and where it isn't (same-value test order, chained
assignments, constant stores, the test's sense of an early return).

**Decided:** not written:

- a member access's column is the member name's, `if(` at depth d+1 against `if (` at depth d, a switch's compare at
  the `switch` keyword's column and a declaration line two lines above an inlined call's line are already in
  [11-20-0048](../symptoms/README.md),
  [11-16-1042](../symptoms/README.md),
  [11-20-1052](../symptoms/README.md) and
  [11-20-0709](../symptoms/README.md)/[0710](../symptoms/README.md),
  so the new files cite them with the new examples;
- crJ's two sa_modern#3596 files (the Camera.cpp count mechanism and LookBehind's CVector commute) are on main and are cited, not
  repeated;
- lds's seven "named constants" (DWARF plain locals that PC loads from `.data`) are a one-site result in sa_modern#3591, and
  mac's held leads (Vehicle.cpp's RwObjectIdAssoc, player.h's m_Wanted) landed in lds3's sa_modern#3604; the messages.cpp
  ruling is still open.

**Next:** the folder has passed ~20 unfolded files again (doc7 said so, and this adds 17), so a `foldsymptoms.py` run is
due.
