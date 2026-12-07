# 2026-11-20: symptoms from the declaration, loop, epilogue and statics passes (doc5)

**Done:** went through the rules the passes after doc4 (sa_modern#3542) wrote down (bal sa_modern#3554, lps sa_modern#3555, sta sa_modern#3557, rsw sa_modern#3558,
epi sa_modern#3559, dcl sa_modern#3560, lps2 sa_modern#3561, sta2 sa_modern#3562, still open while this was written), checked each against
docs/decompiling.md and docs/symptoms, and wrote up the ones not covered, from the passes' result tables and the merged
diffs:

- [a DWARF local with an empty declaration line was declared, then assigned later](../symptoms/README.md) (bal, dcl);
- [an inlined call's call_line places the assignment; locals on one line are one declaration](../symptoms/README.md) (dcl);
- [inlined `this` temporaries count by number, not place](../symptoms/README.md) (bal);
- [a `for` whose step is a statement at the body's end was a `while`](../symptoms/README.md) (lps);
- [a `for`-init declaration gets its own lexical block under r15c](../symptoms/README.md) (lps2);
- [the epilogue row doesn't count returns for an aggregate return](../symptoms/README.md) (epi);
- [a frameless leaf function's ret often has no epilogue row](../symptoms/README.md) (epi);
- [GVN merges per-arm readnone maths calls on the first arm's line](../symptoms/README.md) (epi);
- [cl 13's same bytes for a returned comparison and if/return TRUE/FALSE](../symptoms/README.md) (epi);
- [a no-location variable before the parameters is a function-local static](../symptoms/README.md) (aud4's sa_modern#3549 rule, sta, sta2);
- [what a DWARF function-local static costs under cl 13](../symptoms/README.md) (sta, sta2);
- [a same-bytes build doesn't test statics' order](../symptoms/README.md) (sta, sta2);
- [one splice compile for the four DWARF sweeps, deltas keyed on libGTASA's lines](../symptoms/README.md) (rsw);
- [an empty location list backs a declaration, not Android's store](../symptoms/README.md) (rsw).

**Learned:** the passes' rules mostly say what *not* to read from the DWARF and rows: an epilogue row says nothing for
an aggregate return or a frameless leaf, a lone inlined maths call may be several merged, a static's DIE says nothing
about its block, and a matching build says nothing about statics' order. The other half says the forms are free under
cl: 79 split declarations, 15 getters' return forms and the unused or `const int` statics all kept the bytes, so most
of these are text changes the DWARF backs, not count levers. The two exceptions are the ones that pay a tag: an assigned
aggregate's extra `$T` (ScanForCrimes, WindowRespondsToExplosion) and the count of inlined `this` temporaries
(CGarage::Update).

**Decided:** not written, as already covered:

- the epilogue rule itself (one return: its own row; several: the closing brace, column 1):
  [11-19-1233](../symptoms/README.md);
  CEntity::GetColModel's two ifs (sta) follow from it and from
  [two if rows at one column](../symptoms/README.md);
- r15c's header `++` at its column, a single body step on its own line, a step-less `for` reading as a `while` (lps's
  reading rule): [11-20-0415](../symptoms/README.md);
  the new file is lps's tree-wide outcome and cl's verdict;
- an assigned aggregate costing one front-end `$T`: crG's
  [11-20-0248](../symptoms/README.md),
  cited from the declared-then-assigned file;
- cl 13 reading a never-written non-const static from memory:
  [11-13-1009](../symptoms/README.md), cited from the
  statics' costs file;
- DWARF unused locals, `const 0` initialisers and for-init moves being byte-neutral (rsw): the earlier location-list
  and unused-local files (11-15-1519, 11-20-0044, 11-20-0306's const-1 bool).

Not written as findings, since nothing landed: lps2's pointer walk (`while ((pList = pList->pNext) != NULL)`), where
every r15c spelling that starts from `m_list.pNext` rotates the loop to 56 bytes against libGTASA's 44, and Android's
44-byte text has other rows; the details are in lps2's release comment on sa_modern#3403.

**Next:** fold these with the rest when the folder next passes ~20 files.
