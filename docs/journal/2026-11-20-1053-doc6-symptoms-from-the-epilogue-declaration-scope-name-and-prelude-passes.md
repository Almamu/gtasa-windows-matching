# 2026-11-20: symptoms from the epilogue, declaration, scope, name and prelude passes (doc6)

**Done:** went through the rules written down by the passes after doc5 (sa_modern#3565): epi2 sa_modern#3563, lps3 sa_modern#3566, pay5 sa_modern#3567,
dcl2 sa_modern#3569, lnm sa_modern#3570, epi3 sa_modern#3571, lps4 sa_modern#3572, p3d sa_modern#3574, aud5 sa_modern#3575, epi4 sa_modern#3576,
and sta2 sa_modern#3562 for whatever doc5 hadn't covered. I checked each against docs/decompiling.md and docs/symptoms, and wrote
up the ones not covered from the passes' result tables, the diffs and libGTASA's rows:

- [a DWARF local with a location means not every arm returns](../symptoms/README.md) (epi2);
- [a brace epilogue after a block-scope destructor is the scope's end](../symptoms/README.md) (epi2, epi4);
- [a bare block after an early-returning if was its else](../symptoms/README.md) (epi2);
- [a tail call on line 0 is two calls merged](../symptoms/README.md) (epi3);
- [a merged select's row follows the test's orientation](../symptoms/README.md) (epi2, epi3, epi4);
- [a rowless declaration line isn't evidence alone; a `bl` row is](../symptoms/README.md) (dcl2, aud5);
- [an assignment inside a condition](../symptoms/README.md) (dcl2);
- [the enclosing-block declaration rule, and 90 free scope moves](../symptoms/README.md) (lps3, lps4);
- [a rename is byte-neutral unless it shadows a member](../symptoms/README.md) (lnm);
- [C1/D1 aliases of C2/D2 in clang's DWARF](../symptoms/README.md) and
  [header inlines through a VFS overlay, 8-bit text through a body-scoped char macro](../symptoms/README.md) (p3d);
- [statics' addresses run in reverse order of first reference](../symptoms/README.md) (aud5; checked against the compact exe in all four functions, sta2's Main pairs among them);
- [a logical operator starting a continuation line](../symptoms/README.md),
  [a float test's sense picks jp or je](../symptoms/README.md) and
  [a switch's compare chain at the switch's column](../symptoms/README.md) (epi4);
- [re-measure a blocked payment's cost on current main](../symptoms/README.md) (pay5).

I corrected one doc5 file: the statics-order file's ApplyFriction bullet now says that its address order is no
evidence for the names. aud5's sa_modern#3575 had already corrected doc5's three other wrong claims (fBassVolume's zero-length
location entry, FireFixedMachineGuns' 39s, RpAnimBlendClump's attribution to rsw), so those files are left as they are.

**Learned:** most of these rules say when a reading of the rows or the DWARF fails, and what decides instead. A brace
epilogue can mean a destructor rather than several returns, or be outweighed by a located local. An empty declaration
line can be a shared load, and then a `bl` row or the DWARF block decides. A line-0 tail call is two calls. The address
order of statics only reflects cl's references. Where the rows can't choose between two forms, cl's bytes did:
a float test's sense, a select's orientation.

**Decided:** not written, as already covered:

- sta2's `static const int` folding, unused statics being free, and statics' separate `.data` sections: doc5's
  [11-20-0716](../symptoms/README.md) and
  [11-20-0717](../symptoms/README.md);
- the epilogue rule itself and the switch-at-keyword-column select:
  [11-19-1233](../symptoms/README.md),
  [11-14-0403](../symptoms/README.md) (cited from the new files);
- three candidates that crI's sa_modern#3578, merged while this was being written, covers with cl's reasons: the dead
  `p = NULL;` that FollowPatrolRoute needs and r15c drops (epi3), in
  [11-20-1028's result-local ranges](../symptoms/README.md);
  ReadDirFile's assignment that can't move past `char tag[5] = ""` (dcl2), in
  [11-20-1028's address-taken initialisers](../symptoms/README.md);
  and pluginSpecMatStreamGetSizeCB's orientation (epi2), which the select-row file cites rather than repeats.

**Next:** the folder has passed ~20 unfolded files again, so a `foldsymptoms.py` run is due.
