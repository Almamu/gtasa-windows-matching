# 2026-11-19: symptoms from the DWARF-locals, splice and count passes (doc3)

**Done:** went through the rules the agents wrote down for sa_modern#3442 to sa_modern#3507 (nam, m65, rr3, mac4, inv, dep, cam, reg,
v2820, reg2, inv2, vdep, cam2, spl, spl2, mcol, inl2, inl, spl3, lds, arg, loc, loc2, loc3, dwt, pay), checked each
against docs/decompiling.md and docs/symptoms (today's files from both fleets included), and wrote up the ones not
covered from the merged diffs and the passes' result tables:

- [a column that stays put whatever the depth is mixed whitespace](../symptoms/README.md) (sa_modern#3454, sa_modern#3457, sa_modern#3465);
- [a region a tab deeper than Android's is one wrapping block](../symptoms/README.md) (sa_modern#3445, sa_modern#3453, sa_modern#3457; `if(`/`if (` in one file, LLVM dropping a block-only block);
- [the splice test](../symptoms/README.md) (sa_modern#3457, sa_modern#3461, sa_modern#3465, sa_modern#3480);
- [merged identical copies drop their block's locals](../symptoms/README.md) (sa_modern#3480);
- [inlined-call records name the helper; none for an accessor is a direct read](../symptoms/README.md) (sa_modern#3465, sa_modern#3478, sa_modern#3479);
- [argument order from the kinds of inlined parameters' locations](../symptoms/README.md) (sa_modern#3482, sa_modern#3490);
- [a DWARF local with no location was folded into a later use](../symptoms/README.md) (sa_modern#3482);
- [a const_value on a local assigned in switch arms can be a jump table](../symptoms/README.md) (sa_modern#3492; qualifies decompiling.md's line-0 note on `DW_AT_const_value`);
- [invented locals against the DWARF](../symptoms/README.md) (sa_modern#3492, sa_modern#3494, sa_modern#3497);
- [a pointer-member call at the statement's column is a macro](../symptoms/README.md) (sa_modern#3446, sa_modern#3466, sa_modern#3482);
- [a macro's cast reaches only the fragile functions after it](../symptoms/README.md) (sa_modern#3449, sa_modern#3459; the dead test of a pointer just found NULL is a note in it);
- [a count payment is a declaration the DWARF has and no unit defines](../symptoms/README.md) (sa_modern#3507);
- [a class-scope anonymous enum](../symptoms/README.md) (sa_modern#3448, sa_modern#3456);
- [cl folds a float constant expression in double](../symptoms/README.md) (sa_modern#3505);
- and a DriveFireTruck bullet (sa_modern#3461: r15c gives the return's row the epilogue only with a single return) added to
  [the ret-row file](../symptoms/README.md),
  which already had the rule.

**Decided:** not written, as already covered:

- il-dump's costs (sa_modern#3448) and a header edit measured at its own place (sa_modern#3444): [11-19-1136](../symptoms/README.md),
  [11-19-1947](../symptoms/README.md)
  and decompiling.md's "A header edit isn't a top-of-file shift". The two disagree on a member function's parameters
  (inv: 1 per NAMED parameter; cnt: 1 per parameter, named or not); not settled here;
- an unused static data member's declaration counting (sa_modern#3442): 11-19-1947 (a static data member 2);
- a static local's scope number renamed by a block or a macro's braces (sa_modern#3449, sa_modern#3453):
  [11-16-2352](../symptoms/README.md);
- DWARF block locals turning an early return back into an `if` block (sa_modern#3505):
  [11-14-0233](../symptoms/README.md);
- a temporary held by an existing DWARF local (sa_modern#3497): [11-14-0434](../symptoms/README.md)
  (an example is in the invented-locals file);
- a dead or folded test having no row (sa_modern#3459, sa_modern#3465): decompiling.md's "Lines with no rows" and
  [11-14-1326](../symptoms/README.md);
- one-tab-deeper bodies backing a code-less level (sa_modern#3445's rule): retracted by sa_modern#3453, which the wrapping-block file
  describes;
- a ternary split into a one-column test row and a call row 3 lines down as a brace-less if/else (sa_modern#3445, sa_modern#3450): the
  splice file gives the r15c check that backed those sites; their columns are decompiling.md's `if` columns.

**Next:** fold these with the rest when the folder next passes ~20 files.
