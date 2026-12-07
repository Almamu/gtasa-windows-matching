# 2026-11-21: symptoms from the TweakFloat, single-return, audit, type and leads passes (doc14)

**Done:** went through the rules written down since doc13 (sa_modern#3668): stw sa_modern#3665 (with its sa_modern#3667 fix), uar sa_modern#3666, aud13
sa_modern#3669, typ sa_modern#3670 and lds6 sa_modern#3671. crP (sa_modern#3672) and crO (sa_modern#3673) wrote their own files: crO's count-window map is cited by
the ConstructStatLine file, not repeated.

New files:

- flow: [with one return after an all-break switch, write identical case tails once per label](../symptoms/README.md) (uar, lds6),
  [a class U arm can carry over an early return's inverted test](../symptoms/README.md) (aud13),
  [an early return jumping straight to the one return was an empty arm before an `else if`](../symptoms/README.md) (uar);
- calls: [a call per arm in PC's bytes rules out Android's single-call form](../symptoms/README.md) (uar, lds6);
- locals: [a same-value default store isn't always free under r15c](../symptoms/README.md) (uar),
  [a DWARF type of another underlying type must be compiled](../symptoms/README.md) (typ);
- data: [cl 13 rejects an initialised static in a brace-less case](../symptoms/README.md) (stw);
- tools: [an in-class header inline's brace is at column 2](../symptoms/README.md) (uar),
  [a statement epilogue not on the last line can be the only return](../symptoms/README.md) (uar),
  [a count-fragile function sees only the symbols ahead of it](../symptoms/README.md) (stw),
  [an asm data file starting at a data row is dead](../symptoms/README.md) (lds6).

Extended rather than duplicated:

- 11-21-0118: Stats.cpp's, TaskCarAccessories' and WeaponInfo's TweakFloats as statics before their users, and
  AEWaterCannonAudioEntity's plain `static float`s keeping `.data` definition order (stw);
- 11-21-0401 (typedef names): typ's 176 same-underlying respellings, all the same bytes;
- 11-21-0401 (zero global under /Yu): aud13's six more forms;
- 11-21-0403: the aligning spaces in PlaceObject and PlaceFurniture (aud13);
- 11-20-1028 (switch tails): GetFatAndMuscleModifier's class U arms measured, none gives it (stw);
- 11-21-0358: TaskGoTo.cpp's `g_PedIkDiffDot` before `g_VehicleAtRestSqr` at the DWARF's lines (lds6).

**Learned:** two of these correct earlier generalisations rather than add to them: a same-value store is not always
invisible to r15c (11-20-1028 had said it is), and stacked labels, not the single return, were what cl needed changed
in HitPedWithCar. Both were found by measuring each case instead of carrying a rule over.

**Next:** bHideStatUpdateMessages' FAKEMATCH (sa_modern#3667) comment, which sa_modern#3665's last merge dropped from Stats.cpp (main's
comment has the untagged wording), needs putting back; Sequence's `==` order and CanCopJoinPursuit's inverted test are
cl-needed orders with no tag or ruling yet; typ's 75 qualifier leads.
