# 2026-11-19: symptoms from the row-fitting, macro and count passes (doc2)

**Done:** went through the rules the agents wrote down for sa_modern#3404 to sa_modern#3434 (ld1-ld3, c403, c409, c4b, c4c, scp, mac2,
pad4, anm, stl), checked each against docs/decompiling.md and docs/symptoms, and wrote up the ones not covered from the
merged diffs and the passes' result tables:

- [Android's whole-function text changes the bytes where a narrow change keeps them](../symptoms/README.md) (sa_modern#3404, sa_modern#3408, sa_modern#3416, sa_modern#3425);
- [a switch with one `return pSubTask;` needs a default to keep cl's compare tree](../symptoms/README.md) (sa_modern#3417, sa_modern#3418, sa_modern#3419; "room isn't evidence" is a note in it);
- [a ret row at the closing brace is a return per path](../symptoms/README.md) (sa_modern#3417, sa_modern#3425);
- [`else` alone on a line](../symptoms/README.md) (sa_modern#3425);
- [wrapped call arguments](../symptoms/README.md) (sa_modern#3425);
- [an assignment inside a call argument](../symptoms/README.md) (sa_modern#3424);
- [`a || b` against `a != 0 || b != 0` columns](../symptoms/README.md) (sa_modern#3424, sa_modern#3431);
- [`x == false` where the row has no `!` column](../symptoms/README.md) (sa_modern#3416, sa_modern#3417, sa_modern#3425);
- [nested macro tokens at the outermost expansion's column](../symptoms/README.md) (sa_modern#3432);
- [an inline's last use dropped takes its out-of-line copy](../symptoms/README.md) (sa_modern#3413, sa_modern#3424);
- [an enum or static table moved into its DWARF function keeps the bytes](../symptoms/README.md) (sa_modern#3413, sa_modern#3422);
- [a pad's new count after a form change can be past the old range](../symptoms/README.md) (sa_modern#3429; a file of its own,
  as the 11-19-0611 pad file would pass 300 words with it).

**Decided:** not written, as already covered:

- cl lays out an `if`'s arms in source order: [11-14-1140](../symptoms/README.md)
  (the new file only adds the `== false` column);
- clang's line 0 for code merged from two identical arms (sa_modern#3416): [11-14-0243](../symptoms/README.md);
- `!(a < b)` against `a >= b` on floats (sa_modern#3408): decompiling.md's `test ah, 5`/`jnp` rows (e.g. AddDamagedVehicleParticles);
- a 3-value switch as a sub chain and 4 values as a compare tree: [11-14-1103](../symptoms/README.md)
  (the CreateSubTask file cites it);
- AnimManager.h's count-fragile units and the count-not-order findings (sa_modern#3428, sa_modern#3434): m64's file in sa_modern#3436
  (2026-11-19-1136) covers the mod-64 rule; anm's quoted addresses there were build.py file offsets, so none is repeated here;
- sa_modern#3402's file-scope declarations not standing in for an unused-local pad: a note in sa_modern#3406's
  [declaration-lines file](../symptoms/README.md).

**Next:** fold these with the rest when the folder next passes ~20 files.
