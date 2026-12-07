# 2026-11-20: symptoms from the window, name, local, prelude, retry and audit passes (doc7)

**Done:** went through the rules written down by the passes after doc6 (sa_modern#3581): afx sa_modern#3582, pay6 sa_modern#3584, lnm3 sa_modern#3585,
nol sa_modern#3587, p3e sa_modern#3588, rtg (no PR) and aud6 sa_modern#3590. I checked each against docs/decompiling.md and docs/symptoms (crI's
four sa_modern#3578 files among them), and wrote up the ones not covered from the result tables, the diffs and the measurements:

- [Camera.cpp binds under the real precompiled header](../symptoms/README.md) (pay6's fresh window table);
- [reordering within a header moved no fragile function](../symptoms/README.md) (afx);
- [r15c's stack slot follows the declaration](../symptoms/README.md) and
  [a split vector copy has no location](../symptoms/README.md) (lnm3, GenerateOneRandomCar);
- [the `=` column tells `this->` from `Class::` and `(*this).`](../symptoms/README.md) (lnm3, CRGBA);
- [unused plain locals are byte-neutral except in Camera.cpp](../symptoms/README.md) and
  [a row on an unused local's declaration line backs its initialiser](../symptoms/README.md) (nol);
- ["redefinition" in a splice is a wrong overload pick](../symptoms/README.md) and
  [SArray through an overlay](../symptoms/README.md) (p3e);
- [`if (x) return TRUE; return FALSE;` in a case is a select](../symptoms/README.md),
  [a break copy re-pairs other cross-jumps](../symptoms/README.md) and
  [an initialiser's position isn't free across a loop](../symptoms/README.md) (rtg, D3D9RasterClearGeneric);
- [a DWARF name paired by use can hold the negation](../symptoms/README.md),
  [a one-entry location list picks the form](../symptoms/README.md) and
  [re-measure one swap, not Android's whole text](../symptoms/README.md) (aud6).

aud6's sa_modern#3590 already corrects doc6's files (seven claims), so I left them alone, and no other existing claim needed a
correction.

**Learned:** most of tonight's rules are about which evidence decides when the obvious one doesn't. For a swap, an
r15c splice must move the declarations too; for a vector copy, the floats' location lists decide, not the vector's; for
an if/else against an assignment in the test, the number of entries in a list decides; for a name paired by use, the
flag's sense decides; for a recorded "cl needs ours", a fresh measurement of the one change decides. Under the real
precompiled header Camera.cpp has three points of room, so any header move that reaches it ahead of its keys costs
about 57.

**Decided:** not written:

- nol's Camera.cpp cross-function moves have no cause yet: crJ's research on them hasn't landed, so the file states what
  was seen and asks for a whole-file try-func in Camera.cpp;
- rtg's reading of ReportCollision's rows (an else-if's final compare on a later line's condition column, sa_modern#3547) is an
  unmeasured lead in `fm/rtg-result.txt`, not a finding yet;
- p3e's per-function generated declarations and signature rewrites are kit details (`fm/p3e/README.txt`);
- crI's four files (sa_modern#3578) are on main and are cited, not repeated.

**Next:** the folder has passed ~20 unfolded files again (since doc6's note), so a `foldsymptoms.py` run is due.
