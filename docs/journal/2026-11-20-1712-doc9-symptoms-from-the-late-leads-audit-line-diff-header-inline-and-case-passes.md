# 2026-11-20: symptoms from the late leads, audit, line-diff, header-inline and case passes (doc9)

**Done:** went through the rules the night's late passes wrote down after doc8 (sa_modern#3605): lds3 sa_modern#3604, aud7 sa_modern#3606, lhd2
sa_modern#3607, aud8 sa_modern#3609, hdl sa_modern#3610, cic (no PR) and lds4 sa_modern#3612. What they did, in short:

- **lds3** took the leads held in files other PRs had: Vehicle.cpp's `RwObjectIdAssoc` locals and
  FindReplacementUpgradeCB's nested ifs, cover.cpp's `while (pNode)` scan, ArePathsLoaded's inlined GetBoundingBox,
  four TaskAttack constructors' parameter names and player.h's `m_Wanted`; all same bytes.
- **aud7** audited sa_modern#3584-#3598 (about 230 pieces, mostly backed) and fixed what was contradicted: Camera's AlphaStep
  stores and FailedTestTwelveFramesAgo, GenerateOneRandomCar's Length, CopInCar's `int`, WanderCop's `0 ==`, the
  weather tag's text and 11 doc claims.
- **lhd2** finished lhd's line-diff classes: eight untagged functions changed with the same bytes, two cl-needs-ours
  (FindWeaponLockOnTarget's pTargetEntity, GetHitLevel's switch).
- **aud8** audited sa_modern#3598-#3604 and found no code the original lacks; six contradicted pieces fixed (FxEmitter's arm
  order, ColStore's spelling, four TaskAttack declarations, cover.cpp's int32, PlayLoadedSound's facial block) and
  doc8's block-order file corrected.
- **hdl** ran line-diff over 1,028 header inlines: 17 hunks of ours alone, three landed (ReportCriminalEvent,
  GetSourceEntity, MakeAbortable), and found the case bug below.
- **cic** checked every kit for that bug: only tools/line-diff.py's two name compares; re-run, no new lead.
- **lds4** took aud7's and aud8's leads: the seven "named constants" and an eighth are function-local statics,
  SmartFlee's pTask, three test spellings and StartTransition's nested block; FollowPed_SA's pIntelligence is
  cl-needs-ours.

New files:

- order: [a store's place is where its location list's range starts](../symptoms/README.md) (aud7),
  [AddThisOne's StepMatrix stores were free](../symptoms/README.md) (lhd2);
- flow: [a null test's spelling from the load's column](../symptoms/README.md) (aud7, lds4),
  [arms ordered by the inlined records' call lines](../symptoms/README.md),
  [a sister function's equal columns give the spelling](../symptoms/README.md) and
  [equal-length names: the column gives the operand](../symptoms/README.md) (aud8);
- data: [a function-local static's declaration line places it](../symptoms/README.md) (aud7, lds4),
  [a global moved in as a static needs its own data row](../symptoms/README.md) (lds4),
  [a two-valued static in `.data` has a non-constant store](../symptoms/README.md) (aud8);
- locals: [a pointer declared at the DWARF's line took another slot](../symptoms/README.md) (lhd2),
  [a DWARF local PC's reloads rule out](../symptoms/README.md) (lds4),
  [a no-code local's block is the enclosing if's body](../symptoms/README.md) (lds3);
- loops: [InsertNumberInString's while, count first](../symptoms/README.md) (lhd2);
- tools: [63 headers in another case, and line-diff's two exact compares](../symptoms/README.md) (hdl, cic), a finding for the maintainer.

Corrected: [11-20-0715](../symptoms/README.md)
said the DWARF can't say where a static was declared; its DIE's parent can't, its declaration line can.

**Learned:** the audits keep paying. Of the pieces aud7 and aud8 read, almost all were backed, but each found a few
that only a closer reading showed: a location list's start, a load's column, an inlined call's line, a static's
section. Two "rules" that had held work back were wrong: sa_modern#3591's reading that the named constants couldn't be
statics, and the header-inline sweep's view that 29 Events.h and TaskPolice.h functions had been compared. The second
was a tool bug: libGTASA spells some headers in lower case, and it took a pass of its own to show that it touched
only line-diff and found nothing new.

**Decided:** not written:

- `return c ? true : false;` against `if (c) return true; return false;` (hdl's MakeAbortable) is already in
  [11-20-0714](../symptoms/README.md),
  ternary included, and the ret at the brace in [11-19-1233](../symptoms/README.md);
- a 4-case char switch as a jump table (GetHitLevel, 71 bytes) is
  [11-20-1530](../symptoms/README.md)'s case;
- a new block renumbering later statics (StartTransition's `?DG@` to `?DJ@`) is
  [11-16-2352](../symptoms/README.md), cited from the data-row file;
- loop-body `if` columns pinning each depth with mixed `if(`/`if (` (lds3) is
  [11-20-1526](../symptoms/README.md)'s
  one-character `kw` offset and [11-16-1042](../symptoms/README.md).

**Next:** the folder has well over ~20 unfolded files (doc7, doc8 and these 14), so a `foldsymptoms.py` run is due.
The line-diff case fix is the maintainer's to make.
