# 2026-11-20: symptoms from the prelude, DWARF-sweep, dead-store and payment passes (doc4)

**Done:** went through the rules the passes after sa_modern#3516 wrote down (pay sa_modern#3507, p3b with no PR, dwt2 sa_modern#3522, p3a sa_modern#3524,
pay2 sa_modern#3528, dwt3 sa_modern#3530, p3c sa_modern#3534, dst sa_modern#3535), checked each against docs/decompiling.md, docs/symptoms and the research
agents' own files (crB sa_modern#3525, crA sa_modern#3526, crC sa_modern#3527, crD sa_modern#3531, crE sa_modern#3532), and wrote up the ones not covered from the
merged diffs and the passes' result tables:

- [prelude shims scoped to our body, our file or one function, and a rewritten definition header](../symptoms/README.md) (p3a, p3b, p3c);
- [8-bit text and RwRGBA brace-init shims, and the sed'ed symlink tree](../symptoms/README.md) (p3b, p3c, dwt3);
- [a DWARF `CRGBA` local stays tagged while PC's constructor is out of line](../symptoms/README.md) (sa_modern#3534);
- [an unused bool with const 1 had no initialiser](../symptoms/README.md) (sa_modern#3530);
- [a loop-top row at each pass is a `while`, not a do-while](../symptoms/README.md) (sa_modern#3530);
- [a constant range after the declarations with a line-0 row is a statement](../symptoms/README.md) (sa_modern#3535);
- [paying by going round to +64, and Camera's sums after Camera.h](../symptoms/README.md) (sa_modern#3528);
- and two extensions of files that already had the rule: dwt2's `GetAnimSequences` copy (4d1350) in
  [the out-of-line copy file](../symptoms/README.md),
  and dwt2's unused `orien` moving PreRender, a later function, in
  [the macro-cast file](../symptoms/README.md).

**Learned:** dwt2 read "X isn't in <file>" as "PC called it there", but the out-of-line copy file says cl emits the copy
wherever the accessor is used, inlined or not, so the extension says PC's text *used* the accessor in that file.
camgrid0.txt shows Camera's sums are necessary, not enough: 18 of 576 pad pairs kept all four functions, every one at
63, 0, 1 or 6 mod 64, but only sum 6 kept them at all of its pairs.

**Decided:** not written, as already covered:

- cl 13 keeping the int negation of `(-a * 0.5f) + x` (p3b): decompiling.md's `neg edx; fild; fmul 0.5; fadd x` row
  (PlaceObject, PlaceFurniture, GetTileCentre);
- re-running `count-windows.py --reads` after every merge, checking a candidate isn't a PC function under another name,
  `defsites.py` from a scratch directory and the `PAY_N`/`padn.h` pad (pay):
  [11-19-2311's count-payment file](../symptoms/README.md);
- a dispatch macro round a macro argument taking the outer column (p3a):
  [11-19-1233](../symptoms/README.md)
  (linked from the prelude file);
- an initialiser starting the range at the declaration, and a const_value showing only a value that never changes
  (dst): [11-15-1519](../symptoms/README.md);
- a declaration costing 1 + 1 per parameter (pay2): crB's
  [11-20-0038](../symptoms/README.md).

**Next:** fold these with the rest when the folder next passes ~20 files.
