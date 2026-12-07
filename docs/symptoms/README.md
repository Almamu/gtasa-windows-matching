# New symptoms

Findings for the symptom tables in [decompiling.md](../decompiling.md#symptoms) that haven't been folded into them yet: one
file per finding, so that pull requests don't all append to the same table.

- Anything new goes here, not in `decompiling.md`: compiler behaviour, techniques, facts about the game or the tools. Only
  write what you saw happen, with the function or code that shows it.
- Check the tables and this folder first. If a finding is already here, extend its file. If one in the tables turns out to
  be wrong, add a file saying so.
- Name the file after the time and the symptom, taking the time from `date -u +%Y-%m-%d-%H%M`, never one you work out, so
  the folder sorts by date: `2026-11-06-0912-swapped-float-operands.md`. Keep the name short (under 80 characters):
  the title inside the file can be as long as it needs.
- Write it as a `Family:` line and two short paragraphs:

  ```markdown
  # Swapped float operands

  Family: floats

  **Symptom:** what the difference looks like.

  **Try:** what fixed it, with the function where it did.
  ```

  For a fact or a technique, the symptom is what you'd see when you need it and the try is what to do about it.

  `Family` is required, and names the table the finding belongs to: `flow` (conditions, switches and branch layout),
  `order` (statement and expression order), `calls` (calls and inlining), `loops`, `floats`, `locals` (registers, locals and
  the stack frame), `classes` (classes, vtables and exception handling), `data` (globals and constants), `game` (what the
  code does), or `tools` (the build, the tools and the toolchain).
- A maintainer runs `tools/foldsymptoms.py` now and then (past ~20 staged files, say) as one pull request: it appends each
  file as a row at the end of its family's table, oldest first, lists it below and deletes it (`--dry-run` shows what it
  would do).

Search both: `grep -ri <word> docs/decompiling.md docs/symptoms`.

## Folded by hand

The findings of 2026-11-13 and 2026-11-14, and the long write-ups of the compiler's passes since (fold1, 2026-11-15),
were folded into the sections of `decompiling.md` they belong to by hand, as prose rather than table rows, and their
files were kept: each has a `Folded into docs/decompiling.md#<section>` line
(or `Superseded by ...`) under its title. Files without that line weren't folded, as they're open, unconfirmed or one
function's (the list is in [the journal](../journal/2026-11-14-0918-solo42-fold-symptoms.md)). `foldsymptoms.py` leaves out
a file with that line as the first under its title, and keeps it.


### Their files (deleted 2026-12-07)

The hand-folded files above were deleted when every symptom was folded (their names grew past what some filesystems take). Each line is a file's name and where its finding went:

- `2026-11-07-0811-cmatrix-scale-is-a-nested-loop`: Folded into docs/decompiling.md#loops-and-16-bit-values on 2026-11-15.
- `2026-11-07-0838-a-drafts-constant-with-no-alias-is-zero`: Folded into docs/decompiling.md#non-matching-builds on 2026-11-15.
- `2026-11-07-1509-identical-template-copies-named-by-their-callers`: Folded into docs/decompiling.md#inline-copies-and-function-order on 2026-11-15.
- `2026-11-07-1814-bool-expression-returned-in-eax`: Folded into docs/decompiling.md#tests-and-branches on 2026-11-15.
- `2026-11-08-1121-the-funcinfo-max-state-shows-folded-news`: Folded into docs/decompiling.md#exception-handling on 2026-11-15.
- `2026-11-08-1213-identical-case-bodies-merged-unlike-the-original`: Folded into docs/decompiling.md#block-order-the-late-layout-pass-and-if-conversion on 2026-11-15.
- `2026-11-08-1553-a-test-before-a-switch-keeps-its-zero-case`: Folded into docs/decompiling.md#tests-and-branches on 2026-11-15.
- `2026-11-08-1831-unused-call-results-in-a-block-give-the-frame-its-size`: Folded into docs/decompiling.md#the-stack-frame on 2026-11-15.
- `2026-11-08-1845-task-header-additions-move-computepotentialpedcollideresponse`: Folded into docs/decompiling.md#count-fragile-functions on 2026-11-15.
- `2026-11-08-2343-static-initialisers-feasibility`: Folded into docs/decompiling.md#static-initialisers on 2026-11-15.
- `2026-11-09-0343-the-first-initialiser-dividing-by-a-global-folds-it`: Folded into docs/decompiling.md#constants-and-data on 2026-11-15.
- `2026-11-09-0502-a-header-constant-followed-by-padding-fails-the-data-check`: Folded into docs/decompiling.md#constants-and-data on 2026-11-15.
- `2026-11-09-0704-an-enum-in-a-shared-header-moved-another-files-locals`: Folded into docs/decompiling.md#count-fragile-functions on 2026-11-15.
- `2026-11-09-1327-a-rarely-run-branch-keeps-an-inline-a-call`: Folded into docs/decompiling.md#cl-13s-inliner-weights on 2026-11-15.
- `2026-11-09-1440-a-header-flips-two-reloads`: Folded into docs/decompiling.md#count-fragile-functions on 2026-11-15.
- `2026-11-09-1505-the-x-term-swap-follows-the-functions-locals`: Folded into docs/decompiling.md#where-the-numbers-come-from on 2026-11-15.
- `2026-11-09-1614-two-switch-cases-with-the-same-body-test-each-value`: Folded into docs/decompiling.md#tests-and-branches on 2026-11-15.
- `2026-11-09-1738-pc-has-its-own-constants`: Folded into docs/decompiling.md#constants-and-data on 2026-11-15.
- `2026-11-09-2123-a-bool-kept-on-the-stack-is-set-and-the-loop-left`: Folded into docs/decompiling.md#the-stack-frame on 2026-11-15.
- `2026-11-10-1143-switch-sub-reg-zero-is-a-result-local`: Folded into docs/decompiling.md#tests-and-branches on 2026-11-15.
- `2026-11-10-1150-search-loop-break-then-test`: Folded into docs/decompiling.md#loops-and-16-bit-values on 2026-11-15.
- `2026-11-10-1710-a-value-tested-after-its-if-raises-every-later-inline-weight`: Folded into docs/decompiling.md#cl-13s-inliner-weights on 2026-11-15.
- `2026-11-10-1849-identical-arms-written-out-keep-a-parameter-on-the-x87-stack`: Folded into docs/decompiling.md#floats on 2026-11-15.
- `2026-11-10-1927-a-doubled-arm-written-out-is-a-shared-multiply-and-fadd`: Folded into docs/decompiling.md#floats on 2026-11-15.
- `2026-11-10-1938-a-value-set-with-each-fallback-stays-on-the-x87-stack`: Folded into docs/decompiling.md#floats on 2026-11-15.
- `2026-11-10-1946-one-trailing-return-false-shares-its-epilogue`: Folded into docs/decompiling.md#tests-and-branches on 2026-11-15.
- `2026-11-11-0000-commutative-load-order-follows-the-accesses-before-an-operands-first-use`: Folded into docs/decompiling.md#where-the-numbers-come-from on 2026-11-15.
- `2026-11-11-0053-a-value-tested-again-after-a-failed-and-is-an-if-else`: Folded into docs/decompiling.md#tests-and-branches on 2026-11-15.
- `2026-11-11-0301-a-called-constructors-symbol-number-sets-a-reload-order`: Folded into docs/decompiling.md#count-fragile-functions on 2026-11-15.
- `2026-11-11-0425-inline-weights-measured-in-doboatsplashes-and-the-replay-switch`: Folded into docs/decompiling.md#cl-13s-inliner-weights on 2026-11-15.
- `2026-11-11-0614-header-constants-start-their-files-rdata`: Folded into docs/decompiling.md#constants-and-data on 2026-11-15.
- `2026-11-11-0641-unreferenced-copies-found-by-their-bytes`: Folded into docs/decompiling.md#inline-copies-and-function-order on 2026-11-15.
- `2026-11-11-0730-plain-globals-come-before-a-files-header-block-in-bss`: Folded into docs/decompiling.md#constants-and-data on 2026-11-15.
- `2026-11-11-0907-try-func-matches-a-getter-of-any-field-of-the-same-global`: Folded into docs/decompiling.md#inline-copies-and-function-order on 2026-11-15.
- `2026-11-11-0911-a-block-between-two-files-is-a-code-less-file-in-androids-order`: Folded into docs/decompiling.md#constants-and-data on 2026-11-15.
- `2026-11-11-1048-cl-sinks-pushes-past-a-straight-early-return`: Folded into docs/decompiling.md#callee-saved-saves on 2026-11-15.
- `2026-11-11-1230-an-else-after-the-first-return-keeps-its-copy-of-the-shared-return`: Folded into docs/decompiling.md#tests-and-branches on 2026-11-15.
- `2026-11-11-1230-an-integer-instruction-ahead-of-an-x87-one-isnt-moved-by-pads-or-flags`: Folded into docs/decompiling.md#the-scheduler on 2026-11-15.
- `2026-11-11-1316-a-shared-last-test-is-an-if-returning-false-and-a-return-true`: Folded into docs/decompiling.md#tests-and-branches on 2026-11-15.
- `2026-11-11-1400-a-local-set-before-an-arguments-last-use-gets-its-own-slot`: Folded into docs/decompiling.md#the-stack-frame on 2026-11-15.
- `2026-11-11-1405-a-blocks-bss-place-between-two-files-globals-names-its-file`: Folded into docs/decompiling.md#constants-and-data on 2026-11-15.
- `2026-11-11-1415-an-fild-fabs-of-a-zero-or-one-is-abs-of-a-comparison`: Folded into docs/decompiling.md#tests-and-branches on 2026-11-15.
- `2026-11-11-1426-a-jump-table-whose-entries-all-go-to-one-block-is-separate-identical-cases`: Folded into docs/decompiling.md#tests-and-branches on 2026-11-15.
- `2026-11-11-1426-a-return-false-with-a-copy-of-its-own-is-a-positive-test-and-two-returns`: Folded into docs/decompiling.md#tests-and-branches on 2026-11-15.
- `2026-11-11-1443-an-offset-set-member-by-member-moves-the-loops-pointer-to-y`: Folded into docs/decompiling.md#loops-and-16-bit-values on 2026-11-15.
- `2026-11-11-1503-a-product-chain-keeps-its-order-as-one-statement-per-factor`: Folded into docs/decompiling.md#floats on 2026-11-15.
- `2026-11-11-1504-two-else-ifs-with-the-same-body-keep-their-own-copies`: Folded into docs/decompiling.md#tests-and-branches on 2026-11-15.
- `2026-11-11-1514-a-clamp-in-two-statements-tests-the-low-bound-first`: Folded into docs/decompiling.md#floats on 2026-11-15.
- `2026-11-11-1525-parentheses-round-a-right-hand-side-reschedule-it`: Folded into docs/decompiling.md#floats on 2026-11-15.
- `2026-11-11-1540-a-calls-inline-weight-follows-the-loops-and-branches-ahead-of-it`: Folded into docs/decompiling.md#cl-13s-inliner-weights on 2026-11-15.
- `2026-11-11-1551-a-draft-compiled-in-the-matching-build-emits-the-copies-only-it-uses`: Folded into docs/decompiling.md#inline-copies-and-function-order on 2026-11-15.
- `2026-11-11-1636-parentheses-move-an-integer-instruction-across-an-fmul-by-a-constant`: Folded into docs/decompiling.md#the-scheduler on 2026-11-15.
- `2026-11-11-1637-a-ternary-initialiser-as-an-if-else-reorders-a-later-float-expression`: Folded into docs/decompiling.md#floats on 2026-11-15.
- `2026-11-11-1638-a-null-search-result-jumping-to-the-epilogue-is-a-test-round-the-stores`: Folded into docs/decompiling.md#tests-and-branches on 2026-11-15.
- `2026-11-11-1642-a-folded-repeat-of-a-null-test-keeps-the-call-after-it-out-of-line`: Folded into docs/decompiling.md#cl-13s-inliner-weights on 2026-11-15.
- `2026-11-11-1646-whether-a-square-pops-its-operand-follows-an-earlier-operator-minus`: Folded into docs/decompiling.md#floats on 2026-11-15.
- `2026-11-11-1708-a-result-set-to-null-again-before-a-break-keeps-its-register`: Folded into docs/decompiling.md#the-register-allocator on 2026-11-15.
- `2026-11-11-1723-a-squares-kept-operand-is-a-function-wide-budget-spent-in-source-order`: Folded into docs/decompiling.md#the-x87-stack on 2026-11-15.
- `2026-11-11-1906-an-argument-loaded-into-eax-and-taken-with-lea-is-the-9044-compilers`: Folded into docs/decompiling.md#compiler on 2026-11-15.
- `2026-11-11-1941-a-formula-repeated-through-a-file-can-be-a-macro-whose-parentheses-a-call-needs`: Folded into docs/decompiling.md#reads-arguments-and-copies on 2026-11-15.
- `2026-11-11-2038-whiles-ahead-of-a-call-compound-its-inline-weight`: Folded into docs/decompiling.md#cl-13s-inliner-weights on 2026-11-15.
- `2026-11-11-2121-a-copy-belongs-to-the-run-of-the-first-file-that-emits-it`: Folded into docs/decompiling.md#inline-copies-and-function-order on 2026-11-15.
- `2026-11-11-2325-vc6-keeps-a-two-iteration-for-loop`: Folded into docs/decompiling.md#compiler on 2026-11-15.
- `2026-11-11-2330-vc6-needs-no-argument-copies-do-whiles-or-extern-file-statics`: Folded into docs/decompiling.md#compiler on 2026-11-15.
- `2026-11-11-2331-a-workaround-that-waited-on-a-header-can-go-once-the-header-has-it`: Folded into docs/decompiling.md#reads-arguments-and-copies on 2026-11-15.
- `2026-11-11-2338-vc6-drops-a-static-whose-only-out-of-line-caller-is-a-draft`: Folded into docs/decompiling.md#vc6s-inliner on 2026-11-15.
- `2026-11-11-2347-a-bool-inlines-return-form-decides-whether-its-result-goes-through-memory`: Folded into docs/decompiling.md#inline-copies-and-function-order on 2026-11-15.
- `2026-11-12-0018-vc6-inlines-a-helper-whose-body-is-a-few-statements-smaller`: Folded into docs/decompiling.md#vc6s-inliner on 2026-11-15.
- `2026-11-12-0024-vc6-epilogues-follow-where-the-source-returns`: Folded into docs/decompiling.md#compiler on 2026-11-15.
- `2026-11-12-0115-an-inline-most-callers-call-score-every-call-site`: Folded into docs/decompiling.md#cl-13s-inliner-weights on 2026-11-15.
- `2026-11-12-0130-vc6-inlines-each-level-in-turn-within-a-budget-set-by-the-callers-size`: Folded into docs/decompiling.md#vc6s-inliner on 2026-11-15.
- `2026-11-12-0145-vc6-orders-a-returned-or-chain-its-own-way`: Folded into docs/decompiling.md#compiler on 2026-11-15.
- `2026-11-12-0254-vc6-small-forms-that-matched-renderware-drafts`: Folded into docs/decompiling.md#compiler on 2026-11-15.
- `2026-11-12-0320-vc6-a-dword-compare-loop-is-an-inlined-helper-not-memcmp`: Folded into docs/decompiling.md#vc6s-inliner on 2026-11-15.
- `2026-11-12-0330-a-class-parameter-with-a-destructor-keeps-a-call-out-of-line`: Folded into docs/decompiling.md#the-logging-compiler on 2026-11-15.
- `2026-11-12-0341-vc6-reaches-a-structures-arrays-through-locals-the-source-had`: Folded into docs/decompiling.md#compiler on 2026-11-15.
- `2026-11-12-0426-vc6-a-field-the-original-loads-at-an-arms-start-is-read-into-a-local-there`: Folded into docs/decompiling.md#compiler on 2026-11-15.
- `2026-11-12-0907-a-bool-getters-copy-that-sets-al-alone-wants-a-ternary-and-a-byte-getter-that-extends-returns-int`: Folded into docs/decompiling.md#reads-arguments-and-copies on 2026-11-15.
- `2026-11-12-0911-vc6-register-and-slot-choice-ignore-declarations`: Folded into docs/decompiling.md#compiler on 2026-11-15.
- `2026-11-12-1008-vc6-assignments-sunk-into-the-branches-that-need-them`: Folded into docs/decompiling.md#compiler on 2026-11-15.
- `2026-11-12-1111-vc6-a-cl13-forceinline-helper-spends-the-inline-budget-the-original-had-left`: Folded into docs/decompiling.md#vc6s-inliner on 2026-11-15.
- `2026-11-12-1215-vc6-a-pointer-worked-out-again-into-its-slot-is-a-reassignment-in-the-source`: Folded into docs/decompiling.md#compiler on 2026-11-15.
- `2026-11-12-1240-process-dw-cammancam-follows-ghandshakers-symbol-number-mod-64`: Folded into docs/decompiling.md#count-fragile-functions on 2026-11-15.
- `2026-11-12-1243-vc6-a-result-local-in-an-inlined-callee-changes-what-else-is-inlined`: Folded into docs/decompiling.md#vc6s-inliner on 2026-11-15.
- `2026-11-12-1301-a-cvector-temporary-assigned-to-a-matrix-row-costs-frame-on-both-compilers`: Folded into docs/decompiling.md#reads-arguments-and-copies on 2026-11-15.
- `2026-11-12-1302-cl13-and-vc10-disagree-on-a-plus-equals-of-a-difference`: Folded into docs/decompiling.md#reads-arguments-and-copies on 2026-11-15.
- `2026-11-12-1325-cl13-a-zero-store-goes-where-its-statement-is-not-where-it-is-declared`: Folded into docs/decompiling.md#the-register-allocator on 2026-11-15.
- `2026-11-12-1329-a-second-copy-of-a-float-literal-is-a-named-constant`: Folded into docs/decompiling.md#reads-arguments-and-copies on 2026-11-15.
- `2026-11-12-1334-vc6-a-zero-stored-ahead-of-the-first-test-and-a-flag-set-true-at-its-declaration`: Folded into docs/decompiling.md#compiler on 2026-11-15.
- `2026-11-12-1349-count-fragile-functions-follow-string-literals-symbol-numbers`: Folded into docs/decompiling.md#count-fragile-functions on 2026-11-15.
- `2026-11-12-1418-rects-drawn-from-crect-temporaries`: Folded into docs/decompiling.md#reads-arguments-and-copies on 2026-11-15.
- `2026-11-12-1421-count-fragile-headroom-camera-and-pedgroup`: Folded into docs/decompiling.md#count-fragile-functions on 2026-11-15.
- `2026-11-12-1504-brackets-round-a-scaled-size-put-its-fiadd-before-the-push`: Folded into docs/decompiling.md#reads-arguments-and-copies on 2026-11-15.
- `2026-11-12-1507-symbol-number-windows-are-cls-constant-temporaries-order`: Folded into docs/decompiling.md#count-fragile-functions on 2026-11-15.
- `2026-11-12-1513-an-inline-written-with-if-and-returns-turns-a-float-sum-round`: Folded into docs/decompiling.md#reads-arguments-and-copies on 2026-11-15.
- `2026-11-12-1540-valued-locals-sweeps-need-0-to-63-and-can-be-a-threshold`: Folded into docs/decompiling.md#count-fragile-functions on 2026-11-15.
- `2026-11-12-1543-cl13-a-commutative-x87-loads-order-follows-a-function-wide-count-period-4`: Folded into docs/decompiling.md#operand-order on 2026-11-15.
- `2026-11-12-1543-vc6-the-reload-order-where-a-loops-exits-join-follows-an-inlined-callbacks-error-arm`: Folded into docs/decompiling.md#compiler on 2026-11-15.
- `2026-11-12-1603-a-global-read-for-several-locals-loads-into-the-last-ones-register`: Folded into docs/decompiling.md#the-register-allocator on 2026-11-15.
- `2026-11-12-1608-a-switch-with-no-default-reloads-the-argument-for-the-unset-value`: Folded into docs/decompiling.md#the-block-layout on 2026-11-15.
- `2026-11-12-1609-a-magnitude2d-keeps-y-on-the-x87-stack-by-how-much-cvector-work-the-function-has`: Folded into docs/decompiling.md#the-x87-stack on 2026-11-15.
- `2026-11-12-1610-a-pointer-into-a-buffer-outranks-the-buffer-and-its-offset`: Folded into docs/decompiling.md#the-register-allocator on 2026-11-15.
- `2026-11-12-1612-cl13-named-float-temporaries-move-the-x87-add-order-count`: Folded into docs/decompiling.md#operand-order on 2026-11-15.
- `2026-11-12-1615-an-or-early-return-moves-which-arm-keeps-a-shared-tail`: Folded into docs/decompiling.md#the-block-layout on 2026-11-15.
- `2026-11-12-1622-the-valued-locals-threshold-is-c2s-temporaries-moving-in-steps-of-32`: Folded into docs/decompiling.md#count-fragile-functions on 2026-11-15.
- `2026-11-12-1628-a-call-after-the-arms-is-copied-into-each-with-one-allocation`: Folded into docs/decompiling.md#the-block-layout on 2026-11-15.
- `2026-11-12-1637-a-calls-pushes-among-float-stores-move-with-code-before-an-earlier-call`: Folded into docs/decompiling.md#the-scheduler on 2026-11-15.
- `2026-11-12-1640-a-bracketed-sum-inside-magnitude`: Folded into docs/decompiling.md#cvector-and-cplaceable on 2026-11-15.
- `2026-11-12-1651-a-vector-given-to-issphere-visible-stays-unescaped-as-its-body-is-a-header-inline`: Folded into docs/decompiling.md#inline-copies-and-function-order on 2026-11-15.
- `2026-11-12-1657-vc6-a-kept-plugin-offset-sums-registers-follow-pushed-globals-symbol-numbers`: Folded into docs/decompiling.md#compiler on 2026-11-15.
- `2026-11-12-1706-vc6-base-and-index-follow-live-range-numbers`: Folded into docs/decompiling.md#compiler on 2026-11-15.
- `2026-11-12-1726-cl-13-has-no-inline-budget-below-about-68000-units`: Folded into docs/decompiling.md#cl-13s-inliner-weights on 2026-11-15.
- `2026-11-12-1732-cl13-what-orders-a-commutative-x87-ops-operands`: Folded into docs/decompiling.md#operand-order on 2026-11-15.
- `2026-11-12-1810-a-called-helper-placed-after-its-caller-is-in-another-file`: Folded into docs/decompiling.md#cl-13s-inliner-weights on 2026-11-15.
- `2026-11-12-1913-arms-after-the-epilogue-are-a-second-test`: Folded into docs/decompiling.md#the-block-layout on 2026-11-15.
- `2026-11-12-1920-process-arrest-cam-one-follows-two-symbols-buckets-and-the-windows-arent-crossings`: Folded into docs/decompiling.md#count-fragile-functions on 2026-11-15.
- `2026-11-12-2021-how-a-store-or-read-is-addressed-says-which-name-the-source-used`: Folded into docs/decompiling.md#reads-arguments-and-copies on 2026-11-15.
- `2026-11-12-2053-units-for-game-unknown`: Folded into docs/decompiling.md#hand-written-assembly on 2026-11-15.
- `2026-11-12-2235-2019s-magnitude-matches-two-more-drafts`: Folded into docs/decompiling.md#cvector-and-cplaceable on 2026-11-15.
- `2026-11-12-2326-j-adds-ten-symbols-through-xutility`: Folded into docs/decompiling.md#compiler on 2026-11-15.
- `2026-11-13-0007-a-load-ahead-of-a-calls-result-test-means-the-result-was-stored`: Folded into docs/decompiling.md#tests-and-branches on 2026-11-14.
- `2026-11-13-0008-a-float-select-stored-with-fstp-in-each-arm-is-a-named-local`: Folded into docs/decompiling.md#floats on 2026-11-14.
- `2026-11-13-0008-what-only-a-named-local-gives`: Superseded by docs/symptoms/2026-11-14-0434-a-local-the-asm-needs-can-be-the-dwarfs-under-another-name-or-place.md: its "take the local as the original's" doesn't hold, as without a DWARF local the asm alone isn't evidence for one (decompiling.md#the-originals-debug-info).
- `2026-11-13-0042-cl-adds-no-store-or-op-the-source-lacks`: Folded into docs/decompiling.md#statements-the-asm-shows on 2026-11-14.
- `2026-11-13-0042-xor-of-two-bools-is-a-caret-in-the-source`: Folded into docs/decompiling.md#tests-and-branches on 2026-11-14.
- `2026-11-13-0054-camera-cpp-windows-after-the-inline-issphere-visible-text-h-at-androids-neighbour`: Folded into docs/decompiling.md#count-fragile-functions on 2026-11-14.
- `2026-11-13-0108-freed-symbols-wrap-mod-64-so-aim-for-a-window`: Folded into docs/decompiling.md#count-fragile-functions on 2026-11-14.
- `2026-11-13-0111-a-flag-from-an-or-chain-written-as-one-initialiser`: Folded into docs/decompiling.md#tests-and-branches on 2026-11-14.
- `2026-11-13-0111-two-flags-with-one-start-value-swap-cl-and-dl`: Folded into docs/decompiling.md#the-register-allocator on 2026-11-15.
- `2026-11-13-0128-dead-local-count-windows-sit-anywhere-from-4-to-24`: Folded into docs/decompiling.md#count-fragile-functions on 2026-11-14.
- `2026-11-13-0207-an-unused-locals-hit-is-often-an-android-local-the-pc-draft-dropped`: Folded into docs/decompiling.md#androids-unused-declarations on 2026-11-14.
- `2026-11-13-0230-getrandomtruefalse-as-if-else-stores-its-bool-through-al`: Folded into docs/decompiling.md#inline-copies-and-function-order on 2026-11-14.
- `2026-11-13-0230-process-dw-helichasecam-follows-ghcms-symbol-number`: Folded into docs/decompiling.md#count-fragile-functions on 2026-11-14.
- `2026-11-13-0243-the-scheduler-and-x87-stack-are-logged-and-operand-order-is-neither`: Folded into docs/decompiling.md#operand-order on 2026-11-14.
- `2026-11-13-0252-vc6-forceinline-helpers-leave-the-callers-budget-for-a-static-the-original-calls`: Folded into docs/decompiling.md#vc6s-inliner on 2026-11-14.
- `2026-11-13-0253-the-block-layout-is-logged-and-says-which-copy-a-cross-jump-keeps`: Folded into docs/decompiling.md#the-block-layout on 2026-11-14.
- `2026-11-13-0308-a-renderware-matrix-inverse-is-rwmat03inv`: Folded into docs/decompiling.md#operand-order on 2026-11-14.
- `2026-11-13-0308-the-locals-count-is-the-functions-own-including-inlined-copies`: Folded into docs/decompiling.md#count-fragile-functions on 2026-11-14.
- `2026-11-13-0337-a-constant-copied-twice-into-a-flag-gives-the-flag-and-the-constant-ebx`: Folded into docs/decompiling.md#the-register-allocator on 2026-11-14.
- `2026-11-13-0342-operand-order-is-logged-ranks-from-c2s-symbol-numbers`: Folded into docs/decompiling.md#operand-order on 2026-11-14.
- `2026-11-13-0345-a-static-functions-register-argument-is-where-the-callee-keeps-it`: Folded into docs/decompiling.md#the-register-allocator on 2026-11-14.
- `2026-11-13-0345-two-early-tests-joined-by-or-share-the-later-returns-epilogue`: Folded into docs/decompiling.md#tests-and-branches on 2026-11-14.
- `2026-11-13-0349-vc6-inlines-by-size-against-a-budget-and-the-log-shows-both`: Folded into docs/decompiling.md#vc6s-inliner on 2026-11-14.
- `2026-11-13-0350-identical-case-bodies-get-rotating-scratch-registers-so-count-the-cases`: Folded into docs/decompiling.md#the-register-allocator on 2026-11-14.
- `2026-11-13-0353-bracket-pseudo-instructions-move-the-schedulers-80-instruction-region-breaks`: Folded into docs/decompiling.md#the-scheduler on 2026-11-14.
- `2026-11-13-0354-equal-priority-stores-issue-in-source-order`: Folded into docs/decompiling.md#the-scheduler on 2026-11-14.
- `2026-11-13-0356-a-loop-cl-unrolls-whole-turns-an-unrelated-x87-add-round-write-the-statements-out`: Folded into docs/decompiling.md#loops-and-16-bit-values on 2026-11-14.
- `2026-11-13-0404-a-break-inside-the-arm-keeps-a-case-tail-copy`: Folded into docs/decompiling.md#the-block-layout on 2026-11-14.
- `2026-11-13-0404-a-late-register-save-follows-the-early-returns-place`: Folded into docs/decompiling.md#the-register-allocator on 2026-11-15.
- `2026-11-13-0404-a-store-beside-a-threaded-flag-keeps-the-later-copy`: Folded into docs/decompiling.md#the-block-layout on 2026-11-14.
- `2026-11-13-0404-tail-merges-keep-the-first-or-the-last-copy`: Folded into docs/decompiling.md#the-block-layout on 2026-11-14.
- `2026-11-13-0405-a-copied-build-folder-has-a-stale-logging-c2`: Folded into docs/decompiling.md#the-logging-compiler on 2026-11-14.
- `2026-11-13-0407-a-declared-local-android-never-uses-names-a-subexpression`: Folded into docs/decompiling.md#androids-unused-declarations on 2026-11-14.
- `2026-11-13-0407-a-member-zeroed-before-a-vector-scale-is-stored-twice`: Folded into docs/decompiling.md#reads-arguments-and-copies on 2026-11-15.
- `2026-11-13-0407-each-branchs-own-return-false-orders-the-last-calls-this`: Folded into docs/decompiling.md#reads-arguments-and-copies on 2026-11-14.
- `2026-11-13-0407-the-locals-count-has-period-32-and-removing-locals-counts-down`: Folded into docs/decompiling.md#count-fragile-functions on 2026-11-14.
- `2026-11-13-0426-a-vector-copied-member-by-member-load-store-load-store-is-declared-outside-the-loop`: Folded into docs/decompiling.md#loops-and-16-bit-values on 2026-11-14.
- `2026-11-13-0426-an-unnamed-stub-next-to-a-files-copies-androids-neighbouring-declaration-or-first-function`: Folded into docs/decompiling.md#inline-copies-and-function-order on 2026-11-14.
- `2026-11-13-0431-brackets-earlier-in-a-function-renumber-c2s-temporaries`: Folded into docs/decompiling.md#operand-order on 2026-11-14.
- `2026-11-13-0437-an-if-written-the-other-way-round-keeps-the-else-loops-entry-test`: Folded into docs/decompiling.md#tests-and-branches on 2026-11-14.
- `2026-11-13-0440-a-split-vectors-y-and-z-are-numbered-by-the-whole-function`: Folded into docs/decompiling.md#operand-order on 2026-11-14.
- `2026-11-13-0442-a-branch-that-wont-take-androids-form-can-wait-on-a-mismatch-further-down`: Folded into docs/decompiling.md#closing-a-near-miss on 2026-11-14.
- `2026-11-13-0442-a-vector-kept-on-the-x87-stack-across-calls-is-the-expression-written-at-each-use`: Folded into docs/decompiling.md#floats on 2026-11-14.
- `2026-11-13-0442-sums-shared-by-only-some-vertices-are-vectors-built-with-their-zero-members`: Folded into docs/decompiling.md#floats on 2026-11-14.
- `2026-11-13-0442-the-scheduler-works-in-regions-of-82-nodes-and-dropped-float-copies-count`: Folded into docs/decompiling.md#the-scheduler on 2026-11-14.
- `2026-11-13-0452-a-return-at-the-functions-end-turns-round-which-copies-the-tail-merges-keep`: Folded into docs/decompiling.md#the-block-layout on 2026-11-14.
- `2026-11-13-0459-a-copys-source-used-after-the-copy-keeps-the-two-in-separate-registers`: Folded into docs/decompiling.md#the-register-allocator on 2026-11-14.
- `2026-11-13-0503-a-bracket-between-a-product-and-its-negation-holds-the-x87-chain-back`: Folded into docs/decompiling.md#the-scheduler on 2026-11-14.
- `2026-11-13-0503-renderstoredshadows-dot-products-wanted-androids-unused-colpoint`: Folded into docs/decompiling.md#androids-unused-declarations on 2026-11-14.
- `2026-11-13-0504-a-member-copied-onto-itself-is-a-product-with-a-constant-one`: Folded into docs/decompiling.md#androids-unused-declarations on 2026-11-14.
- `2026-11-13-0514-a-zero-register-the-draft-lacks-is-a-float-clamp-written-as-an-if`: Folded into docs/decompiling.md#the-register-allocator on 2026-11-14.
- `2026-11-13-0517-the-order-of-a-vectors-member-stores-numbers-its-members`: Folded into docs/decompiling.md#operand-order on 2026-11-14.
- `2026-11-13-0539-a-product-android-multiplies-by-zero-can-be-a-sine-of-a-zero-local`: Folded into docs/decompiling.md#androids-unused-declarations on 2026-11-14.
- `2026-11-13-0539-a-vectors-slots-in-another-order-are-androids-members-named-otherwise`: Folded into docs/decompiling.md#the-stack-frame on 2026-11-14.
- `2026-11-13-0539-two-copies-of-a-tail-scheduled-differently-are-two-copies-in-the-source`: Folded into docs/decompiling.md#the-block-layout on 2026-11-14.
- `2026-11-13-0551-a-probe-store-says-whether-a-missing-zero-register-is-one-reference-short`: Folded into docs/decompiling.md#the-register-allocator on 2026-11-14.
- `2026-11-13-0551-cases-that-fall-through-share-the-else-and-keep-the-constant-in-a-register`: Folded into docs/decompiling.md#the-block-layout on 2026-11-14.
- `2026-11-13-0558-a-flag-that-starts-true-and-is-cleared-moves-the-set-paths-body-past-the-epilogue`: Folded into docs/decompiling.md#the-block-layout on 2026-11-14.
- `2026-11-13-0610-a-count-kept-apart-from-the-index-and-walking-pointers-are-a-16-bit-loop-index`: Folded into docs/decompiling.md#loops-and-16-bit-values on 2026-11-14.
- `2026-11-13-0612-a-float-named-for-one-use-leaves-a-node-like-a-bracket-pair`: Folded into docs/decompiling.md#the-scheduler on 2026-11-14.
- `2026-11-13-0622-a-redundant-store-android-has-in-every-arm-is-only-in-some-of-the-originals`: Folded into docs/decompiling.md#androids-unused-declarations on 2026-11-14.
- `2026-11-13-0627-a-draft-thousands-of-bytes-off-can-be-a-few-statements-not-androids`: Folded into docs/decompiling.md#closing-a-near-miss on 2026-11-14.
- `2026-11-13-0627-a-named-float-for-an-inlined-dot-product-renumbers-c2s-temporaries`: Folded into docs/decompiling.md#operand-order on 2026-11-14.
- `2026-11-13-0628-stack-slots-are-packed-by-size-references-and-lifetimes-not-declarations`: Folded into docs/decompiling.md#the-stack-frame on 2026-11-14.
- `2026-11-13-0630-a-temporary-count-decides-wrapped-square-sums-and-an-leas-base`: Folded into docs/decompiling.md#operand-order on 2026-11-14.
- `2026-11-13-0632-a-local-in-another-locals-slot-can-be-that-local-in-the-original`: Folded into docs/decompiling.md#the-stack-frame on 2026-11-14.
- `2026-11-13-0638-an-else-arm-laid-out-first-is-the-test-written-the-other-way`: Folded into docs/decompiling.md#closing-a-near-miss on 2026-11-14.
- `2026-11-13-0639-a-product-cl-shares-and-the-original-recomputes-has-its-double-constant-grouped-first`: Folded into docs/decompiling.md#floats on 2026-11-14.
- `2026-11-13-0639-two-weaving-differences-a-region-apart-give-the-node-count-to-find`: Folded into docs/decompiling.md#the-scheduler on 2026-11-14.
- `2026-11-13-0645-a-dot-product-macros-brackets-order-its-squares`: Folded into docs/decompiling.md#operand-order on 2026-11-14.
- `2026-11-13-0645-a-store-scheduled-between-a-test-and-its-jump-is-the-statement-ahead-of-the-if`: Folded into docs/decompiling.md#tests-and-branches on 2026-11-14.
- `2026-11-13-0657-eh-states-give-the-source-order-of-two-branches-cl-laid-out-the-other-way-round`: Folded into docs/decompiling.md#the-block-layout on 2026-11-14.
- `2026-11-13-0707-a-shared-block-in-two-pieces-was-two-copies-merged-from-both-ends`: Folded into docs/decompiling.md#the-block-layout on 2026-11-15.
- `2026-11-13-0710-a-frame-tie-follows-two-reloads-order-which-follows-a-constants-bucket`: Folded into docs/decompiling.md#the-stack-frame on 2026-11-14.
- `2026-11-13-0710-code-cl-merges-afterwards-counts-twice-when-the-frame-is-packed`: Folded into docs/decompiling.md#the-stack-frame on 2026-11-14.
- `2026-11-13-0710-two-spill-slots-swapped-can-be-an-operand-order`: Folded into docs/decompiling.md#operand-order on 2026-11-14.
- `2026-11-13-0717-a-global-zeroed-with-the-memsets-eax-beside-floats-is-a-float`: Folded into docs/decompiling.md#constants-and-data on 2026-11-14.
- `2026-11-13-0717-vc6-offers-a-function-of-175-or-more-only-if-inline-or-a-static-with-one-caller`: Folded into docs/decompiling.md#vc6s-inliner on 2026-11-14.
- `2026-11-13-0717-vc6-two-callers-that-share-a-start-and-inline-fewer-calls-have-it-as-a-function`: Folded into docs/decompiling.md#vc6s-inliner on 2026-11-14.
- `2026-11-13-0720-a-callee-that-only-stores-through-a-pointer-lets-the-caller-drop-the-locals-store`: Folded into docs/decompiling.md#the-stack-frame on 2026-11-14.
- `2026-11-13-0721-a-not-worked-out-again-at-each-call-had-a-flag-ored-in-that-the-arm-knows-is-false`: Folded into docs/decompiling.md#tests-and-branches on 2026-11-14.
- `2026-11-13-0721-a-select-in-an-unrolled-loops-macro-argument-is-worked-out-in-each-copy`: Folded into docs/decompiling.md#loops-and-16-bit-values on 2026-11-14.
- `2026-11-13-0721-flyingcontrols-statements-read-off-the-x87-code`: Folded into docs/decompiling.md#closing-a-near-miss on 2026-11-14.
- `2026-11-13-0723-vc6-a-callee-expanded-many-times-its-return-form-decides-where-its-own-callee-stops`: Folded into docs/decompiling.md#vc6s-inliner on 2026-11-14.
- `2026-11-13-0726-a-bracket-round-a-vectors-scalar-is-a-scheduler-node-in-an-uncapped-region-too`: Folded into docs/decompiling.md#the-scheduler on 2026-11-14.
- `2026-11-13-0726-a-local-in-two-of-the-originals-slots-is-two-variables-and-locals-it-cant-pack-together-are-one`: Folded into docs/decompiling.md#the-stack-frame on 2026-11-14.
- `2026-11-13-0732-a-second-bracket-after-a-float-result-makes-the-next-load-wait-for-it`: Folded into docs/decompiling.md#the-scheduler on 2026-11-14.
- `2026-11-13-0756-a-compares-two-calls-are-ordered-by-cl`: Folded into docs/decompiling.md#where-the-numbers-come-from on 2026-11-15.
- `2026-11-13-0756-a-destructor-call-per-return-counts-for-the-frame`: Folded into docs/decompiling.md#the-stack-frame on 2026-11-14.
- `2026-11-13-0756-an-address-passed-local-is-live-with-everything-after-it`: Folded into docs/decompiling.md#the-stack-frame on 2026-11-14.
- `2026-11-13-0801-a-failing-return-laid-out-last-is-the-rest-inside-an-if-with-the-return-after-it`: Folded into docs/decompiling.md#the-block-layout on 2026-11-14.
- `2026-11-13-0801-a-member-only-reached-through-inline-operators-is-numbered-late`: Folded into docs/decompiling.md#androids-unused-declarations on 2026-11-14.
- `2026-11-13-0801-the-inline-weight-is-the-cost-over-the-blocks-frequency-and-a-for-leaks-its-loop`: Folded into docs/decompiling.md#cl-13s-inliner-weights on 2026-11-14.
- `2026-11-13-0804-a-region-edge-one-node-off-is-a-macros-brackets-in-an-inlined-helper`: Folded into docs/decompiling.md#the-scheduler on 2026-11-14.
- `2026-11-13-0807-an-inline-getter-is-one-more-symbol-and-moves-a-sums-term-order`: Folded into docs/decompiling.md#operand-order on 2026-11-14.
- `2026-11-13-0813-a-clamp-left-under-a-product-and-popped-after-was-assigned-to-its-local`: Folded into docs/decompiling.md#floats on 2026-11-14.
- `2026-11-13-0813-a-limit-stored-in-both-arms-keeps-the-limited-float-in-memory`: Folded into docs/decompiling.md#floats on 2026-11-14.
- `2026-11-13-0827-a-float-cast-fabs-for-cmaths-abs-moves-the-symbol-count-and-fabsf-doesnt`: Folded into docs/decompiling.md#operand-order on 2026-11-14.
- `2026-11-13-0834-an-else-arm-after-the-join-and-values-not-forwarded-are-a-flag-tested-twice`: Folded into docs/decompiling.md#the-block-layout on 2026-11-14.
- `2026-11-13-0846-each-or-term-of-a-test-on-a-constant-argument-costs-the-inliner-four`: Folded into docs/decompiling.md#cl-13s-inliner-weights on 2026-11-14.
- `2026-11-13-0857-a-switch-cases-frequency-and-what-a-verdict-needs-from-early`: Folded into docs/decompiling.md#cl-13s-inliner-weights on 2026-11-14.
- `2026-11-13-0903-a-difference-stored-back-into-its-variables-slot-is-a-compound-assignment`: Folded into docs/decompiling.md#the-register-allocator on 2026-11-14.
- `2026-11-13-0912-a-local-in-two-slots-is-two-variables-and-two-locals-in-one-slot-can-be-one`: Folded into docs/decompiling.md#the-stack-frame on 2026-11-14.
- `2026-11-13-0922-a-named-byte-local-for-a-converted-float-and-a-zero-register-for-every-flag`: Folded into docs/decompiling.md#the-register-allocator on 2026-11-15.
- `2026-11-13-0922-a-sum-of-a-c2-temporary-and-a-local-follows-the-locals-pool`: Folded into docs/decompiling.md#operand-order on 2026-11-14.
- `2026-11-13-0922-an-inline-getters-result-is-a-live-range-that-lifts-its-blocks-weight`: Folded into docs/decompiling.md#the-register-allocator on 2026-11-14.
- `2026-11-13-0922-the-scheduler-issues-two-nodes-a-cycle-and-never-two-x87-ones`: Folded into docs/decompiling.md#the-scheduler on 2026-11-14.
- `2026-11-13-0932-a-constant-at-both-of-two-addresses-is-a-file-constant-beside-the-literal`: Folded into docs/decompiling.md#constants-and-data on 2026-11-14.
- `2026-11-13-0932-stores-after-a-call-one-place-late-want-a-pseudo-instruction-ahead-of-the-call`: Folded into docs/decompiling.md#the-scheduler on 2026-11-14.
- `2026-11-13-0946-camera-cpps-three-pins-measured-jointly-the-busted-string-has-a-window-of-its-own`: Folded into docs/decompiling.md#count-fragile-functions on 2026-11-14.
- `2026-11-13-1006-vc6-a-value-packed-back-into-its-own-variable-keeps-its-register`: Folded into docs/decompiling.md#the-register-allocator on 2026-11-14.
- `2026-11-13-1006-vc6-packs-the-frame-by-block-and-a-merged-copy-reads-a-compares-globals-the-other-way`: Folded into docs/decompiling.md#the-stack-frame on 2026-11-14.
- `2026-11-13-1006-vc6-pulls-a-jumps-target-up-as-far-as-its-first-jump-so-block-order-gives-statement-order`: Folded into docs/decompiling.md#vc6s-block-layout on 2026-11-14.
- `2026-11-13-1009-a-compare-with-a-double-zero-is-a-literal-without-its-f`: Folded into docs/decompiling.md#floats on 2026-11-14.
- `2026-11-13-1009-a-literal-where-the-original-reads-a-writable-float-is-a-static`: Folded into docs/decompiling.md#constants-and-data on 2026-11-14.
- `2026-11-13-1009-every-product-pair-turned-round-is-the-member-pointers-temporaries-one-off-mod-4`: Folded into docs/decompiling.md#operand-order on 2026-11-14.
- `2026-11-13-1009-is-at-both-only-counts-when-both-addresses-hold-the-literals-bytes`: Folded into docs/decompiling.md#constants-and-data on 2026-11-14.
- `2026-11-13-1012-androids-unused-declarations-number-the-locals-after-them-into-c2s-next-pool`: Folded into docs/decompiling.md#androids-unused-declarations on 2026-11-14.
- `2026-11-13-1012-scratch-registers-one-turn-behind-from-a-calls-argument-on-are-an-inline-getter-where-the-original-read-the-member`: Folded into docs/decompiling.md#the-register-allocator on 2026-11-14.
- `2026-11-13-1014-a-push-and-faddp-swapped-wants-brackets-round-the-product-the-faddp-adds`: Folded into docs/decompiling.md#the-scheduler on 2026-11-14.
- `2026-11-13-1059-a-frame-of-112-bytes-has-no-local-in-an-arguments-slot`: Folded into docs/decompiling.md#the-stack-frame on 2026-11-14.
- `2026-11-13-1135-a-result-set-in-the-arm-that-cant-fail-moves-the-failing-return-last`: Folded into docs/decompiling.md#the-block-layout on 2026-11-14.
- `2026-11-13-1135-a-statics-argument-comes-in-eax-when-its-last-use-is-early`: Folded into docs/decompiling.md#the-register-allocator on 2026-11-14.
- `2026-11-13-1135-a-struct-local-declared-in-its-block-lets-its-stores-wait-for-later-loads`: Folded into docs/decompiling.md#the-stack-frame on 2026-11-14.
- `2026-11-13-1135-an-arm-laid-out-ahead-of-its-own-test-is-the-first-of-two-copies`: Folded into docs/decompiling.md#the-block-layout on 2026-11-14.
- `2026-11-13-1147-vc6-a-value-stored-once-after-a-switch-keeps-every-case-in-one-register`: Folded into docs/decompiling.md#vc6s-block-layout on 2026-11-14.
- `2026-11-13-1147-vc6-an-arm-threaded-into-a-later-test-leaves-that-tests-arm-mid-function`: Folded into docs/decompiling.md#vc6s-block-layout on 2026-11-14.
- `2026-11-13-1158-a-joins-float-store-behind-the-flags-test-is-a-macros-brackets-in-the-arm-that-lacks-them`: Folded into docs/decompiling.md#the-scheduler on 2026-11-14.
- `2026-11-13-1158-data-that-differs-past-a-globals-own-bytes-is-padding-where-the-original-has-the-next-definitions`: Folded into docs/decompiling.md#constants-and-data on 2026-11-14.
- `2026-11-13-1202-vc6-a-failing-path-after-the-return-with-its-own-copy-of-a-store-is-an-inlined-callees-early-return`: Folded into docs/decompiling.md#the-block-layout on 2026-11-14.
- `2026-11-13-1204-a-register-priority-thats-short-can-be-an-arm-written-twice-that-cross-jumping-merged`: Folded into docs/decompiling.md#the-register-allocator on 2026-11-14.
- `2026-11-13-1204-cross-jumping-always-merges-a-copy-that-starts-after-a-jump-and-others-only-above-a-cost-of-20`: Folded into docs/decompiling.md#the-block-layout on 2026-11-14.
- `2026-11-13-1211-a-position-copied-in-each-arm-of-getpositions-test-is-the-other-branchs-copy-written-member-by-member`: Folded into docs/decompiling.md#reads-arguments-and-copies on 2026-11-14.
- `2026-11-13-1214-a-bool-tested-by-an-if-threads-to-constant-returns`: Folded into docs/decompiling.md#the-block-layout on 2026-11-14.
- `2026-11-13-1214-an-early-return-after-a-loop-isnt-merged-into-the-moved-end-block`: Folded into docs/decompiling.md#the-block-layout on 2026-11-15.
- `2026-11-13-1214-an-inlines-argument-temporary-takes-the-free-number-a-split-member-wanted`: Folded into docs/decompiling.md#operand-order on 2026-11-14.
- `2026-11-13-1214-one-slot-for-two-blocks-values-is-one-variable`: Folded into docs/decompiling.md#the-stack-frame on 2026-11-14.
- `2026-11-13-1218-a-pointer-copied-from-a-second-indexing-is-a-common-subexpression`: Folded into docs/decompiling.md#reads-arguments-and-copies on 2026-11-14.
- `2026-11-13-1218-a-range-check-on-an-unsigned-value-keeps-a-call-out-of-line`: Folded into docs/decompiling.md#cl-13s-inliner-weights on 2026-11-14.
- `2026-11-13-1219-vc6-a-load-ahead-of-a-tests-jump-is-both-arms-first-read-so-order-the-arms-locals`: Folded into docs/decompiling.md#vc6s-block-layout on 2026-11-14.
- `2026-11-13-1219-vc6-a-value-worked-out-once-ahead-of-a-loop-with-calls-or-stores-is-a-local-not-the-member`: Folded into docs/decompiling.md#loops-and-16-bit-values on 2026-11-14.
- `2026-11-13-1219-vc6-an-offset-added-once-behind-two-arms-is-a-pointer-local-and-it-moves-a-priority`: Folded into docs/decompiling.md#the-register-allocator on 2026-11-14.
- `2026-11-13-1223-a-float-that-is-only-copied-adds-no-scheduler-node`: Folded into docs/decompiling.md#the-scheduler on 2026-11-14.
- `2026-11-13-1223-tied-stores-in-another-order-can-be-a-statement-android-dropped`: Folded into docs/decompiling.md#androids-unused-declarations on 2026-11-14.
- `2026-11-13-1224-a-static-const-where-the-original-reads-the-shared-literal-moves-the-registers-too`: Folded into docs/decompiling.md#constants-and-data on 2026-11-14.
- `2026-11-13-1227-vc6-a-16-bit-member-saved-in-a-32-bit-local-takes-a-busy-register-and-moves-a-whole-path`: Folded into docs/decompiling.md#loops-and-16-bit-values on 2026-11-14.
- `2026-11-13-1230-vc6-a-hand-expanded-sdk-macro-is-smaller-than-the-macro-and-moves-the-inline-budget`: Folded into docs/decompiling.md#vc6s-inliner on 2026-11-14.
- `2026-11-13-1231-a-null-returned-by-its-own-xor-on-one-path-is-a-store-on-that-path`: Folded into docs/decompiling.md#the-register-allocator on 2026-11-14.
- `2026-11-13-1231-a-paren-node-takes-the-fadds-latency-so-the-fcomp-issues-before-the-integer-stores`: Folded into docs/decompiling.md#the-scheduler on 2026-11-14.
- `2026-11-13-1231-a-test-with-no-jump-is-the-originals-if-with-arms-that-compile-the-same`: Folded into docs/decompiling.md#tests-and-branches on 2026-11-14.
- `2026-11-13-1235-vc6-an-add-in-each-arm-is-a-statement-in-each-arm-and-a-byte-tested-with-test-and-cmp-is-an-if-chain`: Folded into docs/decompiling.md#tests-and-branches on 2026-11-14.
- `2026-11-13-1241-a-jump-table-whose-entry-for-0-is-defaults-block-is-case-0-with-an-empty-statement`: Folded into docs/decompiling.md#tests-and-branches on 2026-11-14.
- `2026-11-13-1241-one-local-at-two-offsets-in-the-original-is-two-variables`: Folded into docs/decompiling.md#the-stack-frame on 2026-11-14.
- `2026-11-13-1241-two-values-in-one-slot-across-anothers-load-are-one-variable-and-a-product-worked-out-at-each-use-is-assigned-before-each`: Folded into docs/decompiling.md#the-stack-frame on 2026-11-14.
- `2026-11-13-1243-vc6-an-offset-added-ahead-of-a-load-is-a-pointer-read-more-than-once-and-it-turns-the-scratch-registers`: Folded into docs/decompiling.md#the-register-allocator on 2026-11-14.
- `2026-11-13-1249-vc6-a-call-the-original-makes-is-a-budget-gap-the-log-measures-exactly`: Folded into docs/decompiling.md#vc6s-inliner on 2026-11-14.
- `2026-11-13-1254-vc6-a-call-the-original-keeps-and-the-draft-expands-gives-an-interval-for-a-functions-size`: Folded into docs/decompiling.md#vc6s-inliner on 2026-11-14.
- `2026-11-13-1257-a-member-read-again-with-nothing-between-is-the-object-written-out-a-second-time`: Folded into docs/decompiling.md#reads-arguments-and-copies on 2026-11-14.
- `2026-11-13-1258-bool-flags-shifted-into-a-sum-are-factored-into-a-shift-chain-multiplied-they-are-not`: Folded into docs/decompiling.md#reads-arguments-and-copies on 2026-11-14.
- `2026-11-13-1303-a-flag-test-that-jumps-to-the-store-is-in-the-same-or-as-the-other-tests`: Folded into docs/decompiling.md#tests-and-branches on 2026-11-14.
- `2026-11-13-1303-a-probe-store-in-each-block-says-where-a-priority-is-short`: Folded into docs/decompiling.md#the-register-allocator on 2026-11-14.
- `2026-11-13-1303-registers-permuted-round-a-switch-can-be-one-body-per-case-label`: Folded into docs/decompiling.md#the-register-allocator on 2026-11-14.
- `2026-11-13-1303-splitting-every-or-and-case-group-mechanically-finds-merged-copies`: Folded into docs/decompiling.md#closing-a-near-miss on 2026-11-14.
- `2026-11-13-1316-a-conversion-between-a-select-and-the-test-after-it-stops-the-jump-threading`: Folded into docs/decompiling.md#block-order-the-late-layout-pass-and-if-conversion on 2026-11-15.
- `2026-11-13-1316-a-global-stored-to-two-members-is-read-once-only-in-a-chain`: Folded into docs/decompiling.md#reads-arguments-and-copies on 2026-11-14.
- `2026-11-13-1316-a-reciprocal-multiplied-from-memory-where-the-original-keeps-it-is-a-vector-zeroed-member-by-member`: Folded into docs/decompiling.md#operand-order on 2026-11-14.
- `2026-11-13-1316-a-reference-local-for-a-pointer-member-is-the-extra-temporary-an-leas-base-wants`: Folded into docs/decompiling.md#operand-order on 2026-11-15.
- `2026-11-13-1331-a-range-not-coloured-yet-adds-its-preference-to-its-neighbours-scores`: Folded into docs/decompiling.md#the-register-allocator on 2026-11-14.
- `2026-11-13-1331-vc6-a-float-stored-and-read-from-memory-beside-one-left-on-the-stack-is-one-variable-assigned-again`: Folded into docs/decompiling.md#floats on 2026-11-14.
- `2026-11-13-1331-vc6-a-frame-12-bytes-short-with-a-vectors-stores-kept-is-a-vector-each-block-declares-for-itself`: Folded into docs/decompiling.md#the-stack-frame on 2026-11-14.
- `2026-11-13-1331-vc6-a-null-test-kept-on-a-pointer-already-read-through-is-the-read-spelled-out-again`: Folded into docs/decompiling.md#tests-and-branches on 2026-11-14.
- `2026-11-13-1331-vc6-a-second-read-the-original-doesnt-merge-with-the-first-goes-through-a-pointer-set-in-another-block`: Folded into docs/decompiling.md#reads-arguments-and-copies on 2026-11-14.
- `2026-11-13-1338-two-reloads-at-a-loops-latch-the-other-way-round-are-the-loop-pointers-first-read-ahead-of-the-null-initialisers`: Folded into docs/decompiling.md#the-stack-frame on 2026-11-14.
- `2026-11-13-1338-vc6-orders-a-sums-terms-by-symbol-number-and-a-bracketed-operand-goes-first`: Folded into docs/decompiling.md#vc6s-operand-order on 2026-11-14.
- `2026-11-13-1342-vc6-a-loaded-pointer-in-the-zeros-register-with-test-for-the-later-null-checks-is-a-member-read-more-than-once`: Folded into docs/decompiling.md#reads-arguments-and-copies on 2026-11-14.
- `2026-11-13-1344-a-float-one-bit-off-androids-decimal-is-degtorad-of-a-whole-number`: Folded into docs/decompiling.md#constants-and-data on 2026-11-14.
- `2026-11-13-1344-a-loop-cl-unrolls-whole-stores-from-a-zero-of-its-own`: Folded into docs/decompiling.md#loops-and-16-bit-values on 2026-11-14.
- `2026-11-13-1344-a-named-local-holding-a-member-read-is-not-a-paren-node`: Folded into docs/decompiling.md#operand-order on 2026-11-14.
- `2026-11-13-1344-a-product-kept-on-the-x87-stack-under-the-next-statements-is-used-twice-min-the-macro`: Folded into docs/decompiling.md#cmathsmin-and-max on 2026-11-14.
- `2026-11-13-1344-a-return-false-joined-by-or-goes-to-the-front-of-the-epilogues-list-two-ifs-keep-the-first-copy`: Folded into docs/decompiling.md#the-block-layout on 2026-11-14.
- `2026-11-13-1344-a-this-copy-ahead-of-the-argument-pop-after-a-call-is-two-copies-of-the-call-merged`: Folded into docs/decompiling.md#the-block-layout on 2026-11-14.
- `2026-11-13-1344-the-layout-pass-copies-a-join-into-each-arm-at-a-cost-of-20-and-an-immediate-store-costs-one-more`: Folded into docs/decompiling.md#block-order-the-late-layout-pass-and-if-conversion on 2026-11-15.
- `2026-11-13-1348-a-named-object-passed-by-lea-has-one-more-frame-reference-than-a-temporary`: Folded into docs/decompiling.md#constants-and-data on 2026-11-14.
- `2026-11-13-1348-one-callee-cant-be-inlined-at-a-cold-site-and-called-at-a-hotter-one`: Folded into docs/decompiling.md#cl-13s-inliner-weights on 2026-11-14.
- `2026-11-13-1351-a-flag-set-in-a-loop-cl-unrolls-is-threaded-only-when-written-out`: Folded into docs/decompiling.md#loops-and-16-bit-values on 2026-11-14.
- `2026-11-13-1351-a-load-and-test-split-by-an-fstp-is-a-bracket-node-missing-ahead-of-the-store`: Folded into docs/decompiling.md#the-scheduler on 2026-11-14.
- `2026-11-13-1353-vc6-floats-in-frame-slots-where-ours-take-a-dead-arguments-slot-are-a-vectors-members`: Folded into docs/decompiling.md#the-stack-frame on 2026-11-14.
- `2026-11-13-1359-a-count-probe-needs-initialised-locals-and-says-which-differences-are-the-count`: Folded into docs/decompiling.md#count-fragile-functions on 2026-11-14.
- `2026-11-13-1359-vc6-a-register-copy-before-a-loop-and-a-store-on-the-back-edge-are-source-statements`: Folded into docs/decompiling.md#reads-arguments-and-copies on 2026-11-14.
- `2026-11-13-1403-a-test-cl-threads-and-the-original-keeps-had-no-local-for-the-tested-value`: Folded into docs/decompiling.md#the-block-layout on 2026-11-14.
- `2026-11-13-1426-an-address-passed-locals-lifetime-starts-with-its-block`: Folded into docs/decompiling.md#the-stack-frame on 2026-11-14.
- `2026-11-13-1428-a-generated-variant-that-lowers-the-count-is-a-form-only-if-the-asm-has-it`: Folded into docs/decompiling.md#closing-a-near-miss on 2026-11-14.
- `2026-11-13-1428-every-comparison-turned-round-one-at-a-time-finds-the-ifs-over-loops`: Folded into docs/decompiling.md#loops-and-16-bit-values on 2026-11-15.
- `2026-11-13-1432-a-jump-table-from-zero-needs-the-low-cases-with-a-return-of-their-own`: Folded into docs/decompiling.md#tests-and-branches on 2026-11-14.
- `2026-11-13-1432-compiled-objects-can-already-emit-copies-nobody-accepted`: Folded into docs/decompiling.md#inline-copies-and-function-order on 2026-11-14.
- `2026-11-13-1432-max-with-the-variable-first-stores-it-back-unconditionally`: Folded into docs/decompiling.md#cmathsmin-and-max on 2026-11-14.
- `2026-11-13-1445-a-comparison-flip-kept-for-its-count-was-wrong-read-the-entry-tests-of-both-arms`: Folded into docs/decompiling.md#closing-a-near-miss on 2026-11-14.
- `2026-11-13-1445-a-variable-declared-once-for-several-loops-takes-a-dead-arguments-slot-ahead-of-a-busier-local`: Folded into docs/decompiling.md#the-stack-frame on 2026-11-14.
- `2026-11-13-1446-a-case-with-its-own-test-that-does-nothing-held-a-dead-statement`: Folded into docs/decompiling.md#tests-and-branches on 2026-11-14.
- `2026-11-13-1446-a-global-tested-after-a-loop-breaks-on-it-is-threaded-past-the-test-a-copy-is-not`: Folded into docs/decompiling.md#the-block-layout on 2026-11-14.
- `2026-11-13-1448-a-dot-products-reference-temporaries-count-every-named-local-anywhere-in-the-function`: Folded into docs/decompiling.md#operand-order on 2026-11-14.
- `2026-11-13-1451-a-flag-kept-in-a-register-that-nothing-reads-was-tested-by-an-if-whose-arms-compile-the-same`: Folded into docs/decompiling.md#tests-and-branches on 2026-11-14.
- `2026-11-13-1451-a-limit-that-pops-its-value-into-the-member-and-compares-from-memory-stores-in-both-arms-with-the-value-written-out-in-each`: Folded into docs/decompiling.md#floats on 2026-11-14.
- `2026-11-13-1451-a-loop-that-walks-the-other-of-two-arrays-had-a-walked-copy-of-each-pointer-declared-in-that-order`: Folded into docs/decompiling.md#loops-and-16-bit-values on 2026-11-14.
- `2026-11-13-1451-integer-instructions-one-place-late-all-through-a-block-are-one-pseudo-instruction-too-many-at-its-first-difference`: Folded into docs/decompiling.md#the-scheduler on 2026-11-14.
- `2026-11-13-1456-a-flag-test-as-a-bool-gives-a-bitfields-byte-read`: Folded into docs/decompiling.md#tests-and-branches on 2026-11-14.
- `2026-11-13-1456-an-inlines-argument-temporaries-are-loaded-in-argument-order`: Folded into docs/decompiling.md#operand-order on 2026-11-14.
- `2026-11-13-1456-vc6-an-early-return-gets-a-copy-of-the-epilogue`: Folded into docs/decompiling.md#vc6s-block-layout on 2026-11-14.
- `2026-11-13-1458-thousands-of-forms-of-a-leaf-function-in-one-vc6-compile-compared-by-bytes`: Folded into docs/decompiling.md#closing-a-near-miss on 2026-11-14.
- `2026-11-13-1458-vc6-integer-moves-a-place-early-or-late-among-x87-instructions-move-with-brackets-round-products`: Folded into docs/decompiling.md#vc6s-scheduler on 2026-11-14.
- `2026-11-13-1458-vc6-named-float-sums-added-in-another-order-are-the-ones-with-a-bracket-or-a-macro-in-them`: Folded into docs/decompiling.md#vc6s-operand-order on 2026-11-14.
- `2026-11-13-1501-a-nested-repeat-of-a-null-test-keeps-an-address-temporary-across-both-calls`: Folded into docs/decompiling.md#the-register-allocator on 2026-11-14.
- `2026-11-13-1501-vc6-a-weight-scaled-in-the-parameter-ranks-below-locals`: Folded into docs/decompiling.md#vc6s-operand-order on 2026-11-14.
- `2026-11-13-1501-vc6-also-allocates-registers-before-it-merges-copies`: Folded into docs/decompiling.md#the-register-allocator on 2026-11-14.
- `2026-11-13-1501-vc6-bracket-pairs-renumber-address-temporaries-mod-4`: Folded into docs/decompiling.md#vc6s-operand-order on 2026-11-14.
- `2026-11-13-1505-a-for-written-as-a-while-moves-the-inline-verdicts-behind-it`: Folded into docs/decompiling.md#closing-a-near-miss on 2026-11-14.
- `2026-11-13-1505-a-pointers-null-as-an-else-keeps-the-zero-register-live-at-the-tests-ahead-of-it`: Folded into docs/decompiling.md#the-register-allocator on 2026-11-14.
- `2026-11-13-1511-a-constant-kept-in-a-scratch-register-across-a-call-the-original-doesnt-keep-is-an-inline-callee`: Folded into docs/decompiling.md#the-register-allocator on 2026-11-14.
- `2026-11-13-1511-vc6-a-callee-defined-above-its-caller-moves-the-callers-registers`: Folded into docs/decompiling.md#inline-copies-and-function-order on 2026-11-14.
- `2026-11-13-1522-a-counters-xor-ahead-of-calls-the-original-makes-first-is-its-initialiser-written-at-the-loop`: Folded into docs/decompiling.md#loops-and-16-bit-values on 2026-11-15.
- `2026-11-13-1525-a-counter-read-back-in-an-unrolled-loops-first-pass-was-zeroed-earlier`: Folded into docs/decompiling.md#loops-and-16-bit-values on 2026-11-14.
- `2026-11-13-1532-vc6-schedules-in-regions-of-81-nodes-too-a-node-count-found-with-dummy-statements`: Folded into docs/decompiling.md#vc6s-scheduler on 2026-11-14.
- `2026-11-13-1533-two-loads-the-other-way-round-at-a-regions-start-follow-where-the-block-ends`: Folded into docs/decompiling.md#the-scheduler on 2026-11-15.
- `2026-11-13-1535-vc6-emits-a-static-after-its-first-caller-so-compare-the-objects-order`: Folded into docs/decompiling.md#inline-copies-and-function-order on 2026-11-14.
- `2026-11-13-1537-vc6-a-branch-laid-out-as-a-second-test-of-a-flag`: Folded into docs/decompiling.md#vc6s-block-layout on 2026-11-14.
- `2026-11-13-1606-an-inline-operators-x-terms-follow-its-reference-temporaries-numbers-mod-8`: Folded into docs/decompiling.md#operand-order on 2026-11-14.
- `2026-11-13-1606-an-xor-ahead-of-a-16-bit-load-goes-with-one-scheduler-node-more-in-its-block`: Folded into docs/decompiling.md#loops-and-16-bit-values on 2026-11-14.
- `2026-11-13-1609-reference-temporaries-come-after-every-named-local-so-dropping-one-can-replace-unused-ones`: Folded into docs/decompiling.md#operand-order on 2026-11-14.
- `2026-11-13-1609-vc6s-scheduler-is-logged-a-bracket-is-a-paren-node-that-takes-an-issue-slot`: Folded into docs/decompiling.md#vc6s-scheduler on 2026-11-14.
- `2026-11-13-1634-vc6-every-bracket-pair-round-float-arithmetic-is-its-own-paren-node`: Folded into docs/decompiling.md#vc6s-scheduler on 2026-11-14.
- `2026-11-13-1706-an-aligned-frame-from-one-sum-is-a-product-the-original-kept-in-a-local`: Folded into docs/decompiling.md#the-stack-frame on 2026-11-14.
- `2026-11-13-1717-a-static-global-lets-member-stores-wait`: Folded into docs/decompiling.md#constants-and-data on 2026-11-14.
- `2026-11-13-1717-a-store-ahead-of-a-later-load-means-the-local-escapes`: Folded into docs/decompiling.md#the-stack-frame on 2026-11-14.
- `2026-11-13-1719-an-unsigned-count-tested-as-le-0-gives-cmp-sbb-inc`: Folded into docs/decompiling.md#where-the-rewritten-forms-come-from on 2026-11-14.
- `2026-11-13-1738-a-dead-xor-mov-store-of-a-16-bit-member-is-a-value-with-a-4-byte-home-of-16-bit-type`: Folded into docs/decompiling.md#dead-stores-and-copies on 2026-11-15.
- `2026-11-13-1813-a-getter-argument-is-loaded-before-a-sibling-call`: Folded into docs/decompiling.md#reads-arguments-and-copies on 2026-11-14.
- `2026-11-13-1821-a-call-ahead-of-a-copy-in-each-arm-keeps-the-arms-apart`: Folded into docs/decompiling.md#the-block-layout on 2026-11-14.
- `2026-11-13-1821-vc6-a-biased-walked-pointer-with-the-index-in-memory`: Folded into docs/decompiling.md#loops-and-16-bit-values on 2026-11-15.
- `2026-11-13-1847-trailing-stores-written-in-both-arms-keep-the-first-arms-copy`: Folded into docs/decompiling.md#the-block-layout on 2026-11-14.
- `2026-11-13-1938-renderware-sdk-objects-are-an-exact-compile-target`: Folded into docs/decompiling.md#vc6s-inliner on 2026-11-14.
- `2026-11-13-2023-vc6-numbers-locals-by-first-use`: Folded into docs/decompiling.md#vc6s-operand-order on 2026-11-14.
- `2026-11-13-2035-strength-reduced-pointer-temporaries-dont-move-for-unused-locals`: Folded into docs/decompiling.md#operand-order on 2026-11-14.
- `2026-11-13-2129-vc6-call-in-a-sum-outranks-a-product`: Folded into docs/decompiling.md#vc6s-operand-order on 2026-11-14.
- `2026-11-13-2130-a-local-passed-by-reference-the-callee-ignores-loses-its-stores-and-frame`: Folded into docs/decompiling.md#the-stack-frame on 2026-11-14.
- `2026-11-13-2130-vc6-a-bracketed-float-return-copies-through-the-fpu`: Folded into docs/decompiling.md#vc6s-inliner on 2026-11-14.
- `2026-11-13-2133-one-assignment-fewer-of-a-constant-frees-its-register-for-another`: Folded into docs/decompiling.md#the-register-allocator on 2026-11-14.
- `2026-11-13-2220-an-empty-case-keeps-a-shared-calls-pushes-together`: Folded into docs/decompiling.md#the-block-layout on 2026-11-14.
- `2026-11-13-2221-a-bracketed-int-to-float-cast-delays-its-fmul`: Folded into docs/decompiling.md#the-scheduler on 2026-11-14.
- `2026-11-13-2221-vc6-a-region-count-is-measured-with-bracket-pairs-on-one-statement`: Folded into docs/decompiling.md#vc6s-scheduler on 2026-11-14.
- `2026-11-13-2240-vc6-address-temporaries-renumber-across-switch-cases`: Folded into docs/decompiling.md#vc6s-operand-order on 2026-11-14.
- `2026-11-13-2309-a-ternary-argument-to-an-inline-setter-turns-a-later-lea-s-register`: Folded into docs/decompiling.md#the-register-allocator on 2026-11-14.
- `2026-11-13-2310-degtorads-inner-brackets-delay-the-angles-fmul`: Folded into docs/decompiling.md#the-scheduler on 2026-11-14.
- `2026-11-13-2327-bracketed-normal-decompression-fixes-two-scheduler-node-fakematches`: Folded into docs/decompiling.md#operand-order on 2026-11-14.
- `2026-11-13-2343-a-reference-to-one-calls-object-makes-cl-call-it-first`: Folded into docs/decompiling.md#where-the-numbers-come-from on 2026-11-15.
- `2026-11-13-2358-a-1-kept-in-a-register-and-cleared-behind-a-test-is-a-flag-tested-after-the-join`: Folded into docs/decompiling.md#tests-and-branches on 2026-11-14.
- `2026-11-14-0007-vc6-bracket-classes-are-vectors-mod-4-check-parity-before-searching`: Folded into docs/decompiling.md#vc6s-operand-order on 2026-11-14.
- `2026-11-14-0010-bracketing-a-products-terms-renumbers-later-c2-temporaries-in-steps`: Folded into docs/decompiling.md#operand-order on 2026-11-14.
- `2026-11-14-0023-an-early-return-before-the-tail-keeps-another-exits-copy`: Folded into docs/decompiling.md#the-originals-debug-info on 2026-11-14.
- `2026-11-14-0029-a-float-bracket-anywhere-moves-loop-tv-temporaries-by-one`: Folded into docs/decompiling.md#operand-order on 2026-11-14.
- `2026-11-14-0030-an-inline-readers-return-local-is-a-live-range-a-direct-read-isnt`: Folded into docs/decompiling.md#the-register-allocator on 2026-11-14.
- `2026-11-14-0041-a-shift-kept-ahead-of-a-sign-extension-is-a-16-bit-variable`: Folded into docs/decompiling.md#loops-and-16-bit-values on 2026-11-14.
- `2026-11-14-0104-a-default-set-before-a-test-decides-which-tail-cross-jumping-keeps`: Folded into docs/decompiling.md#the-block-layout on 2026-11-14.
- `2026-11-14-0104-a-value-set-before-other-code-has-a-live-range-across-it`: Folded into docs/decompiling.md#dual-matches on 2026-11-14.
- `2026-11-14-0107-an-inline-calls-result-as-an-argument-costs-the-inliner-three-a-local-the-asm-copies-it-into-doesnt`: Folded into docs/decompiling.md#cl-13s-inliner-weights on 2026-11-14.
- `2026-11-14-0128-a-constant-colour-keeps-a-loop-rolled-where-a-variable-one-is-unrolled`: Folded into docs/decompiling.md#loops-and-16-bit-values on 2026-11-14.
- `2026-11-14-0129-a-copy-whose-only-user-sits-in-another-files-code`: Folded into docs/decompiling.md#inline-copies-and-function-order on 2026-11-14.
- `2026-11-14-0129-the-originals-dwarf-lists-the-locals-and-inlined-calls-android-dropped`: Folded into docs/decompiling.md#the-originals-debug-info on 2026-11-14.
- `2026-11-14-0130-a-rows-columns-give-an-expressions-shape-check-them-with-r15c-clang`: Folded into docs/decompiling.md#the-originals-debug-info on 2026-11-14.
- `2026-11-14-0143-androids-body-less-accessors-are-pcs-inlines`: Folded into docs/decompiling.md#inline-copies-and-function-order on 2026-11-14.
- `2026-11-14-0147-a-call-result-forwarded-into-a-sum-always-sorts-first`: Folded into docs/decompiling.md#where-the-numbers-come-from on 2026-11-15.
- `2026-11-14-0147-a-spilled-locals-starting-constant-isnt-propagated-a-path-returning-it-needs-the-literal`: Folded into docs/decompiling.md#reads-arguments-and-copies on 2026-11-14.
- `2026-11-14-0148-with-exception-handling-the-last-address-taken-local-is-live-with-the-others`: Superseded by 2026-11-14-0515-* and 2026-11-14-0602-*; the corrected rule was folded into docs/decompiling.md#exception-handlings-aliases on 2026-11-14.
- `2026-11-14-0158-an-implicit-conversions-temporary-is-pushed-with-lea`: Folded into docs/decompiling.md#constants-and-data on 2026-11-14.
- `2026-11-14-0158-two-arms-that-share-a-body-computed-the-index-into-a-variable-first`: Folded into docs/decompiling.md#the-block-layout on 2026-11-14.
- `2026-11-14-0220-locals-androids-text-dropped-are-in-the-originals-dwarf-and-count`: Folded into docs/decompiling.md#the-originals-debug-info on 2026-11-14.
- `2026-11-14-0233-a-dwarf-lexical-block-round-the-rest-of-a-body-is-an-if-not-an-early-return`: Folded into docs/decompiling.md#the-originals-debug-info on 2026-11-14.
- `2026-11-14-0233-min-with-the-constant-first-compares-with-jbe`: Folded into docs/decompiling.md#cmathsmin-and-max on 2026-11-14.
- `2026-11-14-0240-a-loops-header-rows-tell-a-for-from-a-while`: Folded into docs/decompiling.md#the-originals-debug-info on 2026-11-14.
- `2026-11-14-0243-a-line-0-row-on-plain-code-is-two-copies-clang-hoisted-or-merged`: Folded into docs/decompiling.md#the-originals-debug-info on 2026-11-14.
- `2026-11-14-0248-a-macros-expansion-has-one-column-a-written-out-sum-has-one-per-operator`: Folded into docs/decompiling.md#the-originals-debug-info on 2026-11-14.
- `2026-11-14-0248-a-reload-row-after-a-call-means-the-arm-reads-the-slot-again`: Folded into docs/decompiling.md#the-originals-debug-info on 2026-11-14.
- `2026-11-14-0252-an-integer-compares-load-order-follows-a-cse-address-temporarys-rank`: Folded into docs/decompiling.md#operand-order on 2026-11-14.
- `2026-11-14-0321-calls-inlined-between-two-cases-mean-each-case-wrote-the-tail-out`: Folded into docs/decompiling.md#the-originals-debug-info on 2026-11-14.
- `2026-11-14-0323-a-copy-just-before-an-inlines-copy-is-its-callee`: Folded into docs/decompiling.md#inline-copies-and-function-order on 2026-11-14.
- `2026-11-14-0326-crack-push-mov-cmp-pop-for-cmp-imm`: Folded into docs/decompiling.md#where-the-rewritten-forms-come-from on 2026-11-14.
- `2026-11-14-0331-an-escaping-local-later-in-the-block-orders-the-blocks-stores`: Folded into docs/decompiling.md#the-originals-debug-info on 2026-11-14.
- `2026-11-14-0340-a-locals-location-list-names-what-a-line-0-block-holds`: Folded into docs/decompiling.md#the-originals-debug-info on 2026-11-14.
- `2026-11-14-0343-a-named-pointer-for-only-the-writes-swaps-two-cse-address-registers`: Folded into docs/decompiling.md#the-register-allocator on 2026-11-14.
- `2026-11-14-0343-copy-order-at-a-loop-latch-decides-a-struct-locals-x87-candidacy`: Folded into docs/decompiling.md#the-x87-stack on 2026-11-15.
- `2026-11-14-0354-a-getter-in-an-argument-is-read-before-a-later-arguments-call`: Folded into docs/decompiling.md#reads-arguments-and-copies on 2026-11-14.
- `2026-11-14-0403-a-select-whose-row-is-at-a-keyword-column-is-a-switch`: Folded into docs/decompiling.md#the-originals-debug-info on 2026-11-14.
- `2026-11-14-0411-a-branch-round-one-push-of-a-tested-pointer-is-two-copies-of-the-call`: Folded into docs/decompiling.md#the-block-layout on 2026-11-14.
- `2026-11-14-0412-a-folded-constant-factor-leaves-its-multiply-at-the-operator-before-the-last-operand`: Folded into docs/decompiling.md#the-originals-debug-info on 2026-11-14.
- `2026-11-14-0414-libgtasa-rows-give-the-rw-sdks-guards-flags-and-loop-shapes`: Folded into docs/decompiling.md#the-originals-debug-info on 2026-11-14.
- `2026-11-14-0420-an-inlined-calls-argument-in-memory-is-the-only-one-with-a-location`: Folded into docs/decompiling.md#the-originals-debug-info on 2026-11-14.
- `2026-11-14-0429-the-originals-files-mix-tabs-and-spaces-so-check-a-columns-depth-on-a-neighbour`: Folded into docs/decompiling.md#the-originals-debug-info on 2026-11-14.
- `2026-11-14-0434-a-for-counter-reused-after-the-loop-is-the-dwarfs-one-i`: Folded into docs/decompiling.md#the-originals-debug-info on 2026-11-14.
- `2026-11-14-0434-a-local-the-asm-needs-can-be-the-dwarfs-under-another-name-or-place`: Folded into docs/decompiling.md#the-originals-debug-info on 2026-11-14.
- `2026-11-14-0438-a-copy-between-two-files-is-the-second-files`: Folded into docs/decompiling.md#inline-copies-and-function-order on 2026-11-14.
- `2026-11-14-0438-a-header-constant-set-between-two-sets-is-the-file-between`: Folded into docs/decompiling.md#static-initialisers on 2026-11-14.
- `2026-11-14-0447-a-loops-constant-init-keeps-the-constant-out-of-colouring`: Folded into docs/decompiling.md#the-register-allocator on 2026-11-15.
- `2026-11-14-0455-logging-c2-crashed-without-d2fg`: Folded into docs/decompiling.md#the-logging-compiler on 2026-11-14.
- `2026-11-14-0514-a-local-in-no-lexical-block-after-an-if-means-the-if-returned`: Folded into docs/decompiling.md#the-originals-debug-info on 2026-11-14.
- `2026-11-14-0515-with-exception-handling-the-last-block-with-an-address-taken-local-decides-what-every-call-keeps-live`: Folded into docs/decompiling.md#exception-handlings-aliases on 2026-11-14.
- `2026-11-14-0519-one-more-camera-h-declaration-flips-process-1stperson`: Superseded by 2026-11-14-0544-*; the corrected rule was folded into docs/decompiling.md#things-that-look-like-bugs-and-arent on 2026-11-14.
- `2026-11-14-0541-an-if-whose-arms-are-laid-out-the-other-way-round`: Folded into docs/decompiling.md#the-originals-debug-info on 2026-11-14.
- `2026-11-14-0544-build-py-offsets-are-file-offsets-the-camera-h-flip-was-arrestcamone`: Folded into docs/decompiling.md#count-fragile-functions on 2026-11-14.
- `2026-11-14-0548-continuation-line-columns-give-a-multi-line-statement`: Folded into docs/decompiling.md#the-originals-debug-info on 2026-11-14.
- `2026-11-14-0548-dwarf-locations-say-which-pointer-walks-and-which-is-returned`: Folded into docs/decompiling.md#the-originals-debug-info on 2026-11-14.
- `2026-11-14-0548-null-first-keeps-an-inlined-test-of-a-locals-address`: Folded into docs/decompiling.md#vc6s-inliner on 2026-11-14.
- `2026-11-14-0602-a-calls-eh-alias-is-its-eh-states-scope-group-and-the-last-group-only-outside-any-state`: Folded into docs/decompiling.md#exception-handlings-aliases on 2026-11-14.
- `2026-11-14-0621-arms-that-load-a-floats-home-and-one-that-loads-the-constant-are-one-assignment-in-that-arm`: Folded into docs/decompiling.md#floats on 2026-11-15.
- `2026-11-14-0625-a-null-first-test-loads-at-its-right-operands-column`: Folded into docs/decompiling.md#the-originals-debug-info on 2026-11-14.
- `2026-11-14-0645-steam-shared-inlines-differ-from-1-0`: Folded into docs/decompiling.md#dual-matches on 2026-11-14.
- `2026-11-14-0712-line-0-bodies-in-libgtasa-can-be-one-body-on-pc`: Folded into docs/decompiling.md#the-originals-debug-info on 2026-11-14.
- `2026-11-14-0716-what-numbers-c2s-temporaries-an-il-node-each-in-two-passes`: Folded into docs/decompiling.md#operand-order on 2026-11-14.
- `2026-11-14-0741-an-if-in-a-header-inline-adds-a-front-end-symbol-an-else-another`: Folded into docs/decompiling.md#cmathsmin-and-max on 2026-11-14.
- `2026-11-14-0741-cmaths-min-and-max-are-an-if-and-else-in-the-original-the-line-tables-columns`: Folded into docs/decompiling.md#cmathsmin-and-max on 2026-11-14.
- `2026-11-14-0751-the-line-tables-columns-rebuild-a-statement-a-local-stands-in-for`: Folded into docs/decompiling.md#the-originals-debug-info on 2026-11-14.
- `2026-11-14-0755-the-originals-min-and-max-are-an-if-and-two-returns`: Folded into docs/decompiling.md#cmathsmin-and-max on 2026-11-14.
- `2026-11-14-0815-vc10-tells-the-bracketed-magnitude-apart`: Folded into docs/decompiling.md#dual-matches on 2026-11-14.
- `2026-11-14-0856-a-local-for-a-value-the-original-reads-again-folds-its-range-test`: Folded into docs/decompiling.md#tests-and-branches on 2026-11-14.
- `2026-11-14-0856-vc10-inlines-cmaths-max-only-in-its-if-and-return-form`: Folded into docs/decompiling.md#dual-matches on 2026-11-14.
- `2026-11-14-0908-androids-line-numbers-arent-the-originals-pair-lines-by-code`: Folded into docs/decompiling.md#the-originals-debug-info on 2026-11-14.
- `2026-11-14-0925-maths-h-defines-sqrt-recipsqrt-abs-min-max-clamp-eq-after-the-class`: Folded into docs/decompiling.md#cmathsmin-and-max on 2026-11-15.
- `2026-11-14-0926-ternary-era-workarounds-for-cmaths-min-max-the-dwarf-shows`: Folded into docs/decompiling.md#cmathsmin-and-max on 2026-11-15.
- `2026-11-14-0927-a-dual-functions-vc10-side-wants-the-ternary-max`: Folded into docs/decompiling.md#dual-matches on 2026-11-15.
- `2026-11-14-0944-rank-drafts-counts-are-lower-than-sd-pys`: Folded into docs/decompiling.md#closing-a-near-miss on 2026-11-15.
- `2026-11-14-1002-line-table-columns-give-a-locals-name-length`: Folded into docs/decompiling.md#the-originals-debug-info on 2026-11-15.
- `2026-11-14-1002-mobile-line-table-arm-order-can-lose-to-cls-cross-jumps`: Folded into docs/decompiling.md#the-originals-debug-info on 2026-11-15.
- `2026-11-14-1034-cvector-magnitude-the-dwarf-steam-and-cl-13-disagree-on-the-brackets`: Folded into docs/decompiling.md#cvector-and-cplaceable on 2026-11-15.
- `2026-11-14-1035-loop-pointer-steps-tie-and-issue-in-block-order`: Folded into docs/decompiling.md#the-scheduler on 2026-11-15.
- `2026-11-14-1045-locals-cant-separate-two-inline-temporary-pairs`: Folded into docs/decompiling.md#operand-order on 2026-11-15.
- `2026-11-14-1056-an-index-row-on-the-line-is-an-inline-getter-the-original-called`: Folded into docs/decompiling.md#the-originals-debug-info on 2026-11-15.
- `2026-11-14-1103-cl13-lowers-a-small-switch-as-a-sub-chain-only-when-a-delta-is-1-or-2`: Folded into docs/decompiling.md#block-order-the-late-layout-pass-and-if-conversion on 2026-11-15.
- `2026-11-14-1104-two-stages-if-convert-a-constant-select-and-the-original-escaped-both`: Folded into docs/decompiling.md#block-order-the-late-layout-pass-and-if-conversion on 2026-11-15.
- `2026-11-14-1105-a-ternary-on-an-or-is-stored-early-where-a-tested-bool-keeps-the-jmp`: Folded into docs/decompiling.md#the-block-layout on 2026-11-15.
- `2026-11-14-1107-vc6-a-functions-inline-size-is-its-front-end-node-count`: Folded into docs/decompiling.md#vc6s-inliner on 2026-11-15.
- `2026-11-14-1108-a-c-library-floor-where-the-original-inlines-cmaths-floor-is-a-pool-of-c2-temporaries-short`: Folded into docs/decompiling.md#operand-order on 2026-11-15.
- `2026-11-14-1112-at-equal-priority-the-allocator-colours-the-higher-order-first`: Folded into docs/decompiling.md#the-register-allocator on 2026-11-15.
- `2026-11-14-1113-a-register-priority-is-block-weight-times-ranges-in-the-block-times-cost`: Folded into docs/decompiling.md#the-register-allocator on 2026-11-15.
- `2026-11-14-1114-a-constant-with-no-colour-node-was-dropped-when-its-last-free-register-went`: Folded into docs/decompiling.md#the-register-allocator on 2026-11-15.
- `2026-11-14-1115-cl-13s-block-frequency-for-the-inliner-and-why-a-for-leaks`: Folded into docs/decompiling.md#cl-13s-inliner-weights on 2026-11-15.
- `2026-11-14-1116-the-inline-weight-divides-by-seven-in-cold-blocks-and-early-is-the-cost-less-fixed-bonuses`: Folded into docs/decompiling.md#cl-13s-inliner-weights on 2026-11-15.
- `2026-11-14-1129-cvector-magnitudesqr-after-the-class-what-it-fixes-and-what-resists`: Folded into docs/decompiling.md#cvector-and-cplaceable on 2026-11-15.
- `2026-11-14-1140-both-exes-lay-out-the-then-arm-first`: Folded into docs/decompiling.md#dual-matches on 2026-11-15.
- `2026-11-14-1140-steam-shows-code-written-in-both-arms`: Folded into docs/decompiling.md#dual-matches on 2026-11-15.
- `2026-11-14-1140-vc10-if-converts-a-ternary-steam-stores-a-default`: Folded into docs/decompiling.md#dual-matches on 2026-11-15.
- `2026-11-14-1150-every-for-with-an-increment-leaks-no-source-form-or-flag-avoids-it`: Folded into docs/decompiling.md#cl-13s-inliner-weights on 2026-11-15.
- `2026-11-14-1155-a-search-loops-exit-at-its-keywords-column-is-a-test-in-its-condition`: Folded into docs/decompiling.md#loops-and-16-bit-values on 2026-11-15.
- `2026-11-14-1156-a-select-with-the-first-arms-value-first-only-needs-stage-one-refused`: Folded into docs/decompiling.md#block-order-the-late-layout-pass-and-if-conversion on 2026-11-15.
- `2026-11-14-1201-a-callee-with-a-loop-is-weighed-at-about-twice-its-early`: Folded into docs/decompiling.md#cl-13s-inliner-weights on 2026-11-15.
- `2026-11-14-1201-cl13s-inliner-weighs-a-small-switch-by-how-c2-lowers-it`: Folded into docs/decompiling.md#cl-13s-inliner-weights on 2026-11-15.
- `2026-11-14-1202-a-codeless-local-adds-no-range-to-a-blocks-n-and-a-loop-guard-follows-the-constants-register`: Folded into docs/decompiling.md#the-register-allocator on 2026-11-15.
- `2026-11-14-1212-vc6-label-numbers-in-an-sdk-object-show-each-cases-source-shape`: Folded into docs/decompiling.md#compiler on 2026-11-15.
- `2026-11-14-1213-a-callee-whose-own-calls-vc6-expands-past-the-budget-is-forceinline`: Folded into docs/decompiling.md#vc6s-inliner on 2026-11-15.
- `2026-11-14-1226-cvectors-missing-members-fix-two-count-fragile-functions-under-form-a`: Folded into docs/decompiling.md#cvector-and-cplaceable on 2026-11-15.
- `2026-11-14-1227-a-local-the-dwarf-lacks-can-be-a-compound-assignment-or-a-member-read-back`: Folded into docs/decompiling.md#the-originals-debug-info on 2026-11-15.
- `2026-11-14-1326-a-conditional-byte-store-between-a-members-update-and-its-reads-makes-cl-reload-it`: Folded into docs/decompiling.md#floats on 2026-11-15.
- `2026-11-14-1326-a-constant-written-first-in-a-product-is-moved-last-by-cl`: Folded into docs/decompiling.md#floats on 2026-11-15.
- `2026-11-14-1326-row-less-lines-between-two-rows-can-hold-a-test-clang-proves-false`: Folded into docs/decompiling.md#the-originals-debug-info on 2026-11-15.
- `2026-11-14-1327-the-static-frames-test-brackets-each-magnitudesqr-call`: Folded into docs/decompiling.md#cvector-and-cplaceable on 2026-11-15.
- `2026-11-14-1347-a-sar-where-androids-sum-is-unsigned-is-a-cast-on-the-sum-and-keeps-it-apart`: Folded into docs/decompiling.md#reads-arguments-and-copies on 2026-11-15.
- `2026-11-14-1416-cbike-processcontrol-under-cvector-form-a-a-min-bracket-and-the-dwarfs-fspeedmag`: Folded into docs/decompiling.md#cvector-and-cplaceable on 2026-11-15.
- `2026-11-14-1418-a-bracket-cl-needs-where-libgtasa-has-one-column-is-a-macros-body`: Folded into docs/decompiling.md#the-originals-debug-info on 2026-11-15.
- `2026-11-14-1428-steam-stores-a-default-before-the-if`: Folded into docs/decompiling.md#dual-matches on 2026-11-15.
- `2026-11-14-1515-the-x87-stack-keeps-a-value-only-if-its-life-nests-with-those-kept-before-it`: Folded into docs/decompiling.md#the-x87-stack on 2026-11-15.
- `2026-11-14-1522-a-clamp-that-calls-its-argument-twice-is-the-macro-whatever-libgtasa-has`: Folded into docs/decompiling.md#the-originals-debug-info on 2026-11-15.
- `2026-11-14-1525-an-inverse-kept-with-fst-and-reused-from-its-slot-is-the-division-written-at-each-use`: Folded into docs/decompiling.md#floats on 2026-11-15.
- `2026-11-14-1526-fsubr-of-a-local-from-its-slot-after-an-abs-is-a-float-abs`: Folded into docs/decompiling.md#floats on 2026-11-15.
- `2026-11-14-1547-vc6-a-masked-byte-store-is-two-compound-assignments-in-the-original`: Folded into docs/decompiling.md#reads-arguments-and-copies on 2026-11-15.
- `2026-11-14-1600-calls-in-a-flat-sum-rank-by-callee-declaration-order`: Folded into docs/decompiling.md#where-the-numbers-come-from on 2026-11-15.
- `2026-11-14-1602-vc6-a-probe-bracket-that-helps-can-be-a-float-local-libgtasa-lists-without-a-location`: Folded into docs/decompiling.md#reads-arguments-and-copies on 2026-11-15.
- `2026-11-14-1623-a-pad-can-stand-in-for-the-definition-order`: Folded into docs/decompiling.md#count-fragile-functions on 2026-11-15.
- `2026-11-14-1623-dead-stores-a-zero-trip-loop-reads-are-kept-without-the-reload-a-dead-call-forces`: Folded into docs/decompiling.md#dead-stores-and-copies on 2026-11-15.
- `2026-11-14-1624-camera-cpps-pads-stand-in-for-its-drafts-symbols`: Folded into docs/decompiling.md#count-fragile-functions on 2026-11-15.
- `2026-11-14-1649-the-dwarfs-member-lines-say-which-members-a-symbol-has-ahead`: Folded into docs/decompiling.md#the-originals-debug-info on 2026-11-15.
- `2026-11-14-1654-steam-shows-pc-text-where-libgtasas-rows-differ`: Folded into docs/decompiling.md#dual-matches on 2026-11-15.
- `2026-11-14-1701-implicit-constructors-come-out-once-the-file-defines-the-arrays`: Folded into docs/decompiling.md#inline-copies-and-function-order on 2026-11-15.
- `2026-11-14-1702-a-ret-after-a-files-last-function-can-be-a-destructor-that-inlines-a-later-function`: Folded into docs/decompiling.md#inline-copies-and-function-order on 2026-11-15.
- `2026-11-14-1704-the-originals-getposition-is-an-if-return-after-the-class`: Folded into docs/decompiling.md#cvector-and-cplaceable on 2026-11-15.
- `2026-11-14-1705-a-headers-whole-member-list-can-be-compared-with-the-dwarfs-through-clangs-ast`: Folded into docs/decompiling.md#the-originals-debug-info on 2026-11-15.
- `2026-11-14-1705-a-struct-local-moves-the-scratch-register-rotation-where-int-locals-dont`: Folded into docs/decompiling.md#the-register-allocator on 2026-11-15.
- `2026-11-14-1747-c2-temporaries-move-in-pools-of-32`: Folded into docs/decompiling.md#where-the-numbers-come-from on 2026-11-15.
- `2026-11-14-1747-sunk-cross-jumps-run-in-instruction-order-and-walk-through-labels`: Folded into docs/decompiling.md#block-order-the-late-layout-pass-and-if-conversion on 2026-11-15.
- `2026-11-14-1805-camera-h-completed-from-the-dwarf-replaces-camerapadn`: Folded into docs/decompiling.md#count-fragile-functions on 2026-11-15.
- `2026-11-14-1921-cl-folds-a-float-constant-chain-only-with-the-variable-first`: Folded into docs/decompiling.md#floats on 2026-11-15.
- `2026-11-14-1947-camera-cpps-pins-centred-with-the-originals-top-of-file-declarations`: Folded into docs/decompiling.md#count-fragile-functions on 2026-11-15.
- `2026-11-14-1955-a-literal-heavy-functions-window-is-fixed-by-its-body-only-its-place-moves`: Folded into docs/decompiling.md#count-fragile-functions on 2026-11-15.
- `2026-11-14-1956-a-drafts-temporary-count-comes-from-its-own-reads-not-from-header-members`: Folded into docs/decompiling.md#where-the-numbers-come-from on 2026-11-15.
- `2026-11-14-2001-c2-opens-a-pool-of-32-numbers-when-a-symbol-class-runs-out`: Folded into docs/decompiling.md#operand-order on 2026-11-15.
- `2026-11-14-2039-a-reference-getter-leaves-no-inlined-entry-in-libgtasas-dwarf`: Folded into docs/decompiling.md#the-originals-debug-info on 2026-11-15.
- `2026-11-14-2140-camera-cpps-three-windows-mapped-jointly-arrestcamone-on-thetext-and-busted-helichasecam-on-ghcm-and-ghandshaker`: Folded into docs/decompiling.md#count-fragile-functions on 2026-11-15.
- `2026-11-14-2207-securoms-re-encoding-is-a-deterministic-reassembly`: Folded into docs/decompiling.md#where-the-rewritten-forms-come-from on 2026-11-15.
- `2026-11-14-2244-vc6-a-found-test-after-the-if-else-and-a-compound-or-give-the-free-lists-registers`: Folded into docs/decompiling.md#the-register-allocator on 2026-11-15.
- `2026-11-14-2251-cl13s-scheduler-rule-one-integer-and-one-x87-node-a-cycle-ties-to-block-order`: Folded into docs/decompiling.md#the-scheduler on 2026-11-15.
- `2026-11-14-2300-a-compare-with-zero-uses-the-zero-register-only-when-it-tests-a-variable`: Folded into docs/decompiling.md#the-register-allocator on 2026-11-15.
- `2026-11-14-2301-an-inlined-calls-parameter-keeps-its-c1-number-only-when-its-argument-isnt-a-local`: Folded into docs/decompiling.md#where-the-numbers-come-from on 2026-11-15.
- `2026-11-14-2301-vc6s-register-allocator-is-cl-13s`: Folded into docs/decompiling.md#the-register-allocator on 2026-11-15.
- `2026-11-14-2304-a-forceinline-callee-keeps-its-out-of-line-copy-once-a-compiled-caller-expands-it`: Folded into docs/decompiling.md#cl-13s-inliner-weights on 2026-11-15.
- `2026-11-14-2304-a-test-repeated-inside-a-loop-that-clang-drops-is-in-the-originals-text`: Folded into docs/decompiling.md#the-block-layout on 2026-11-15.
- `2026-11-14-2304-an-early-return-false-laid-out-at-the-end-was-two-ifs`: Folded into docs/decompiling.md#the-block-layout on 2026-11-15.
- `2026-11-14-2306-unreferenced-stubs-are-not-vtable-entries`: Folded into docs/decompiling.md#inline-copies-and-function-order on 2026-11-15.
- `2026-11-14-2316-which-tail-copy-cross-jumping-keeps-the-exact-rule-with-byte-costs`: Folded into docs/decompiling.md#the-block-layout on 2026-11-15.
- `2026-11-14-2354-a-bracket-round-a-cast-is-a-scheduler-node-at-the-head-of-the-next-block`: Folded into docs/decompiling.md#the-scheduler on 2026-11-15.
- `2026-11-14-2355-vc6-a-return-value-left-in-eax-by-a-loops-compare-is-a-result-set-before-the-loop`: Folded into docs/decompiling.md#the-register-allocator on 2026-11-15.
- `2026-11-14-2355-vc6-a-value-read-once-and-kept-across-calls-is-an-inlined-helpers-parameter`: Folded into docs/decompiling.md#vc6s-inliner on 2026-11-15.
- `2026-11-14-2356-a-zero-compare-hunk-is-usually-the-zeros-register-not-its-admission`: Folded into docs/decompiling.md#the-register-allocator on 2026-11-15.
- `2026-11-15-0029-an-inlines-ternary-select-gets-jump-threaded-where-the-originals-if-return-does-not`: Folded into docs/decompiling.md#block-order-the-late-layout-pass-and-if-conversion on 2026-11-15.
- `2026-11-15-0034-a-shared-join-after-an-inner-if-delays-its-arms-sunk`: Folded into docs/decompiling.md#block-order-the-late-layout-pass-and-if-conversion on 2026-11-15.
- `2026-11-15-0037-vc6-a-step-written-in-each-case-colours-the-outer-loop-counter-first`: Folded into docs/decompiling.md#the-register-allocator on 2026-11-15.
- `2026-11-15-0045-registers-are-allocated-before-identical-tails-are-merged`: Folded into docs/decompiling.md#the-register-allocator on 2026-11-15.
- `2026-11-15-0057-a-no-code-probe-that-holds-one-c1-number`: Folded into docs/decompiling.md#where-the-numbers-come-from on 2026-11-15.
- `2026-11-15-0106-header-lines-and-an-inline-bodys-constant-move-count-window-edges`: Superseded by docs/symptoms/2026-11-15-0251-parallel-try-func-runs-poison-the-compile-cache-and-source-lines-move-no-window.md, which retracts it (decompiling.md#count-fragile-functions notes the retraction).
- `2026-11-15-0113-frame-ties-follow-the-order-regs-block-order-and-a-later-group-frees-a-call-result`: Folded into docs/decompiling.md#the-stack-frame on 2026-11-15.
- `2026-11-15-0113-vc6s-g5-scheduler-pairs-like-a-pentium-and-folds-pointer-steps`: Folded into docs/decompiling.md#vc6s-scheduler on 2026-11-15.
- `2026-11-15-0113-vc6s-operand-rank-and-symbol-pools-are-cl-13s-with-its-tree-constants-7-lower`: Folded into docs/decompiling.md#vc6s-operand-order on 2026-11-15.
- `2026-11-15-0134-header-symbols-that-pay-for-new-declarations`: Folded into docs/decompiling.md#count-fragile-functions on 2026-11-15.
- `2026-11-15-0134-vc6-a-call-argument-in-a-named-local-turns-the-scratch-registers`: Folded into docs/decompiling.md#the-register-allocator on 2026-11-15.
- `2026-11-15-0134-vc6-a-variable-set-in-both-arms-is-stored-once-after-the-join`: Folded into docs/decompiling.md#the-register-allocator on 2026-11-15.
- `2026-11-15-0134-vc6-two-reloads-at-a-loop-exit-are-ordered-by-a-declaration-count`: Folded into docs/decompiling.md#the-register-allocator on 2026-11-15.
- `2026-11-15-0140-vc6-an-inlined-helpers-parameter-is-its-own-range-only-for-an-expression-argument`: Folded into docs/decompiling.md#where-the-numbers-come-from on 2026-11-15.
- `2026-11-15-0141-a-force-included-pad-file-isnt-a-uniform-shift-top-of-file-pads-are`: Superseded by docs/symptoms/2026-11-15-0845-count-fragile-windows-on-ab0136e52-and-430050-is-one-of-them.md, which retracts its `/FI` claim (decompiling.md#count-fragile-functions notes the retraction and keeps its header-edit refinement).
- `2026-11-15-0141-an-and-test-with-a-call-was-an-if-nested-in-an-if`: Folded into docs/decompiling.md#the-block-layout on 2026-11-15.
- `2026-11-15-0142-a-default-arm-storing-the-result-keeps-the-pushes-on-entry`: Folded into docs/decompiling.md#the-register-allocator on 2026-11-15.
- `2026-11-15-0143-cl13-keeps-a-dead-store-only-for-an-escaped-local-or-a-reader-folded-late`: Folded into docs/decompiling.md#dead-stores-and-copies on 2026-11-15.
- `2026-11-15-0143-forceinline-also-expands-at-calls-the-original-keeps`: Folded into docs/decompiling.md#cl-13s-inliner-weights on 2026-11-15.
- `2026-11-15-0202-a-written-out-tail-fed-by-a-per-path-constant-never-merges-back`: Folded into docs/decompiling.md#the-block-layout on 2026-11-15.
- `2026-11-15-0209-order-regs-is-reverse-postorder-with-the-jump-target-visited-first`: Folded into docs/decompiling.md#block-order-the-late-layout-pass-and-if-conversion on 2026-11-15.
- `2026-11-15-0211-a-slot-passed-twice-to-one-call-can-be-two-locals-one-never-set`: Folded into docs/decompiling.md#the-stack-frame on 2026-11-15.
- `2026-11-15-0216-which-source-makes-a-front-end-temporary-and-when-it-gets-its-number`: Folded into docs/decompiling.md#where-the-numbers-come-from on 2026-11-15.
- `2026-11-15-0217-what-an-inlined-call-holds-in-the-locals-class`: Folded into docs/decompiling.md#where-the-numbers-come-from on 2026-11-15.
- `2026-11-15-0218-a-constant-argument-tested-in-a-ternary-folds-more-than-in-an-if`: Folded into docs/decompiling.md#cl-13s-inliner-weights on 2026-11-15.
- `2026-11-15-0226-an-unrolled-loops-pointer-bias-is-an-element-pointer-local`: Folded into docs/decompiling.md#loops-and-16-bit-values on 2026-11-15.
- `2026-11-15-0226-one-variable-in-three-slots-is-three-variables-declare-them-per-case`: Folded into docs/decompiling.md#the-stack-frame on 2026-11-15.
- `2026-11-15-0251-parallel-try-func-runs-poison-the-compile-cache-and-source-lines-move-no-window`: Folded into docs/decompiling.md#count-fragile-functions on 2026-11-15.
- `2026-11-15-0253-only-a-dynamic-initialiser-gets-the-inliners-caller-flag`: Folded into docs/decompiling.md#cl-13s-inliner-weights on 2026-11-15.
- `2026-11-15-0305-a-loop-operand-tie-between-two-late-temps-counts-late-temps-between-them`: Folded into docs/decompiling.md#where-the-numbers-come-from on 2026-11-15.
- `2026-11-15-0317-fst-needs-the-reload-right-after-the-store`: Folded into docs/decompiling.md#the-x87-stack on 2026-11-15.
- `2026-11-15-0319-vc6-found-arm-jumps-to-the-loop-top`: Folded into docs/decompiling.md#loops-and-16-bit-values on 2026-11-15.
- `2026-11-15-0323-an-unrotated-loop-keeps-an-arm-that-sets-the-bound-before-it`: Folded into docs/decompiling.md#loops on 2026-11-15.
- `2026-11-15-0327-a-statement-placed-by-its-block-and-libgtasas-code-less-lines`: Folded into docs/decompiling.md#the-originals-debug-info on 2026-11-15.
- `2026-11-15-0342-a-static-copied-into-a-float-local-before-a-call-turns-the-scratch-registers`: Folded into docs/decompiling.md#scratch-registers on 2026-11-15.
- `2026-11-15-0420-late-temporaries-are-value-numbers-counted-node-by-node`: Folded into docs/decompiling.md#where-the-numbers-come-from on 2026-11-15.
- `2026-11-15-0420-vc6-hoists-every-invariant-whose-block-dominates-the-loop-exits`: Folded into docs/decompiling.md#loops on 2026-11-15.
- `2026-11-15-0427-a-products-operand-order-is-free-when-its-operands-weigh-differently`: Folded into docs/decompiling.md#where-the-numbers-come-from on 2026-11-15.
- `2026-11-15-0431-a-loop-whose-first-test-is-known-keeps-its-second-test-at-the-top`: Folded into docs/decompiling.md#loops on 2026-11-15.
- `2026-11-15-0434-an-address-worked-out-ahead-of-a-test-is-a-shared-head-of-both-arms`: Folded into docs/decompiling.md#the-block-layout on 2026-11-15.
- `2026-11-15-0459-k-minus-ftol-of-a-negated-constant-is-cl-own-form-of-k-plus-ftol`: Folded into docs/decompiling.md#floats on 2026-11-15.
- `2026-11-15-0509-a-copy-whose-user-was-a-draft-appears-once-the-draft-matches`: Folded into docs/decompiling.md#inline-copies-and-function-order on 2026-11-15.
- `2026-11-15-0557-a-value-still-live-at-a-copy-sends-the-two-address-chain-to-the-copy`: Folded into docs/decompiling.md#the-register-allocator on 2026-11-15.
- `2026-11-15-0617-a-sum-with-the-constant-first-or-an-int-literal-gives-the-same-code`: Folded into docs/decompiling.md#where-the-numbers-come-from on 2026-11-15.
- `2026-11-15-0619-an-x87-weight-is-two-per-def-so-per-arm-defs-decide-which-float-spills`: Folded into docs/decompiling.md#the-x87-stack on 2026-11-15.
- `2026-11-15-0625-vc6-hands-out-eax-ecx-edx-round-robin-to-temporaries-the-colourer-left`: Folded into docs/decompiling.md#scratch-registers on 2026-11-15.
- `2026-11-15-0630-a-register-edge-block-falling-into-a-join-stops-the-layout-pass-pulling-it`: Folded into docs/decompiling.md#block-order-the-late-layout-pass-and-if-conversion on 2026-11-15.
- `2026-11-15-0646-brackets-round-an-argument-show-in-the-columns-only-through-the-indentation`: Folded into docs/decompiling.md#the-originals-debug-info on 2026-11-15.
- `2026-11-15-0647-a-whole-right-hand-side-at-one-column-is-a-macro-whose-brackets-are-scheduler-nodes`: Folded into docs/decompiling.md#the-originals-debug-info on 2026-11-15.
- `2026-11-15-0655-callee-saved-saves-follow-their-registers-regions-and-an-or-return-pulls-them-to-the-entry`: Folded into docs/decompiling.md#callee-saved-saves on 2026-11-15.
- `2026-11-15-0704-an-inlines-bool-argument-in-an-eh-function-is-a-byte-range-that-takes-al`: Folded into docs/decompiling.md#the-register-allocator on 2026-11-15.
- `2026-11-15-0711-the-late-layout-pass-pulls-a-forward-jumps-target-only-when-nothing-falls-into-it`: Folded into docs/decompiling.md#block-order-the-late-layout-pass-and-if-conversion on 2026-11-15.
- `2026-11-15-0727-a-float-local-updated-in-place-keeps-the-value-and-the-fraction-in-one-slot`: Folded into docs/decompiling.md#the-stack-frame on 2026-11-15.
- `2026-11-15-0727-a-named-float-passed-to-a-call-goes-through-its-slot`: Folded into docs/decompiling.md#the-stack-frame on 2026-11-15.
- `2026-11-15-0727-a-sum-written-in-both-arms-counts-its-frame-references-twice`: Folded into docs/decompiling.md#the-stack-frame on 2026-11-15.
- `2026-11-15-0730-a-local-kept-for-a-late-temp-count-can-be-a-bracket-the-rows-allow`: Folded into docs/decompiling.md#where-the-numbers-come-from on 2026-11-15.
- `2026-11-15-0735-a-gap-one-wider-than-the-text-between-a-sum-and-its-product-is-a-bracket`: Folded into docs/decompiling.md#where-the-numbers-come-from on 2026-11-15.
- `2026-11-15-0845-count-fragile-windows-on-ab0136e52-and-430050-is-one-of-them`: Folded into docs/decompiling.md#count-fragile-functions on 2026-11-15.
- `2026-11-15-0847-a-spilled-ranges-store-follows-its-last-def-and-a-copy-of-a-walking-pointer-moves-it`: Folded into docs/decompiling.md#spilled-and-dropped-ranges on 2026-11-15.
- `2026-11-15-0910-vc6-split-reloads-come-in-range-number-order-set-by-freed-constants`: Folded into docs/decompiling.md#spilled-and-dropped-ranges on 2026-11-15.
- `2026-11-15-0911-cl13s-preprocessor-replaces-a-macro-parameter-named-f-inside-a-float-suffix`: Folded into docs/decompiling.md#compiler on 2026-11-15.
- `2026-11-15-0912-cl-13-hands-out-scratch-registers-round-robin-from-one-pointer-reset-per-function`: Folded into docs/decompiling.md#scratch-registers on 2026-11-15.
- `2026-11-15-0912-sector-conversions-and-angle-conversions-are-macros-in-the-columns`: Folded into docs/decompiling.md#the-originals-debug-info on 2026-11-15.
- `2026-11-15-0939-a-frame-out-of-reference-order-means-neighbouring-locals-are-one-array`: Folded into docs/decompiling.md#the-stack-frame on 2026-11-15.
- `2026-11-15-0940-a-statement-after-an-if-else-written-in-both-arms-stays-out-of-the-loop-test`: Folded into docs/decompiling.md#loops-and-16-bit-values on 2026-11-15.
- `2026-11-15-0942-a-store-the-other-arm-already-holds-raises-a-variables-colour-priority`: Folded into docs/decompiling.md#the-register-allocator on 2026-11-15.
- `2026-11-15-0942-one-bracket-moves-a-whole-loops-strength-reduced-temporaries-alike`: Folded into docs/decompiling.md#where-the-numbers-come-from on 2026-11-15.
- `2026-11-15-0951-vc6-stores-through-one-pointer-are-unordered-a-stepped-pointer-chains-them`: Folded into docs/decompiling.md#loops-and-16-bit-values on 2026-11-15.
- `2026-11-15-1000-a-null-test-after-an-else-if-chain-puts-its-arm-between-the-arms-and-the-join-so-the-join-is-pulled`: Folded into docs/decompiling.md#block-order-the-late-layout-pass-and-if-conversion on 2026-11-15.
- `2026-11-15-1050-a-scratch-pick-in-code-the-cross-jumper-deletes-still-turns-the-round-robin`: Folded into docs/decompiling.md#scratch-registers on 2026-11-15.
- `2026-11-15-1057-cl-13-copy-propagates-a-local-unless-a-call-or-pointer-store-in-between-can-change-it-or-its-source`: Folded into docs/decompiling.md#dead-stores-and-copies on 2026-11-15.
- `2026-11-15-1112-a-late-folded-reader-keeps-a-dead-store-only-when-live-code-uses-the-value-twice`: Folded into docs/decompiling.md#dead-stores-and-copies on 2026-11-15.
- `2026-11-15-1121-a-local-missing-from-the-dwarf-in-pc-only-code-is-no-evidence`: Folded into docs/decompiling.md#the-originals-debug-info on 2026-11-15.
- `2026-11-15-1124-vc6-an-inlined-functions-rwerror-locals-share-a-slot-only-when-its-value-goes-straight-into-a-local`: Folded into docs/decompiling.md#the-stack-frame on 2026-11-15.
- `2026-11-15-1143-resets-written-before-an-if-else-the-original-has-after-it-keep-a-global-byte-in-a-callee-saved-register`: Folded into docs/decompiling.md#the-register-allocator on 2026-11-15.
- `2026-11-15-1233-a-split-ranges-reload-order-decides-a-frame-list-tie`: Folded into docs/decompiling.md#the-stack-frame on 2026-11-15.
- `2026-11-15-1257-a-short-constant-moved-as-imm32-was-a-variable-reached-by-two-defs`: Folded into docs/decompiling.md#dead-stores-and-copies on 2026-11-15.
- `2026-11-15-1257-cl-13-drops-a-movzx-only-when-its-one-narrow-use-is-in-the-same-block`: Folded into docs/decompiling.md#dead-stores-and-copies on 2026-11-15.
- `2026-11-15-1311-vc6-a-pointer-set-in-a-loops-preheader-overlaps-the-hoisted-code-after-it`: Folded into docs/decompiling.md#the-register-allocator on 2026-11-15.
- `2026-11-15-1320-vc6-a-sorted-frame-out-of-order-by-ten-references-is-the-colouring`: Folded into docs/decompiling.md#the-stack-frame on 2026-11-15.
- `2026-11-15-1326-a-compound-assignments-bracketed-right-hand-side-is-other-code`: Folded into docs/decompiling.md#reads-arguments-and-copies on 2026-11-15.
- `2026-11-15-1338-libgtasas-columns-cant-tell-a-bracket-from-a-space-so-check-both-under-vc6`: Folded into docs/decompiling.md#the-originals-debug-info on 2026-11-15.
- `2026-11-15-1338-vc6-a-static-it-inlines-where-the-original-calls-sits-deeper-in-androids-call-tree`: Folded into docs/decompiling.md#vc6s-inliner on 2026-11-15.
- `2026-11-15-1338-vc6-narrows-a-constant-and-or-to-a-byte-op-so-a-dword-one-is-inline-asm`: Folded into docs/decompiling.md#compiler on 2026-11-15.
- `2026-11-15-1339-a-fields-number-comes-from-its-first-read`: Folded into docs/decompiling.md#where-the-numbers-come-from on 2026-11-15.
- `2026-11-15-1404-vc6-a-global-read-in-a-macro-that-names-its-pointer-twice-outranks-a-parameter`: Folded into docs/decompiling.md#the-register-allocator on 2026-11-15.
- `2026-11-15-1410-a-loop-branch-on-an-and-column-means-a-folded-second-term`: Folded into docs/decompiling.md#loops-and-16-bit-values on 2026-11-15.
- `2026-11-15-1425-a-masked-local-is-coloured-or-stored-only-a-temp-takes-a-round-robin-turn`: Folded into docs/decompiling.md#scratch-registers on 2026-11-15.
- `2026-11-15-1519-what-libgtasas-location-lists-settle-and-what-they-dont`: Folded into docs/decompiling.md#the-originals-debug-info on 2026-11-15.
- `2026-11-15-1530-vc6-a-folded-local-copy-adds-no-references`: Folded into docs/decompiling.md#the-register-allocator on 2026-11-15.
- `2026-11-15-1541-unused-constants-hand-their-live-range-ids-to-the-next-ranges-in-reverse-bucket-order`: Folded into docs/decompiling.md#count-fragile-functions on 2026-11-15.
- `2026-11-15-1543-steam-as-a-witness-for-fakematch-text`: Folded into docs/decompiling.md#dual-matches on 2026-11-15.
- `2026-11-15-1544-constant-first-product-folds-into-a-quotient-without-parentheses`: Folded into docs/decompiling.md#floats on 2026-11-15.
- `2026-11-15-1600-steam-frame-shows-a-temporary-the-draft-names`: Folded into docs/decompiling.md#dual-matches on 2026-11-15.
- `2026-11-15-1636-a-folded-divide-by-one-stops-later-clamps-threading`: Superseded by docs/symptoms/2026-11-15-2040-cl-13-threads-a-float-test-only-into-one-with-the-same-condition.md, which retracts it (decompiling.md#block-order-the-late-layout-pass-and-if-conversion notes the retraction).
- `2026-11-15-1859-libgtasas-header-lists-settle-which-file-a-header-constant-block-is`: Folded into docs/decompiling.md#static-initialisers on 2026-11-15.
- `2026-11-15-1939-vc6-first-reference-sets-a-locals-range-number`: Folded into docs/decompiling.md#spilled-and-dropped-ranges on 2026-11-15.
- `2026-11-15-1939-vc6-volatile-read-splits-a-range-or-keeps-a-byte-order`: Folded into docs/decompiling.md#the-register-allocator on 2026-11-15.
- `2026-11-15-2022-the-late-layout-pass-copies-short-merged-tails-back-so-the-kept-copy-only-shows-where-whole-blocks-went`: Folded into docs/decompiling.md#block-order-the-late-layout-pass-and-if-conversion on 2026-11-15.
- `2026-11-15-2027-vc6-a-range-gets-no-register-when-its-last-free-register-goes-or-its-weight-is-not-positive`: Folded into docs/decompiling.md#spilled-and-dropped-ranges on 2026-11-15.
- `2026-11-15-2035-eh-state-numbers-stores-and-funclet-order`: Folded into docs/decompiling.md#exception-handling on 2026-11-15.
- `2026-11-15-2038-libgtasas-dwarf-declares-the-accessors-androids-text-never-calls`: Folded into docs/decompiling.md#the-originals-debug-info on 2026-11-15.
- `2026-11-15-2040-a-do-while-0-multiplies-a-sites-inline-frequency-by-ten`: Folded into docs/decompiling.md#cl-13s-inliner-weights on 2026-11-15.
- `2026-11-15-2040-cl-13-threads-a-float-test-only-into-one-with-the-same-condition`: Folded into docs/decompiling.md#block-order-the-late-layout-pass-and-if-conversion on 2026-11-15.
- `2026-11-15-2041-cl-13-loop-optimiser-counters-pointers-and-the-100-block-limit`: Folded into docs/decompiling.md#loops on 2026-11-15.
- `2026-11-15-2048-if-conversion-visits-the-outer-test-before-an-inner-diamond`: Folded into docs/decompiling.md#block-order-the-late-layout-pass-and-if-conversion on 2026-11-15.
- `2026-11-15-2054-the-steam-exes-case-blind-file-order-names-a-lowercase-code-less-file`: Folded into docs/decompiling.md#static-initialisers on 2026-11-15.
- `2026-11-15-2056-a-reload-at-each-test-is-a-spilled-local-not-an-escaping-one`: Folded into docs/decompiling.md#dead-stores-and-copies on 2026-11-15.
- `2026-11-15-2109-a-dead-flag-block-adds-no-code-but-still-numbers-c2s-late-temporaries`: Folded into docs/decompiling.md#where-the-numbers-come-from on 2026-11-15.
- `2026-11-15-2119-a-case-left-by-a-goto-is-threaded-with-the-arms-it-joins-and-goes-ahead-of-their-jumps`: Folded into docs/decompiling.md#block-order-the-late-layout-pass-and-if-conversion on 2026-11-15.
- `2026-11-15-2120-early-returns-as-gotos-to-the-last-return-take-a-locals-reads-out-of-their-blocks`: Folded into docs/decompiling.md#the-register-allocator on 2026-11-15.
- `2026-11-15-2130-cl-13-latch-step-order-and-walking-pointer-merges`: Folded into docs/decompiling.md#loops on 2026-11-15.
- `2026-11-15-2131-an-unused-local-of-a-class-emits-its-default-constructors-copy`: Folded into docs/decompiling.md#inline-copies-and-function-order on 2026-11-15.
- `2026-11-15-2133-a-callee-s-loop-term-raises-its-weighted-cost`: Folded into docs/decompiling.md#cl-13s-inliner-weights on 2026-11-15.
- `2026-11-15-2145-cl-13-gives-back-a-callee-saved-register-whose-constants-are-worth-two-or-less`: Folded into docs/decompiling.md#the-register-allocator on 2026-11-15.
- `2026-11-15-2150-cl-13-colours-a-constant-by-vc6s-weight-rule-and-splits-a-dropped-one`: Folded into docs/decompiling.md#the-register-allocator on 2026-11-15.
- `2026-11-15-2159-cl-13-unrolls-a-loop-unless-it-stores-a-constant-through-an-indexed-address`: Folded into docs/decompiling.md#loops on 2026-11-15.
- `2026-11-15-2201-an-unused-file-static-emits-its-constructors-copy-and-moves-the-guard-names`: Folded into docs/decompiling.md#inline-copies-and-function-order on 2026-11-15.
- `2026-11-15-2210-cl-13-cuts-a-dropped-constant-only-where-a-kill-is-on-every-path`: Folded into docs/decompiling.md#spilled-and-dropped-ranges on 2026-11-15.
- `2026-11-20-2158-no-inlined-cvector-float-float-float-record-in-a-function-means-its-vector-was-set-member-by-member`: Superseded by docs/symptoms/2026-11-21-0112-a-missing-inlined-cvector-constructor-record-doesnt-rule-out-the-constructor-the-columns-do.md: r15c leaves no constructor record for Android's constructor text either (aud10, sa_modern#3634); GetRoadBlockNodeInfo's member stores are backed by the columns, not by the missing record.
- `2026-11-20-2200-cl-chose-while-minus-minus-i-ge-0-where-r15c-gives-androids-while-i-minus-minus-gt-0-the-same-code-and-rows`: Superseded by docs/symptoms/2026-11-21-0112-a-loop-decrement-on-line-0-is-two-source-decrements-merged-an-init-of-n-minus-1-and-the-step.md: libGTASA's decrement is on line 0, which neither `while` form gives (aud10, sa_modern#3634), so cl's choice wasn't between row-fitting forms; RsSetModelTexturePath is now `i = (Int32)rwstrlen(x) - 1; for (; i >= 0; i--)`.

## Folded files

Each of these is now a row of the table named beside it:

| File | Section |
|---|---|
| `2026-11-06-1124-functions-are-padded-to-16-bytes.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-06-1211-android-char-is-unsigned-and-ours-is-signed.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-06-1211-no-long-long-in-this-compiler.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-06-1328-androids-source-can-be-shaped-by-its-compiler.md` | [What the code does](../decompiling.md#what-the-code-does-game) |
| `2026-11-06-1340-androids-vtables-can-have-more-than-this-build.md` | [Classes, vtables and exception handling](../decompiling.md#classes-vtables-and-exception-handling-classes) |
| `2026-11-06-1353-a-load-ahead-of-the-branch-that-needs-it.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-06-1353-unreferenced-getters-between-files.md` | [What the code does](../decompiling.md#what-the-code-does-game) |
| `2026-11-06-1407-placeholders-follow-androids-file-order.md` | [What the code does](../decompiling.md#what-the-code-does-game) |
| `2026-11-06-1407-static-callees-still-in-asm.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-06-1408-overloaded-virtuals-go-in-reverse.md` | [Classes, vtables and exception handling](../decompiling.md#classes-vtables-and-exception-handling-classes) |
| `2026-11-06-1409-stubs-keep-androids-file-order.md` | [What the code does](../decompiling.md#what-the-code-does-game) |
| `2026-11-06-1417-a-label-can-sit-before-the-array-it-names.md` | [Globals and constants](../decompiling.md#globals-and-constants-data) |
| `2026-11-06-1420-memorymgr-takes-an-extra-argument.md` | [What the code does](../decompiling.md#what-the-code-does-game) |
| `2026-11-06-1421-collision-vertices-are-compressed-here.md` | [What the code does](../decompiling.md#what-the-code-does-game) |
| `2026-11-06-1421-functions-with-no-references-at-all.md` | [What the code does](../decompiling.md#what-the-code-does-game) |
| `2026-11-06-1426-a-float-comparison-loads-its-left-operand-first.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-06-1426-a-global-without-its-class-in-its-label.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-06-1426-hud-colours-differ-from-android.md` | [What the code does](../decompiling.md#what-the-code-does-game) |
| `2026-11-06-1426-inline-empty-constructor-gives-vector-iterator.md` | [Classes, vtables and exception handling](../decompiling.md#classes-vtables-and-exception-handling-classes) |
| `2026-11-06-1428-used-inlines-are-emitted-before-the-file-that-uses-them.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-06-1431-accepting-a-caller-after-its-callees-writes-self-aliases.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-06-1431-division-by-a-constant-becomes-a-multiply.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-06-1431-pc-pipeline-plugin-only-reads.md` | [What the code does](../decompiling.md#what-the-code-does-game) |
| `2026-11-06-1431-static-functions-cant-be-placed.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-06-1431-static-globals-break-the-link-with-rw-headers.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-06-1431-the-comparison-constant-shows-the-operator.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-06-1436-early-returns-come-out-as-an-if-around-the-body.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-06-1437-a-global-label-that-isnt-androids-fails-the-name-check.md` | [Globals and constants](../decompiling.md#globals-and-constants-data) |
| `2026-11-06-1437-collision-vectors-are-compressed-here.md` | [What the code does](../decompiling.md#what-the-code-does-game) |
| `2026-11-06-1444-new-char-array-calls-plain-operator-new.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-06-1445-inline-copies-open-their-object.md` | [Classes, vtables and exception handling](../decompiling.md#classes-vtables-and-exception-handling-classes) |
| `2026-11-06-1445-test-of-xor-from-shifted-fields.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-06-1449-a-returned-bool-comparison-goes-through-cl.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-06-1449-array-new-of-a-struct-calls-operator-new.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-06-1449-new-array-of-pod-calls-scalar-new.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-06-1449-stores-follow-source-order.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-06-1451-if-else-blocks-come-in-source-order.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-06-1451-initialisation-order-shows-in-the-prologue.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-06-1451-zero-held-in-a-register.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-06-1509-a-9044-stamped-renderware-object-can-match.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-06-1509-c-names-are-not-checked-against-labels.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-06-1514-renderwares-compiler-inlines-one-level-of-recursion.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-06-1519-androids-renderware-platform-code-is-opengl.md` | [What the code does](../decompiling.md#what-the-code-does-game) |
| `2026-11-06-1523-inline-functions-are-only-emitted-where-theyre-used.md` | [Classes, vtables and exception handling](../decompiling.md#classes-vtables-and-exception-handling-classes) |
| `2026-11-06-1549-a-c-global-cant-share-its-asm-labels-name.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-06-1549-registers-saved-after-an-early-return.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-06-1549-renderwares-compiler-saves-registers-and-returns-differently.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-06-1552-cl-13-inlines-a-call-only-in-a-loop.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-06-1552-the-sdks-rwcore-lib-has-the-games-renderware-bytes.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-06-1554-one-return-for-both-arms-keeps-the-push-in-the-prologue.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-06-1554-renderwares-compiler-inlines-what-cl-wont.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-06-1554-rwerror-isnt-in-the-sdk-headers.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-06-1601-a-c-definition-with-the-labels-own-name.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-06-1601-a-draft-can-fail-try-func-all.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-06-1601-a-member-loaded-and-multiplied-by-the-variable.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-06-1601-an-expression-argument-stops-auto-inlining.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-06-1601-length-le-0-and-not-length-gt-0.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-06-1628-pcs-renderware-isnt-androids.md` | [What the code does](../decompiling.md#what-the-code-does-game) |
| `2026-11-06-1628-renderwares-compiler-keeps-locals-in-argument-slots.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-06-1629-a-chained-assignment-stores-right-to-left.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-06-1629-a-result-local-set-before-the-test.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-06-1629-accepting-after-a-failed-link-writes-offset-aliases.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-06-1629-check-relocation-loses-track-in-a-run-of-compiled-functions.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-06-1642-a-byte-of-a-shifted-word-loaded-with-xor-and-mov-cl.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-06-1642-a-float-argument-stored-after-a-load-goes-through-an-integer-register.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-06-1642-renderwares-compiler-copies-st0-before-storing-it.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-06-1644-a-stack-read-with-no-write-is-an-uninitialised-local.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-06-1652-an-unsigned-count-greater-than-zero-is-jbe.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-06-1654-cl-keeps-a-local-in-an-argument-slot-only-after-an-expression.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-06-1707-a-sum-written-into-both-arms-of-a-ternary.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-06-1707-an-inlined-helpers-shape-decides-its-rwerror-slots.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-06-1737-a-constant-ternary-argument-is-branchless.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-06-1737-a-local-for-a-size-used-twice.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-06-1737-cl-unrolls-a-two-iteration-loop.md` | [Loops](../decompiling.md#loops-loops) |
| `2026-11-06-1737-pcs-native-stream-functions-are-in-native-obj.md` | [What the code does](../decompiling.md#what-the-code-does-game) |
| `2026-11-06-1740-a-c-functions-siblings-collide-until-accepted.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-06-1740-a-draft-can-fail-the-functions-that-match.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-06-1740-a-failure-return-at-the-end.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-06-1740-an-inlined-helper-indexes-again-instead-of-a-local.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-06-1747-a-file-wide-draft-run-demotes-accepted-functions.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-06-1747-cl-reverses-two-struct-copies-in-a-row.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-06-1747-inline-a-function-whose-own-copy-cant-match.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-06-1803-an-unsigned-byte-greater-than-zero-gives-jbe.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-06-1803-centity-is-0x38-bytes-with-32-bits-of-flags.md` | [Classes, vtables and exception handling](../decompiling.md#classes-vtables-and-exception-handling-classes) |
| `2026-11-06-1803-funclets-of-a-file-with-rw-headers-break-the-link.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-06-1805-a-drafts-wrong-targets-fail-other-files.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-06-1805-comparing-a-whole-sdk-object-with-the-game.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-06-1805-renderwares-compiler-doesnt-merge-identical-tails.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-06-1808-a-function-label-spelt-unlike-androids-source.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-06-1819-renderwares-compiler-inlines-strlen-as-repne-scasb.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-06-1819-storing-the-tested-value-gives-cmp-eax-edi.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-06-2004-limits-the-tools-no-longer-have.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-06-2039-a-returned-bool-can-be-a-flag-that-starts-false.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-06-2039-an-inlined-dot-products-terms-come-out-in-another-order.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-06-2039-building-natively-on-windows.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-06-2056-cl-gives-a-static-function-registers-for-arguments.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-06-2056-one-functions-csv-row-can-hold-two-functions.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-06-2056-renderwares-180-over-pi-is-one-ulp-higher.md` | [Globals and constants](../decompiling.md#globals-and-constants-data) |
| `2026-11-06-2101-a-switch-gives-sub-and-je.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-06-2101-accept-writes-offset-aliases-for-compiled-callees.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-06-2101-renderwares-compiler-hoists-a-load-common-to-both-arms.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-06-2101-the-frustum-closest-flags-take-the-sign-bit.md` | [What the code does](../decompiling.md#what-the-code-does-game) |
| `2026-11-06-2116-a-fresh-wineserver-per-tool-costs-seconds.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-06-2117-a-switch-on-a-tag-can-go-through-a-version-first.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-06-2117-an-alias-to-a-compiled-functions-label-gets-an-offset.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-06-2118-cphysical-is-0x138-bytes-and-cobject-0x17c.md` | [Classes, vtables and exception handling](../decompiling.md#classes-vtables-and-exception-handling-classes) |
| `2026-11-06-2135-cheat-enum-this-build.md` | [What the code does](../decompiling.md#what-the-code-does-game) |
| `2026-11-06-2137-a-header-inline-checked-with-a-throwaway-caller.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-06-2147-a-sign-bit-test-held-in-a-register.md` | [Globals and constants](../decompiling.md#globals-and-constants-data) |
| `2026-11-06-2147-two-nested-ifs-and-not-one-and.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-06-2148-a-call-before-branches-may-be-hoisted-from-them.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-06-2148-a-constant-is-only-folded-into-a-division-on-its-right.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-06-2149-a-global-made-static-after-accepting-needs-its-alias.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-06-2149-an-integer-comparison-loads-its-left-operand-first.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-06-2149-an-unfolded-constant-expression-is-a-const-global.md` | [Globals and constants](../decompiling.md#globals-and-constants-data) |
| `2026-11-06-2149-pcs-world-objects-keep-a-frame-count-of-their-own.md` | [What the code does](../decompiling.md#what-the-code-does-game) |
| `2026-11-06-2149-renderwares-compiler-adds-a-plugin-offset-once.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-06-2150-a-float-left-on-the-stack-past-its-last-use.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-06-2154-android-constants-that-are-data-here.md` | [Globals and constants](../decompiling.md#globals-and-constants-data) |
| `2026-11-06-2155-max-0-is-cmaths-max.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-06-2155-three-floats-going-up-the-stack-are-a-cvector.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-06-2201-a-float-temporary-changes-when-the-load-happens.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-06-2202-a-drafts-static-helper-left-uninlined-breaks-the-nonmatching-link.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-06-2202-a-test-before-a-loop-that-tests-again.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-06-2202-cl-wont-inline-a-small-static-with-a-pointer-difference.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-06-2205-a-label-ld-reads-as-a-hex-number.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-06-2213-a-local-copy-of-a-parameter-loads-before-the-loop-test.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-06-2213-an-int-test-with-jl-then-je-is-less-or-equal.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-06-2216-a-global-array-with-a-constructor-can-overflow-bss.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-06-2216-a-switch-with-no-default-leaves-its-local-in-an-argument-slot.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-06-2216-a-tested-bit-that-shifts-a-byte-is-a-bit-field-through-a-bool.md` | [Classes, vtables and exception handling](../decompiling.md#classes-vtables-and-exception-handling-classes) |
| `2026-11-06-2229-pcs-save-slots-are-eight-byte-strings.md` | [What the code does](../decompiling.md#what-the-code-does-game) |
| `2026-11-06-2231-renderwares-inlining-limit-looks-higher.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-06-2237-a-static-function-only-a-draft-calls-isnt-compiled.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-06-2237-accepting-a-call-to-an-accepted-c-function-writes-an-offset-alias.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-06-2237-the-sdk-objects-name-the-sub-functions-between-their-members.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-06-2240-objects-copied-from-another-checkout-hide-a-renamed-label.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-06-2245-a-clamp-as-min-then-max.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-06-2246-a-block-puts-an-out-local-in-a-dead-parameters-home.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-06-2246-a-destructors-members-count-down-its-states.md` | [Classes, vtables and exception handling](../decompiling.md#classes-vtables-and-exception-handling-classes) |
| `2026-11-06-2246-a-jump-tables-blocks-follow-the-source.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-06-2246-a-local-only-shifts-registers-if-it-survives.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-06-2246-a-result-local-before-a-switch-loads-ahead-of-the-table.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-06-2246-a-second-integer-zero-goes-through-a-register.md` | [Globals and constants](../decompiling.md#globals-and-constants-data) |
| `2026-11-06-2246-a-store-between-test-and-jump.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-06-2246-a-table-can-keep-cases-that-go-to-the-default.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-06-2246-accumulators-get-registers-in-update-order.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-06-2246-an-inlined-calls-arguments-load-before-its-object.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-06-2246-an-unsigned-to-float-conversion-tests-the-sign.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-06-2246-arms-that-differ-in-a-constant.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-06-2246-big-frames-sort-slots-by-more-than-size.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-06-2246-dead-locals-flip-a-commutative-float-operand.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-06-2246-disjoint-block-scopes-share-a-slot.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-06-2246-eh-states-number-objects-as-they-are-built.md` | [Classes, vtables and exception handling](../decompiling.md#classes-vtables-and-exception-handling-classes) |
| `2026-11-06-2246-fabs-and-sqrt-make-a-float-expression-double.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-06-2246-float-comparisons-by-flag-test.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-06-2246-how-a-first-empty-case-ends-decides-the-table.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-06-2246-one-shared-case-body-is-a-range-compare.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-06-2246-or-return-moves-the-block-to-the-end.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-06-2246-scratch-registers-rotate-through-a-function.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-06-2246-slot-references-are-counted-before-merging.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-06-2246-slots-ignore-declaration-order.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-06-2246-small-exits-are-copied-into-each-jump.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-06-2246-stdvector-erase-keeps-the-store-ahead-of-the-pops.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-06-2246-the-block-falling-into-a-join-keeps-the-tail.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-06-2246-the-case-laid-out-last-keeps-the-tail.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-06-2246-the-last-definition-decides-which-static-keeps-the-stack.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-06-2246-the-nesting-of-a-call-decides-its-inlining.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-06-2246-two-divides-by-one-value-share-a-reciprocal.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-06-2246-vtable-loads-alternate-eax-and-edx.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-06-2246-what-a-call-pushes-sets-its-inlining-cost.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-06-2252-a-byte-return-gives-mov-al-and-a-bool-mov-eax.md` | [Classes, vtables and exception handling](../decompiling.md#classes-vtables-and-exception-handling-classes) |
| `2026-11-06-2252-a-static-function-only-drafts-call-cant-be-accepted.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-06-2252-an-androids-bool-compared-with-true-is-a-plain-test.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-06-2252-cl-folds-a-test-that-stores-null-when-null.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-06-2252-cl-inlines-a-recursive-call-inside-a-loop.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-06-2252-float-not-greater-continue.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-06-2252-functions-filed-under-baim3d-are-baframes.md` | [What the code does](../decompiling.md#what-the-code-does-game) |
| `2026-11-06-2255-a-returned-pointer-or-null-is-branchless.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-06-2255-cl-inlines-a-big-function-the-sdk-calls.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-06-2255-movsx-char-table.md` | [Globals and constants](../decompiling.md#globals-and-constants-data) |
| `2026-11-06-2257-a-static-only-drafts-call-is-dropped.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-06-2259-a-pointer-local-for-a-block-takes-a-stack-slot.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-06-2259-cl-doesnt-reload-a-static-whose-address-isnt-taken.md` | [Globals and constants](../decompiling.md#globals-and-constants-data) |
| `2026-11-06-2259-pool-delete-lea-operands.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-06-2304-a-flush-loop-copies-the-node-before-stepping.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-06-2304-a-ternary-in-an-argument-against-two-calls-that-merged.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-06-2304-always-true-if-stops-an-inline.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-06-2304-an-ida-label-starting-with-a-dollar-gets-an-underscore-alias.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-06-2304-animblendsequence-flags-are-read-as-bitfields-and-set-as-a-word.md` | [Classes, vtables and exception handling](../decompiling.md#classes-vtables-and-exception-handling-classes) |
| `2026-11-06-2304-furniture-labels-swapped.md` | [What the code does](../decompiling.md#what-the-code-does-game) |
| `2026-11-06-2310-defined-object-array-grows-bss.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-06-2312-a-switch-over-consecutive-cases-becomes-a-range-check.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-06-2313-a-new-with-no-exception-handling.md` | [Classes, vtables and exception handling](../decompiling.md#classes-vtables-and-exception-handling-classes) |
| `2026-11-06-2313-rtaniminterpolatorinfo-has-a-field-the-rw36-header-doesnt.md` | [What the code does](../decompiling.md#what-the-code-does-game) |
| `2026-11-06-2314-constant-index-aliases-to-the-wrong-label.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-06-2314-two-negated-conditions-for-either-pair.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-06-2315-a-byte-mask-is-and-where-a-cast-is-mov-al.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-06-2315-a-countdown-copy-loop-is-while-i-minus-minus.md` | [Loops](../decompiling.md#loops-loops) |
| `2026-11-06-2319-a-switch-weighs-a-call-more-than-an-if-chain.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-06-2320-crt-xcu-moves-bss.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-06-2320-one-loop-filling-two-arrays-gives-two-rep-stosd.md` | [Loops](../decompiling.md#loops-loops) |
| `2026-11-06-2320-pcs-cfont-text-is-8-bit-and-setscale-takes-two-floats.md` | [What the code does](../decompiling.md#what-the-code-does-game) |
| `2026-11-06-2323-a-sum-in-two-statements-keeps-its-order.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-06-2323-a-written-out-level-of-recursion-inlines-twice.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-06-2323-cl-unrolls-an-eight-iteration-loop-without-calls.md` | [Loops](../decompiling.md#loops-loops) |
| `2026-11-06-2323-copying-an-argument-frees-its-slot.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-06-2323-rpuvanim-lib-is-four-objects.md` | [What the code does](../decompiling.md#what-the-code-does-game) |
| `2026-11-06-2323-the-sdks-rtanim-h-lacks-anim-key-frame-size.md` | [Globals and constants](../decompiling.md#globals-and-constants-data) |
| `2026-11-06-2325-a-defined-global-with-a-destructor-breaks-the-link.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-06-2326-androids-switch-is-an-if-chain.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-06-2326-vector-deleting-destructor-needs-new-header.md` | [Classes, vtables and exception handling](../decompiling.md#classes-vtables-and-exception-handling-classes) |
| `2026-11-06-2329-a-static-android-optimised-away.md` | [Globals and constants](../decompiling.md#globals-and-constants-data) |
| `2026-11-06-2330-rounding-up-with-shifts-folds-and-with-division-doesnt.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-06-2331-long-je-in-reach-of-a-short-one.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-06-2331-uninitialised-local-loads-an-argument-slot.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-06-2334-a-helper-taking-arguments-in-ebx-and-edi-is-a-static.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-06-2335-bool-return-of-an-int-gives-test-setne.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-06-2336-a-loop-that-steps-at-its-end-steps-before-the-branch-too.md` | [Loops](../decompiling.md#loops-loops) |
| `2026-11-06-2336-a-temporary-passes-the-constructors-eax.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-06-2338-a-byte-compared-with-minus-one-is-kept.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-06-2338-furniture-constructor-labels-swapped.md` | [What the code does](../decompiling.md#what-the-code-does-game) |
| `2026-11-06-2338-greater-than-minus-one-and-not-ge-zero.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-06-2348-a-call-in-an-argument-is-made-after-the-other-pushes.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-06-2348-a-zeroing-inline-constructor-on-a-bss-global-has-no-initialiser.md` | [Classes, vtables and exception handling](../decompiling.md#classes-vtables-and-exception-handling-classes) |
| `2026-11-06-2348-delete-array-needs-new-in-the-file.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-06-2348-identical-arms-on-a-constant-index-stay-separate.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-06-2348-inline-copies-come-out-in-declaration-order.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-06-2348-pcs-building-renderer-skips-the-prelit-flag-test.md` | [What the code does](../decompiling.md#what-the-code-does-game) |
| `2026-11-06-2348-pcs-key-tables-are-androids-codes-cut-to-a-byte.md` | [What the code does](../decompiling.md#what-the-code-does-game) |
| `2026-11-06-2348-pool-flag-reads-have-two-register-orders.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-06-2348-vector-iterator-needs-a-destructor.md` | [Classes, vtables and exception handling](../decompiling.md#classes-vtables-and-exception-handling-classes) |
| `2026-11-06-2349-a-float-or-chain-puts-its-else-first.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-06-2355-a-second-name-for-one-member-stops-cse.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-06-2357-a-clamp-that-tests-twice-is-min-of-max.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-06-2357-a-float-off-by-one-bit-is-a-folded-product.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-06-2357-a-small-arm-parked-after-the-next-jmp.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-06-2357-rdata-floats-twice-are-file-static-consts.md` | [Globals and constants](../decompiling.md#globals-and-constants-data) |
| `2026-11-06-2358-some-of-the-original-isnt-what-cl-emits.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-06-2359-the-skin-plugins-d3d9-code-is-two-sdk-objects.md` | [What the code does](../decompiling.md#what-the-code-does-game) |
| `2026-11-07-0000-a-null-test-of-getweapon-that-android-doesnt-have.md` | [What the code does](../decompiling.md#what-the-code-does-game) |
| `2026-11-07-0001-cmp-ax-two-encodings.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-07-0002-a-load-before-a-jump-into-merged-call-copies.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-07-0002-dead-lea-from-an-inline-getter.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-07-0002-min-as-a-macro-keeps-one-copy-of-its-expression.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-07-0006-an-if-around-a-float-against-a-ternary.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-07-0009-a-label-naming-another-function-needs-the-callee-accepted.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-07-0011-a-vtable-entry-with-a-name-of-another-class.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-07-0012-an-inline-getter-moves-a-constant-after-the-next-factor.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-07-0015-an-aligned-global-gives-its-users-an-ebp-frame.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-07-0015-libjpegs-d3dx-labels-are-cdecl.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-07-0017-pool-getindex-adds-and-its-flags-address-turns-round.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-07-0017-vehicle-sizes-from-operator-new.md` | [Classes, vtables and exception handling](../decompiling.md#classes-vtables-and-exception-handling-classes) |
| `2026-11-07-0019-a-pool-getat-has-no-negative-test-here.md` | [Classes, vtables and exception handling](../decompiling.md#classes-vtables-and-exception-handling-classes) |
| `2026-11-07-0023-a-reference-to-a-draft-gets-no-alias.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-07-0024-a-call-to-another-files-draft-gets-no-alias.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-07-0024-a-file-static-divisor-becomes-one-reciprocal.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-07-0024-a-loop-test-true-on-entry-is-a-break-at-the-top.md` | [Loops](../decompiling.md#loops-loops) |
| `2026-11-07-0024-a-static-const-float-is-a-load.md` | [Globals and constants](../decompiling.md#globals-and-constants-data) |
| `2026-11-07-0024-try-func-compares-against-the-last-build.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-07-0029-an-inlined-bool-call-puts-the-failure-first.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-07-0031-a-base-classs-inline-virtuals-come-out-with-the-first-vtable.md` | [Classes, vtables and exception handling](../decompiling.md#classes-vtables-and-exception-handling-classes) |
| `2026-11-07-0031-a-draft-an-accepted-function-inlines-stays-out-of-ifdef.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-07-0031-cpool-isvalidptr-is-an-if.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-07-0033-a-macro-min-with-a-global-next-doesnt-copy-propagate.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-07-0034-a-dead-pointer-for-a-fourth-byte-is-a-self-assignment.md` | [Loops](../decompiling.md#loops-loops) |
| `2026-11-07-0034-a-local-keeps-the-fld-fstp-of-a-max.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-07-0034-a-loops-pointer-offset-moves-with-unrelated-expressions.md` | [Loops](../decompiling.md#loops-loops) |
| `2026-11-07-0034-bitfields-assigned-together-merge-into-one-byte-write.md` | [Classes, vtables and exception handling](../decompiling.md#classes-vtables-and-exception-handling-classes) |
| `2026-11-07-0034-if-return-true-keeps-an-index-out-of-the-multiply.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-07-0036-global-objects-with-constructors-link-now.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-07-0036-killing-a-build-leaves-its-assemblers-running.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-07-0037-a-global-only-a-draft-uses-grows-bss.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-07-0037-a-zero-default-before-an-if-is-stored-first.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-07-0037-equals-true-is-mov-eax-1-and-cmp.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-07-0041-a-complementary-else-if-merges-identical-tails.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-07-0041-a-constant-times-an-inlines-division-folds-from-either-side.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-07-0041-a-local-used-in-both-branches-keeps-temporaries-out-of-its-slot.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-07-0041-n-minus-one-times-ten-plus-one.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-07-0043-a-low-bits-test-is-and-not-a-signed-remainder.md` | [Globals and constants](../decompiling.md#globals-and-constants-data) |
| `2026-11-07-0043-a-subtracted-size-kept-as-its-own-value.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-07-0043-an-or-of-two-flag-tests-is-two-byte-tests.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-07-0045-a-drafts-address-gets-no-alias.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-07-0045-a-function-label-android-gave-the-wrong-neighbour.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-07-0045-a-locals-signedness-swaps-base-and-index-elsewhere.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-07-0045-a-short-against-minus-one-in-ax-is-66-3d.md` | [Globals and constants](../decompiling.md#globals-and-constants-data) |
| `2026-11-07-0045-ecx-stays-live-across-a-call-to-an-earlier-function-in-the-file.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-07-0046-delete-without-its-own-null-test.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-07-0049-androids-num2deffects-gives-the-originals-registers.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-07-0049-clumpmodelinfos-inlines-are-filed-under-basemodelinfo.md` | [What the code does](../decompiling.md#what-the-code-does-game) |
| `2026-11-07-0049-parentheses-keep-a-float-sums-order.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-07-0050-cmaths-pow-and-log10-keep-a-call-out-of-the-schedule.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-07-0051-an-unused-class-local-fixed-a-float-expression.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-07-0051-functions-csv-puts-cutscenecamera-in-cutsceneobject.md` | [What the code does](../decompiling.md#what-the-code-does-game) |
| `2026-11-07-0051-junk-after-a-ret-goes-with-short-loop-padding.md` | [What the code does](../decompiling.md#what-the-code-does-game) |
| `2026-11-07-0051-n-times-ten-plus-one-is-not-n-times-ten-minus-nine.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-07-0053-a-static-called-with-registers-pins-its-callers-file.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-07-0054-a-divide-then-multiply-by-constants-folds-into-one.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-07-0054-an-early-null-return-is-xor-where-an-if-block-falls-through.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-07-0057-a-getters-byte-shift-can-be-shift-not-mask.md` | [Classes, vtables and exception handling](../decompiling.md#classes-vtables-and-exception-handling-classes) |
| `2026-11-07-0057-swapping-a-sums-operands-keeps-the-other-float-on-the-stack.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-07-0105-a-global-in-data-means-a-static-local.md` | [Globals and constants](../decompiling.md#globals-and-constants-data) |
| `2026-11-07-0105-a-statement-break-stops-constants-folding.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-07-0105-return-shape-moves-the-pushes.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-07-0108-setcc-al-with-no-xor-is-a-byte-return.md` | [Classes, vtables and exception handling](../decompiling.md#classes-vtables-and-exception-handling-classes) |
| `2026-11-07-0109-a-callee-earlier-in-the-file-changes-what-survives-a-call.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-07-0109-a-float-in-st0-across-a-branch-is-a-second-local.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-07-0109-a-switchs-case-order-can-be-read-from-the-table.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-07-0113-renderware-unknown-is-rpanisot-and-baclump.md` | [What the code does](../decompiling.md#what-the-code-does-game) |
| `2026-11-07-0118-a-null-test-of-a-helper-that-cant-fail.md` | [What the code does](../decompiling.md#what-the-code-does-game) |
| `2026-11-07-0118-a-recursive-static-inlines-one-level-on-its-own.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-07-0118-an-sdk-object-can-be-another-version-of-the-file.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-07-0119-a-caller-needs-its-callee-in-the-file.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-07-0119-a-division-keeps-a-float-constant-apart.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-07-0119-a-ternary-reuses-the-argument-register.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-07-0130-try-func-wont-compare-against-a-build-that-doesnt-match.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-07-0134-a-done-flag-loop-is-a-do-while-on-both-tests.md` | [Loops](../decompiling.md#loops-loops) |
| `2026-11-07-0134-deleting-destructors-with-no-callers-come-from-new-and-delete.md` | [Classes, vtables and exception handling](../decompiling.md#classes-vtables-and-exception-handling-classes) |
| `2026-11-07-0136-a-long-push-of-a-small-constant-isnt-cl.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-07-0136-a-near-jump-that-would-fit-short.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-07-0136-a-store-in-both-arms-moves-a-register-save.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-07-0136-indexing-the-array-again-orders-the-address.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-07-0136-or-of-two-returns-keeps-the-branches.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-07-0136-zero-then-if-set-keeps-the-branch.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-07-0140-an-unreferenced-inline-can-come-from-the-next-file.md` | [Classes, vtables and exception handling](../decompiling.md#classes-vtables-and-exception-handling-classes) |
| `2026-11-07-0140-this-build-has-no-pump-while-loading-animations.md` | [What the code does](../decompiling.md#what-the-code-does-game) |
| `2026-11-07-0142-a-preset-result-and-break-gives-the-early-mov-eax.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-07-0142-a-repeated-assignment-moves-a-store.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-07-0142-a-static-function-can-take-an-argument-in-eax.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-07-0142-accessors-on-a-bitfield-read-a-byte.md` | [Classes, vtables and exception handling](../decompiling.md#classes-vtables-and-exception-handling-classes) |
| `2026-11-07-0142-an-if-around-a-do-keeps-a-callee-out-of-line.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-07-0142-an-inline-copy-calls-what-its-inlined-form-inlines.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-07-0142-ida-plugin-callback-labels-fail-the-name-check.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-07-0146-a-case-the-default-covers-makes-a-jump-table.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-07-0146-a-row-copy-indexed-on-both-sides-is-two-cursors.md` | [Loops](../decompiling.md#loops-loops) |
| `2026-11-07-0146-bytes-packed-with-shifts-are-an-explicit-uint32.md` | [Globals and constants](../decompiling.md#globals-and-constants-data) |
| `2026-11-07-0149-a-cast-pointer-local-moves-a-reload-to-eax.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-07-0149-a-result-local-with-break-tests-the-count-after-zeroing.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-07-0149-accept-misses-the-wrong-operator-new.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-07-0149-eventgroups-used-inlines-sit-before-its-constructor.md` | [What the code does](../decompiling.md#what-the-code-does-game) |
| `2026-11-07-0149-flag-declaration-order-decides-the-zero-register.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-07-0149-pool-flush-and-deleting-destructor-come-with-delete.md` | [Classes, vtables and exception handling](../decompiling.md#classes-vtables-and-exception-handling-classes) |
| `2026-11-07-0149-the-same-assignment-in-both-arms-moves-a-slot.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-07-0206-a-function-calling-one-defined-later-is-emitted-after-it.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-07-0206-a-label-of-the-wrong-function.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-07-0206-a-static-array-written-at-several-offsets-fails-the-data-check.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-07-0206-float-constants-folded-across-a-scale.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-07-0206-labels-that-disagree-with-the-source.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-07-0227-an-int-and-an-unsigned-converted-apart-before-adding.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-07-0227-cl-emits-esp-plus-0-with-a-displacement-byte.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-07-0233-a-call-in-each-branch-merges-the-stack-adjustment.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-07-0233-a-one-character-initialiser-zero-fills-from-the-second-byte.md` | [Globals and constants](../decompiling.md#globals-and-constants-data) |
| `2026-11-07-0233-a-partial-initialiser-zeroes-the-rest-from-another-register.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-07-0233-four-pointer-increments-copy-through-two-pointer-pairs.md` | [Loops](../decompiling.md#loops-loops) |
| `2026-11-07-0236-accepting-a-call-to-another-files-draft-writes-no-alias.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-07-0236-cl-shares-a-volatile-locals-slot-with-a-later-local.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-07-0236-the-chunk-after-rtbmp-is-five-sdk-objects.md` | [What the code does](../decompiling.md#what-the-code-does-game) |
| `2026-11-07-0240-a-constant-times-an-inline-division-is-folded.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-07-0240-a-sum-of-squares-loads-in-member-order.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-07-0240-an-else-arm-laid-out-after-a-later-switch.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-07-0240-fxch-fstp-against-fstp-st1-for-a-dead-value.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-07-0240-randomf-gets-a-second-label.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-07-0250-a-float-initialised-at-its-declaration-is-loaded-first.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-07-0250-assignment-order-decides-which-float-stays-on-the-x87-stack.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-07-0254-a-compound-multiply-loads-its-target-first.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-07-0254-a-negated-inline-bool-returned-gives-sete.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-07-0254-a-nested-min-into-a-global-needs-a-local.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-07-0254-both-dot-products-swap-together.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-07-0254-three-early-returns-save-ebx-after-them.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-07-0254-xor-between-two-bools-is-a-caret.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-07-0259-a-byte-table-slot-for-cases-that-equal-the-default.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-07-0302-a-constant-times-the-scaled-screen-stays-two-multiplications.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-07-0303-memset-or-loop-moves-the-inliners-weight.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-07-0303-new-header-removes-the-eh-frame-of-member-destructors.md` | [Classes, vtables and exception handling](../decompiling.md#classes-vtables-and-exception-handling-classes) |
| `2026-11-07-0310-a-draft-outside-nonmatching-keeps-its-inlines-emitted.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-07-0310-a-loop-counted-by-a-short-gets-a-down-counter.md` | [Loops](../decompiling.md#loops-loops) |
| `2026-11-07-0310-a-second-copy-of-a-float-constant-is-a-const-float.md` | [Globals and constants](../decompiling.md#globals-and-constants-data) |
| `2026-11-07-0310-epilogue-copied-into-a-break.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-07-0310-min-and-abs-have-labels-from-android-too.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-07-0311-cls-listing-order-tells-identical-functions-apart.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-07-0314-a-flag-set-before-a-loop-stays-on-the-stack.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-07-0315-a-sum-of-members-ignores-the-order-in-the-source.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-07-0316-an-ftol-in-each-arm-means-the-statement-is-in-each-arm.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-07-0317-a-constant-times-a-bracketed-division-keeps-both-multiplications.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-07-0317-a-flag-androids-code-tests-once-scopes-its-locals.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-07-0317-a-real-constant-first-used-in-a-file-sits-with-its-data.md` | [Globals and constants](../decompiling.md#globals-and-constants-data) |
| `2026-11-07-0317-a-reference-to-an-array-element-changes-the-registers.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-07-0317-an-inline-getter-reads-its-global-before-a-call.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-07-0317-declaring-then-assigning-a-vector-gives-a-temporary.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-07-0322-a-call-to-a-function-defined-earlier-keeps-ecx.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-07-0322-a-dead-load-before-a-constant-is-an-if-with-equal-arms.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-07-0322-try-func-compares-against-the-last-build.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-07-0323-a-callee-with-another-label-needs-a-build.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-07-0323-an-unset-local-can-share-a-switchs-result.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-07-0325-without-new-header-new-array-calls-plain-new.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-07-0326-an-or-of-conditions-spilled-a-flag-that-nested-ifs-kept-in-a-register.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-07-0340-a-16-bit-loop-counter-stops-unrolling.md` | [Loops](../decompiling.md#loops-loops) |
| `2026-11-07-0340-static-key-state-read-through-getpad-calls-it-each-time.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-07-0343-placeholder-vtable-labels-fail-the-name-check.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-07-0346-a-product-of-two-locals-and-a-member-takes-the-locals-first.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-07-0346-an-array-of-a-class-emits-its-implicit-constructor.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-07-0346-pc-calls-an-out-of-line-transformintoworldspace.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-07-0346-pc-has-one-coronas-lights-mult.md` | [What the code does](../decompiling.md#what-the-code-does-game) |
| `2026-11-07-0348-one-load-through-a-copy-rw-compiler.md` | [Loops](../decompiling.md#loops-loops) |
| `2026-11-07-0351-a-copy-loop-padded-to-16-that-the-original-isnt.md` | [Loops](../decompiling.md#loops-loops) |
| `2026-11-07-0351-a-zero-displacement-byte-on-esp.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-07-0354-local-structs-constructors-are-emitted-out-of-line.md` | [Classes, vtables and exception handling](../decompiling.md#classes-vtables-and-exception-handling-classes) |
| `2026-11-07-0359-a-class-with-a-constructor-reaches-a-register-by-assignment.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-07-0359-six-nops-as-loop-padding.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-07-0359-testing-a-flag-apart-moves-a-call-up-a-level.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-07-0400-an-inlined-switch-keeps-its-eh-states.md` | [Classes, vtables and exception handling](../decompiling.md#classes-vtables-and-exception-handling-classes) |
| `2026-11-07-0401-a-const-static-read-from-memory-is-defined-later.md` | [Globals and constants](../decompiling.md#globals-and-constants-data) |
| `2026-11-07-0403-an-unset-local-reads-a-stack-slot.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-07-0405-an-android-label-can-sit-on-the-wrong-function.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-07-0405-clouds-tables-are-writable-data.md` | [Globals and constants](../decompiling.md#globals-and-constants-data) |
| `2026-11-07-0405-entryexits-swaps-and-padding.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-07-0405-renderonexlusprite-takes-thirteen-arguments.md` | [What the code does](../decompiling.md#what-the-code-does-game) |
| `2026-11-07-0405-two-forms-of-the-integer-random-range.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-07-0407-a-callee-defined-above-changes-the-caller.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-07-0407-one-value-in-two-stack-slots-is-two-variables.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-07-0407-parentheses-keep-a-reciprocal-product-together.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-07-0407-the-original-has-a-float-constant-twice.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-07-0413-a-count-in-an-argument-slot-from-a-local-element.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-07-0413-a-refcount-sunk-past-an-inlined-function.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-07-0418-a-draft-that-others-inline-stays-out-of-ifdef.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-07-0418-getters-can-pass-and-still-fail-the-build.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-07-0418-the-neg-of-an-int-before-a-float-add-goes-away.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-07-0419-a-named-local-for-one-table-read-moves-the-others.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-07-0420-self-assignment-of-a-member-is-dropped.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-07-0424-cl-divides-before-multiplying-a-constant-unless-parenthesised.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-07-0427-a-constant-kept-in-a-register-across-two-tests.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-07-0427-an-implicit-destructor-jumps-with-no-vtable-store.md` | [Classes, vtables and exception handling](../decompiling.md#classes-vtables-and-exception-handling-classes) |
| `2026-11-07-0427-bit-fields-of-char-are-signed-and-show-in-how-they-are-read.md` | [Classes, vtables and exception handling](../decompiling.md#classes-vtables-and-exception-handling-classes) |
| `2026-11-07-0427-pool-getslot-with-base-and-index-swapped.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-07-0432-a-plugin-offset-added-once-needs-it-external.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-07-0433-a-pointer-defined-after-its-index-is-the-base.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-07-0433-the-protected-code-was-rewritten-and-it-shows.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-07-0434-went-to-a-label-clears-after-the-callee-is-built.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-07-0435-a-case-that-repeats-the-default-keeps-its-table-entry.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-07-0435-a-const-int-compared-with-a-short-is-a-16-bit-compare.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-07-0435-a-one-case-switch-is-dec-and-jne.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-07-0435-a-running-min-from-a-preset-value-stores-it-first.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-07-0435-a-vector-copied-through-one-slot-is-an-assignment.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-07-0437-a-float-local-stops-constants-folding.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-07-0437-the-order-of-an-or-keeps-a-float-on-the-stack.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-07-0444-a-constant-at-a-second-address-fails-other-functions.md` | [Globals and constants](../decompiling.md#globals-and-constants-data) |
| `2026-11-07-0445-an-unlinked-function-can-decide-an-inlining.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-07-0446-a-byte-loaded-ahead-of-a-branch-from-two-terms.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-07-0446-mov-dec-jne-is-a-one-case-switch.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-07-0451-a-constant-moves-to-the-end-of-a-product.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-07-0451-a-drafts-static-local-needs-an-alias.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-07-0451-an-if-return-inline-stores-each-arm.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-07-0451-zeroing-a-vectors-components-leaves-no-temporary.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-07-0455-a-float-in-rdata-that-isnt-a-constant.md` | [Globals and constants](../decompiling.md#globals-and-constants-data) |
| `2026-11-07-0459-a-failure-flag-set-by-its-own-if-lays-the-failure-first.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-07-0459-a-loops-break-arm-as-else-falls-into-the-code-after.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-07-0459-swapped-global-labels-pass-the-name-check.md` | [Globals and constants](../decompiling.md#globals-and-constants-data) |
| `2026-11-07-0459-two-ifs-where-android-nests-moved-a-far-register.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-07-0500-a-magnitude-the-original-computes-twice.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-07-0500-a-second-dot-product-summed-y-first.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-07-0500-case-blocks-and-loops-that-return-from-inside.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-07-0501-a-physical-with-no-constructor-inlines-the-entry-list.md` | [Classes, vtables and exception handling](../decompiling.md#classes-vtables-and-exception-handling-classes) |
| `2026-11-07-0501-model-index-labels-with-the-binarys-names.md` | [Globals and constants](../decompiling.md#globals-and-constants-data) |
| `2026-11-07-0502-a-new-vector-member-moves-a-header-sensitive-function.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-07-0503-a-clamp-that-compares-with-255-twice.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-07-0503-cl-gives-a-file-static-its-own-calling-convention.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-07-0510-a-global-address-and-a-constant-share-a-64-slot-order.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-07-0510-memset-zero-comes-after-the-comparison.md` | [Globals and constants](../decompiling.md#globals-and-constants-data) |
| `2026-11-07-0512-a-bool-assigned-only-constants-is-threaded-away.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-07-0512-a-shifted-size-folds-its-constant.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-07-0512-fsub-of-two-constants-is-a-const-float.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-07-0512-renderwares-compiler-converts-to-int-in-line.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-07-0513-a-byte-loop-counter-gives-a-countdown.md` | [Loops](../decompiling.md#loops-loops) |
| `2026-11-07-0513-a-divide-then-multiply-split-over-two-statements.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-07-0513-a-pad-inline-that-tests-after-getpad.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-07-0513-an-extra-default-case-grows-the-frame.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-07-0513-shared-case-blocks-show-the-case-order.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-07-0513-two-if-chains-threaded-into-one.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-07-0519-a-clean-draft-can-need-another-drafts-code.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-07-0520-a-macro-missing-from-the-sdk-headers-compiles-to-a-call.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-07-0520-a-test-with-no-jump-is-two-equal-arms.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-07-0520-eh-states-count-inlined-news.md` | [Classes, vtables and exception handling](../decompiling.md#classes-vtables-and-exception-handling-classes) |
| `2026-11-07-0520-jump-sense-of-a-float-compare.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-07-0520-renderwares-compiler-threads-a-flag-set-in-branches.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-07-0520-the-pc-sdks-rphanim-isnt-androids.md` | [What the code does](../decompiling.md#what-the-code-does-game) |
| `2026-11-07-0527-a-dot-product-of-itself-from-a-v3d-goes-z-first.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-07-0527-a-postdecrement-loop-indexes-with-minus-one.md` | [Loops](../decompiling.md#loops-loops) |
| `2026-11-07-0530-a-call-to-a-function-another-file-inlines.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-07-0536-a-char-array-cleared-as-one-byte-and-the-rest.md` | [Globals and constants](../decompiling.md#globals-and-constants-data) |
| `2026-11-07-0536-a-field-cl-reloads-in-a-loop.md` | [Loops](../decompiling.md#loops-loops) |
| `2026-11-07-0536-not-and-test-is-a-complement-and.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-07-0536-p2altmdl-is-five-renderware-objects.md` | [What the code does](../decompiling.md#what-the-code-does-game) |
| `2026-11-07-0536-pcs-renderware-checks-an-index-it-loops-over.md` | [What the code does](../decompiling.md#what-the-code-does-game) |
| `2026-11-07-0536-pcs-renderware-returns-null-once.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-07-0536-renderwares-compiler-inlines-a-callback-passed-to-an-inlined-function.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-07-0536-renderwares-compiler-orders-error-blocks-backwards.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-07-0538-two-constant-multiplies-stay-apart-with-the-first-on-the-left.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-07-0546-weapon-flags-read-through-a-bool-inline.md` | [Classes, vtables and exception handling](../decompiling.md#classes-vtables-and-exception-handling-classes) |
| `2026-11-07-0547-a-callers-registers-can-need-a-drafts-body.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-07-0547-a-second-label-for-a-call-to-max-0.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-07-0547-parentheses-keep-a-half-length-common.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-07-0547-reading-a-global-in-both-arms-puts-the-else-last.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-07-0548-a-counter-reset-in-every-branch-is-zeroed-once.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-07-0548-a-local-const-android-inlined-is-a-global-here.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-07-0548-increment-order-in-a-copy-loop.md` | [Loops](../decompiling.md#loops-loops) |
| `2026-11-07-0550-a-float-constant-folds-through-an-inline-unless-it-goes-through-a-local.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-07-0550-an-inline-flag-test-keeps-the-shift.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-07-0555-a-callees-definition-changes-its-callers.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-07-0555-a-flag-joining-two-paths-lowers-a-calls-weight.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-07-0555-a-string-global-from-another-file-fails-the-name-check.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-07-0555-dinput-is-in-the-platform-sdks-prerelease-folder.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-07-0555-enumerators-in-a-common-header-move-a-global.md` | [Globals and constants](../decompiling.md#globals-and-constants-data) |
| `2026-11-07-0557-a-local-vectors-fields-are-reused-as-its-results.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-07-0608-population-distances-differ-from-android.md` | [What the code does](../decompiling.md#what-the-code-does-game) |
| `2026-11-07-0609-an-unaliased-c-global-overlaps-text-ha.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-07-0609-pcs-rpmatfx-isnt-androids.md` | [What the code does](../decompiling.md#what-the-code-does-game) |
| `2026-11-07-0613-a-bit-and-a-bool-compared-with-xor.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-07-0614-a-compare-ahead-of-a-sum-is-a-hoisted-common-arm.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-07-0621-a-result-read-back-from-the-stack.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-07-0621-acos-times-a-float-constant.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-07-0621-movzx-on-chars-and-j.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-07-0622-i-plus-one-lets-cl-step-a-pointer.md` | [Loops](../decompiling.md#loops-loops) |
| `2026-11-07-0622-pcs-tristripper-isnt-androids.md` | [What the code does](../decompiling.md#what-the-code-does-game) |
| `2026-11-07-0622-renderwares-compiler-tests-a-loops-first-iteration-again.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-07-0622-the-chunk-under-bamesh-is-three-sdk-objects.md` | [What the code does](../decompiling.md#what-the-code-does-game) |
| `2026-11-07-0624-an-uninitialised-return-local-lives-in-an-argument-slot.md` | [What the code does](../decompiling.md#what-the-code-does-game) |
| `2026-11-07-0638-a-wrong-label-can-get-a-second-one.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-07-0639-a-test-the-inlined-flush-jumps-past.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-07-0641-two-bit-tests-of-one-word-load-it-once.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-07-0645-cl-keeps-a-value-in-edx-across-a-call-into-its-own-file.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-07-0645-inline-asm-gets-a-frame-only-with-labels.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-07-0645-self-tail-recursion-becomes-a-loop.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-07-0645-testing-bit-31-is-a-shift.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-07-0649-a-comparison-with-the-constant-loaded-first-is-max-with-it-first.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-07-0650-fcom-fzero-then-fchs-is-the-abs-macro.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-07-0651-a-zero-stays-in-a-register-only-as-far-as-the-original-uses-it.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-07-0654-model-flags-16-bit-tests.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-07-0655-object-type-tests-are-if-chains.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-07-0656-a-clamp-spilled-to-the-stack-is-cmaths-not-the-macro.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-07-0656-a-compound-multiply-reorders-where-the-written-out-product-doesnt.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-07-0656-simple-transform-zeroes-itself.md` | [Classes, vtables and exception handling](../decompiling.md#classes-vtables-and-exception-handling-classes) |
| `2026-11-07-0700-zero-fills-of-a-member-as-rep-stosd-is-a-memset-constructor.md` | [Classes, vtables and exception handling](../decompiling.md#classes-vtables-and-exception-handling-classes) |
| `2026-11-07-0701-an-unreferenced-register-call-is-a-static-that-inlined.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-07-0701-chained-assignment-stores-right-to-left.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-07-0702-identical-adjacent-cases-stay-separate.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-07-0702-return-true-after-each-test-lays-it-before-the-body.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-07-0702-sete-al-then-test-al-is-a-bool-set-by-the-first-test.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-07-0710-setne-without-xor-needs-bool8.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-07-0711-jump-table-with-equal-entries.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-07-0715-a-switch-whose-misses-share-one-exit.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-07-0716-short-loop-padding-in-script4.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-07-0830-if-return-true-return-false-has-no-xor.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-07-0421-including-new-gets-operator-new-array.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-07-0623-a-switchs-case-groups-from-its-index-table.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-07-0623-locals-set-before-an-early-return.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-07-0735-a-conditional-expression-spills-what-an-if-keeps-in-a-register.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-07-0735-a-temporary-copied-into-a-cvector-needs-an-assignment.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-07-0735-an-anonymous-enum-with-a-name-after-it-is-a-member.md` | [Classes, vtables and exception handling](../decompiling.md#classes-vtables-and-exception-handling-classes) |
| `2026-11-07-0735-one-new-per-branch-keeps-its-own-unwind-state.md` | [Classes, vtables and exception handling](../decompiling.md#classes-vtables-and-exception-handling-classes) |
| `2026-11-07-0737-a-file-static-store-can-sink-past-other-memory.md` | [Globals and constants](../decompiling.md#globals-and-constants-data) |
| `2026-11-07-0738-a-jump-back-to-a-flags-initialisation-is-a-store-of-the-same-value.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-07-0738-an-inclusive-upper-bound-is-jg-not-jge.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-07-0742-a-static-arrays-data-check-takes-the-padding-after-it.md` | [Globals and constants](../decompiling.md#globals-and-constants-data) |
| `2026-11-07-0742-cgeneral-int-random-in-range-adds-to-min.md` | [What the code does](../decompiling.md#what-the-code-does-game) |
| `2026-11-07-0742-crgbas-constructor-is-a-call-but-postfx-builds-colours-in-place.md` | [What the code does](../decompiling.md#what-the-code-does-game) |
| `2026-11-07-0742-zero-minus-keeps-a-negation-that-folds-into-a-constant.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-07-0755-a-draft-can-take-an-accepted-inline-copy-with-it.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-07-0756-a-draft-a-matching-function-needs-stays-out-of-nonmatching.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-07-0756-a-file-static-global-lets-a-load-cross-its-store.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-07-0756-a-float-constant-of-minus-two-is-an-integer-random-range.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-07-0756-an-eight-byte-char-array-aligns-the-frame.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-07-0756-cl-factors-a-constant-out-of-x-times-c-plus-c.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-07-0756-cstreaming-tests-the-loop-counter-for-a-txd-in-a-channel.md` | [What the code does](../decompiling.md#what-the-code-does-game) |
| `2026-11-07-0756-strcmp-with-a-literal-is-repe-cmpsb-of-its-length.md` | [Globals and constants](../decompiling.md#globals-and-constants-data) |
| `2026-11-07-0759-an-inline-in-a-cycle-is-only-inlined-once-compiled.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-07-0807-a-counter-set-before-a-minus-one-index.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-07-0807-a-null-result-declared-first-takes-edx.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-07-0811-specialfx-inline-copies-sit-under-skidmarks.md` | [Globals and constants](../decompiling.md#globals-and-constants-data) |
| `2026-11-07-0811-static-local-guard-names-renumber.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-07-0818-a-bit-tested-twice-stays-in-a-register.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-07-0818-a-loop-clearing-two-members-keeps-zero-in-a-register.md` | [Loops](../decompiling.md#loops-loops) |
| `2026-11-07-0818-a-wrong-label-needs-a-second-label.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-07-0818-an-if-around-a-switch-puts-the-false-return-last.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-07-0823-a-negated-cosine-added.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-07-0823-normalise-tests-the-zero-case-first.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-07-0824-a-draft-callee-can-stay-outside-nonmatching.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-07-0824-an-aligned-local-array-gives-an-aligned-ebp-frame.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-07-0824-android-assignment-operators-can-keep-floats-on-the-x87-stack.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-07-0838-a-constant-a-draft-folded-isnt-in-the-binary.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-07-0838-find-who-called-a-fault-under-wine.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-07-0846-a-class-accepts-in-passes.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-07-0846-a-draft-wrapped-away-can-break-an-inline.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-07-0849-one-case-switch-gives-dec-jne.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-07-0849-seconds-times-1000-folds-only-one-way-round.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-07-0849-vtable-entries-need-the-virtuals-name.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-07-0854-a-word-read-of-a-two-byte-class.md` | [Globals and constants](../decompiling.md#globals-and-constants-data) |
| `2026-11-07-0854-two-ifs-push-later-than-one.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-07-0856-a-skip-loop-collapses-only-on-a-plain-increment.md` | [Loops](../decompiling.md#loops-loops) |
| `2026-11-07-0856-testing-a-short-top-bit-is-test-dh-dh.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-07-0905-a-test-after-an-inlined-switch-gets-threaded-past.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-07-0905-try-func-passes-delete-where-the-original-has-delete-array.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-07-0906-an-undefined-label-plus-offset-is-a-wrong-array-index.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-07-0945-two-strcpys-of-one-character-become-a-word-store.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-07-0946-minus-equals-elapsed-milliseconds-multiplies-by-minus-1000.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-07-0947-a-static-set-from-a-call-read-through-a-local.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-07-0954-a-switch-whose-default-walks-the-list.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-07-0954-float-sums-are-reordered-whatever-the-source-order.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-07-1001-a-template-whose-only-user-is-in-asm.md` | [Classes, vtables and exception handling](../decompiling.md#classes-vtables-and-exception-handling-classes) |
| `2026-11-07-1001-masking-a-byte-with-not-0x80.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-07-1001-seek-entity-template-inlines-more-than-cl.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-07-1004-a-shared-return-and-shrink-wrapped-push-from-a-bool-result.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-07-1004-an-inline-called-in-a-loop-stays-inlined.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-07-1007-a-bool-array-set-in-a-loop-is-a-dword-store.md` | [Globals and constants](../decompiling.md#globals-and-constants-data) |
| `2026-11-07-1007-a-constant-before-the-screen-scale-isnt-folded.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-07-1007-byte-loop-counters-give-down-counted-loops.md` | [Loops](../decompiling.md#loops-loops) |
| `2026-11-07-1007-the-label-named-ms-slots-is-one-word-early.md` | [What the code does](../decompiling.md#what-the-code-does-game) |
| `2026-11-07-1035-file-parsers-compare-chars-unsigned.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-07-1036-an-inline-accessors-copy-can-be-accepted.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-07-1036-testing-the-entry-in-place-moves-the-loop-pointer.md` | [Loops](../decompiling.md#loops-loops) |
| `2026-11-07-1036-zero-inits-at-the-declaration-move-above-an-inlined-loop.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-07-1042-min-max-written-as-if-else-reuses-the-argument-slots.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-07-1043-a-signed-byte-count-tested-before-its-float-copy.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-07-1051-a-field-tested-twice-is-two-terms.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-07-1051-chained-assignments-store-right-to-left.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-07-1051-implicit-members-of-a-class-another-file-news.md` | [Classes, vtables and exception handling](../decompiling.md#classes-vtables-and-exception-handling-classes) |
| `2026-11-07-1054-a-one-bit-alpha-store-is-branchless.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-07-1054-a-static-draft-may-only-differ-by-its-convention.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-07-1054-cl-reassociates-a-chain-of-ors.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-07-1054-d3d9-headers-by-relative-path.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-07-1054-rwcores-d3d9-driver-objects-in-the-game.md` | [What the code does](../decompiling.md#what-the-code-does-game) |
| `2026-11-07-1057-a-register-compare-encoded-the-other-way.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-07-1111-a-macro-clamp-of-an-inlined-clamp-tests-twice.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-07-1111-fsub-of-a-negative-constant-is-minus-minus.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-07-1117-2d-and-3d-magnitude-inlined-together.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-07-1117-nop-before-a-short-word-compare.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-07-1121-a-commutative-load-order-from-one-pointer-wont-move.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-07-1121-pc-collision-tests-differ-from-androids.md` | [What the code does](../decompiling.md#what-the-code-does-game) |
| `2026-11-07-1212-a-float-and-returned-as-a-bool.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-07-1212-a-store-both-arms-share-kept-twice.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-07-1212-early-returns-leave-a-jump-to-the-next-instruction.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-07-1227-a-compare-added-to-a-count-isnt-an-increment.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-07-1227-pc-road-block-peds-appear-nearer.md` | [What the code does](../decompiling.md#what-the-code-does-game) |
| `2026-11-07-1233-a-random-range-with-constant-bounds-folds-to-a-negated-span.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-07-1233-seek-radii-at-86fc28-are-not-the-standard-seeks.md` | [Globals and constants](../decompiling.md#globals-and-constants-data) |
| `2026-11-07-1242-a-float-passed-on-through-a-named-local.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-07-1242-a-switch-case-that-only-sets-null.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-07-1242-a-whole-eax-bool-return-is-an-and-expression.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-07-1242-pc-die-tasks-differ-from-android.md` | [What the code does](../decompiling.md#what-the-code-does-game) |
| `2026-11-07-1251-an-early-return-keeps-the-result-in-its-register.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-07-1251-cpointroute-has-a-destructor.md` | [Classes, vtables and exception handling](../decompiling.md#classes-vtables-and-exception-handling-classes) |
| `2026-11-07-1251-the-float-compared-first-is-loaded-first.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-07-1253-rwd3d9setrenderstate-is-inlined-up-to-a-budget.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-07-1253-the-9044-compiler-treats-file-statics-like-externs.md` | [Globals and constants](../decompiling.md#globals-and-constants-data) |
| `2026-11-07-1310-switch-from-an-inlined-bool-helper.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-07-1311-bracketed-product-keeps-two-constants.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-07-1313-a-static-const-float-stays-a-float-in-pow.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-07-1313-calls-in-a-sum-follow-declaration-order.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-07-1313-entryinfonode-add-clears-previous.md` | [What the code does](../decompiling.md#what-the-code-does-game) |
| `2026-11-07-1317-a-while-loop-before-a-call-keeps-it-a-call.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-07-1317-assigning-erases-result-reorders-its-argument.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-07-1317-std-vector-code-comes-from-the-toolchains-header.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-07-1318-a-constant-ternary-for-a-subtask-is-two-calls.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-07-1318-a-createsubtask-switch-with-no-initial-null.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-07-1318-a-negated-dot-product-that-is-a-multiply.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-07-1318-a-vector-built-from-three-expressions.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-07-1318-gotopointandstandstill-settarget-compares-the-radius-with-itself.md` | [What the code does](../decompiling.md#what-the-code-does-game) |
| `2026-11-07-1338-compare-constant-off-by-one.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-07-1338-dropped-getter-call.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-07-1451-a-bool-set-in-switch-cases-is-threaded-only-without-a-join.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-07-1451-a-case-returning-null-sets-the-pivot-without-a-compare.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-07-1451-a-cases-place-decides-which-tail-it-merges-into.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-07-1455-a-clamp-that-tests-the-bound-first.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-07-1455-pc-complex-die-differs-from-android.md` | [What the code does](../decompiling.md#what-the-code-does-game) |
| `2026-11-07-1501-a-self-tail-call-becomes-a-loop.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-07-1501-an-early-return-folded-into-the-else.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-07-1501-two-factors-of-a-product-in-two-statements.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-07-1501-where-a-copy-goes-moves-every-register.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-07-1509-a-pointer-tested-as-bool-with-a-ternary.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-07-1509-inline-dotproduct-sums-differently-from-the-written-sum.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-07-1513-inline-getter-changes-registers.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-07-1513-negated-bool-call-byte-sbb.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-07-1513-switch-default-reads-argument-slot.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-07-1540-tweak-floats-are-read-from-their-own-rdata.md` | [Globals and constants](../decompiling.md#globals-and-constants-data) |
| `2026-11-07-1543-7faa00-is-the-sdks-32-bit-index-buffer-create.md` | [What the code does](../decompiling.md#what-the-code-does-game) |
| `2026-11-07-1543-a-result-variable-keeps-false-in-a-register.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-07-1543-cl-makes-an-and-with-ffff7fff-a-byte-and.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-07-1543-the-9044-compiler-compares-memory-with-a-dword-loop.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-07-1543-the-9044-compiler-folds-a-constant-local-tables-entry.md` | [Globals and constants](../decompiling.md#globals-and-constants-data) |
| `2026-11-07-1610-a-half-cosine-plus-a-half-is-factored.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-07-1610-a-ternary-between-two-members-is-an-integer-copy.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-07-1610-a-uint8-sum-before-a-modulo.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-07-1610-an-early-return-pushes-a-register-later.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-07-1610-eh-states-follow-the-cases-source-order.md` | [Classes, vtables and exception handling](../decompiling.md#classes-vtables-and-exception-handling-classes) |
| `2026-11-07-1610-if-ge-zero-else-for-a-float-test.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-07-1611-a-ctor-label-naming-another-class.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-07-1611-pc-subtask-chains-end-in-task-finished.md` | [What the code does](../decompiling.md#what-the-code-does-game) |
| `2026-11-07-1615-a-constant-in-a-register-shows-two-comparisons-share-it.md` | [Globals and constants](../decompiling.md#globals-and-constants-data) |
| `2026-11-07-1615-a-float-local-loaded-then-replaced.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-07-1615-a-switch-compare-tree-split-shows-a-hidden-case.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-07-1615-return-true-after-the-epilogue.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-07-1705-an-inline-added-to-a-shared-header-moves-another-files-code.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-07-1705-androids-plist-null-isnt-in-the-original.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-07-1705-static-guard-names-change-in-the-nonmatching-build.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-07-1733-a-float-copy-through-a-nested-assignment-uses-the-fpu.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-07-1733-an-out-of-line-cvector-product-shows-its-operand-order.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-07-1733-one-or-among-early-returns-moves-their-shared-block.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-07-1804-a-negation-by-minus-one.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-07-1804-a-parity-jump-is-a-less-or-equal.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-07-1804-a-zero-reloaded-into-the-result-register.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-07-1804-case-order-rotates-scratch-registers.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-07-1804-identical-case-bodies-keep-their-own-epilogues.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-07-1814-and-or-without-parentheses.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-07-1814-clamp-a-local-not-an-inline-call.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-07-1814-early-returns-keep-minus-one-in-a-register.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-07-1814-parenthesise-a-product-to-keep-its-factors.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-07-1819-a-callees-body-lets-a-ref-local-share-an-argument-slot.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-07-1819-dead-copies-the-original-keeps.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-07-1824-a-class-result-built-on-each-path.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-07-1824-a-loop-counter-zeroed-before-a-call.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-07-1824-a-moved-function-can-turn-a-register-compare-round.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-07-1824-a-test-of-a-bitfield-count-ahead-of-its-loop.md` | [Loops](../decompiling.md#loops-loops) |
| `2026-11-07-1833-a-single-use-float-local-is-computed-at-its-use.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-07-1833-createsubtask-inlined-at-constant-call-sites.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-07-1833-max-operand-order-in-fcomp.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-07-1839-a-precomputed-square-is-added-first.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-07-1839-a-timer-tested-twice.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-07-1844-a-drafts-static-renumbers-the-files-other-statics.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-07-1844-a-visible-callee-lets-a-load-survive-the-call.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-07-1844-three-bools-in-adjacent-bytes-are-an-array.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-07-1854-task-timer-stop-keeps-dur-minus-elapsed.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-07-1936-equality-with-a-call-keeps-its-operand-order.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-07-1936-switch-default-shares-the-final-return.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-07-1945-a-two-case-switch-with-a-shared-body-is-an-if-chain.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-07-1945-cplaceable-getright-inlines-as-an-if-return.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-07-2035-one-case-returning-keeps-the-others-in-a-register.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-07-2035-the-compared-constant-passed-on.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-07-2056-a-for-loops-first-test-is-je-in-the-9044-compiler.md` | [Loops](../decompiling.md#loops-loops) |
| `2026-11-07-2056-rpworlds-d3d9-objects-in-the-game.md` | [What the code does](../decompiling.md#what-the-code-does-game) |
| `2026-11-07-2056-the-9044-compiler-zero-extends-a-ushort-inside-the-loop.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-07-2121-a-throttle-cleared-and-added-to-in-each-arm.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-07-2121-a-vector-sum-works-out-its-right-operand-first.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-07-2121-pc-plane-and-heli-ai-differ-from-android.md` | [What the code does](../decompiling.md#what-the-code-does-game) |
| `2026-11-07-2139-an-inline-copy-that-calls-a-constructor-the-file-defines.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-07-2139-patrol-route-labels-that-name-the-wrong-function.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-07-2139-scanner-loop-index-incremented-after-the-load.md` | [Loops](../decompiling.md#loops-loops) |
| `2026-11-07-2147-a-null-store-before-the-if-gives-the-case-its-own-zero.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-07-2147-shared-case-labels-for-one-merged-block.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-07-2152-a-bool-from-a-flag-test-ends-and-al-1.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-07-2152-a-dead-test-leaves-its-load.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-07-2152-switch-case-blocks-follow-the-source-with-shared-bodies-grouped.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-07-2156-plane-tests-add-a-negated-distance.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-07-2157-a-repeated-test-through-another-address-is-an-inlines-own.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-07-2158-a-duplicated-tail-with-its-own-epilogue.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-07-2230-a-dead-block-still-numbers-its-exception-states.md` | [Classes, vtables and exception handling](../decompiling.md#classes-vtables-and-exception-handling-classes) |
| `2026-11-07-2230-a-jump-table-from-zero-needs-a-case-zero.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-07-2230-an-explicit-instantiation-changes-inlining-elsewhere.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-07-2230-two-early-returns-share-their-pushed-arguments.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-07-2239-a-constructor-defined-later-still-inlines.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-07-2239-two-calls-not-a-ternary-argument.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-07-2253-global-delete-aliased-to-a-class-delete.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-07-2254-bracketed-product-keeps-its-factor-order.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-07-2255-weapon-audio-entity-constructor-order.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-07-2258-a-nested-accessor-called-in-a-loop-is-called-once-before-it.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-07-2319-a-post-decrement-count-keeps-cl-from-unrolling.md` | [Loops](../decompiling.md#loops-loops) |
| `2026-11-07-2319-an-aligned-global-gives-an-ebp-frame.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-07-2319-cl-folds-a-one-bit-mask-compare-into-test.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-07-2342-a-divide-then-multiply-by-constants-folds.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-07-2342-a-member-as-the-temporary-of-a-conversion.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-07-2342-chained-assignment-stores-the-right-hand-member-first.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-07-2342-cover-coordinates-result-is-ignored.md` | [What the code does](../decompiling.md#what-the-code-does-game) |
| `2026-11-08-0008-a-bool8-return-gives-a-bare-setcc.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-08-0008-a-switch-of-returns-keeps-merged-blocks-in-another-order.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-08-0044-pc-ik-task-clones-pass-an-empty-id.md` | [What the code does](../decompiling.md#what-the-code-does-game) |
| `2026-11-08-0107-a-clearing-loop-before-a-call-lets-it-inline.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-08-0107-android-temporaries-for-array-indexes-swap-registers.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-08-0129-a-case-that-does-what-the-default-does.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-08-0129-a-draft-left-compiled-for-its-callees-copy.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-08-0129-a-template-instances-statics-where-android-has-literals.md` | [Globals and constants](../decompiling.md#globals-and-constants-data) |
| `2026-11-08-0129-inline-members-defined-in-the-file-whose-copies-they-are.md` | [Classes, vtables and exception handling](../decompiling.md#classes-vtables-and-exception-handling-classes) |
| `2026-11-08-0130-a-base-class-alias-of-a-pointer-costs-a-register.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-08-0130-an-empty-user-declared-destructor-stores-the-vtable-again.md` | [Classes, vtables and exception handling](../decompiling.md#classes-vtables-and-exception-handling-classes) |
| `2026-11-08-0130-eh-states-stop-at-the-last-call-that-can-throw.md` | [Classes, vtables and exception handling](../decompiling.md#classes-vtables-and-exception-handling-classes) |
| `2026-11-08-0138-a-callees-body-lets-temporaries-share-a-slot.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-08-0138-a-guard-bit-with-no-code-is-an-empty-constructor.md` | [Globals and constants](../decompiling.md#globals-and-constants-data) |
| `2026-11-08-0138-x87-operand-order-follows-whether-a-callees-body-is-compiled.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-08-0146-cl-factors-a-float-sum-unless-a-product-is-parenthesised.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-08-0146-parentheses-round-a-product-move-the-x87-scheduling.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-08-0200-a-memcpy-into-a-local-array-aligns-the-renderware-frame.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-08-0200-a-two-value-flags-test-is-a-switch-where-it-is-dec-and-sub.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-08-0203-a-bool-returned-once-stays-in-a-register.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-08-0203-integer-compare-operand-order.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-08-0210-a-bitfield-getter-reloads-the-flags.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-08-0210-accept-drops-the-underscore-of-a-label.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-08-0210-an-unused-local-keeps-a-value-on-the-fpu-stack.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-08-0309-a-local-declared-inside-a-nested-if-loads-late.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-08-0309-a-null-test-in-the-assignment-condition-loads-into-a-temporary.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-08-0309-a-ternary-between-consecutive-enum-values-on-a-bit-field-is-an-or.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-08-0309-returning-the-constant-keeps-the-local-out-of-the-return-register.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-08-0317-a-clamp-that-tests-its-upper-bound-twice-is-max-of-min.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-08-0317-a-copy-of-a-member-just-stored-reloads-when-another-store-comes-between.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-08-0317-a-placeables-matrix-copied-through-the-const-getter.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-08-0317-a-raw-byte-takes-a-bit-with-and-not-and-or.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-08-0317-cl-inlines-a-later-defined-function-too.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-08-0317-one-statement-per-case-gives-one-jump-table.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-08-0317-swapped-base-and-index-can-be-declaration-order.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-08-0323-a-float-zero-read-through-an-int-pointer-stays-on-the-stack.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-08-0323-copying-a-cvectors-bits-leaves-its-last-member-in-a-register.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-08-0323-script-compares-go-straight-to-updatecompareflag.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-08-0329-a-bool-accessor-reads-its-bit-with-shr.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-08-0329-a-bool-set-in-an-if-isnt-a-sete.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-08-0329-a-dead-store-stays-while-its-locals-scope-runs-past-a-call.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-08-0329-an-inlines-result-in-a-local-keeps-it-out-of-line.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-08-0408-a-draft-can-change-functions-that-dont-call-it.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-08-0408-a-loop-counter-incremented-first-keeps-a-register.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-08-0408-a-negated-or-returned-at-the-end-is-an-early-return.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-08-0408-a-new-value-for-an-argument-takes-its-slot.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-08-0408-pc-adds-a-float-to-a-byte-speed.md` | [What the code does](../decompiling.md#what-the-code-does-game) |
| `2026-11-08-0434-an-inlined-memcpy-into-a-big-local-array-aligns-the-frame.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-08-0434-cl-drops-a-call-whose-result-it-throws-away.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-08-0730-enumerators-in-a-shared-header-swap-playloadeddialogue.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-08-0824-cplaceable-getright-inlined-where-this-build-calls-it.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-08-0851-a-float-scaled-in-an-if-stays-on-the-x87-stack.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-08-1046-a-functions-statics-are-in-reverse-order.md` | [Globals and constants](../decompiling.md#globals-and-constants-data) |
| `2026-11-08-1046-an-unused-float-to-byte-conversion-keeps-its-ftol.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-08-1046-one-block-with-two-entries-was-written-twice.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-08-1121-an-isset-test-before-a-called-isoutoftime.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-08-1121-fromsubtract-subtracts-x-first.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-08-1121-two-returns-of-one-call-set-ecx-before-the-push.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-08-1159-callee-body-in-place-with-its-calls-out-of-line.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-08-1159-colour-global-as-static-data.md` | [Globals and constants](../decompiling.md#globals-and-constants-data) |
| `2026-11-08-1159-index-list-in-two-threes.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-08-1213-inline-copies-at-a-files-start-match-from-its-uses.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-08-1213-steering-clamps-and-min-with-the-constant-first.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-08-1213-the-x-term-of-a-squared-distance-loads-its-factors-swapped.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-08-1220-a-return-test-then-an-if-else-puts-one-case-out-of-line.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-08-1220-an-if-block-lets-an-address-taken-local-share-a-spill-slot.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-08-1220-pc-train-code-differs-from-android.md` | [What the code does](../decompiling.md#what-the-code-does-game) |
| `2026-11-08-1221-a-function-compiled-without-optimisation.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-08-1226-a-bool-set-by-an-if-stays-in-a-register.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-08-1226-a-byte-tested-above-zero-with-jbe.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-08-1226-a-one-bit-flag-returned-with-and-al.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-08-1237-a-divide-by-a-constant-is-a-file-local-reciprocal.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-08-1237-a-float-loaded-before-a-position-select.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-08-1237-a-null-anim-test-stores-the-zero-register.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-08-1254-a-default-in-the-else-shares-the-ret.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-08-1254-a-retry-loop-with-the-count-tested-first.md` | [Loops](../decompiling.md#loops-loops) |
| `2026-11-08-1254-an-inline-if-chain-keeps-its-pointer.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-08-1318-eventhandler-duck-lengths.md` | [What the code does](../decompiling.md#what-the-code-does-game) |
| `2026-11-08-1318-return-not-break-shares-a-null-path.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-08-1318-three-way-getter-double-null-test.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-08-1339-a-protection-jump-doesnt-mean-the-bytes-moved.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-08-1339-a-sector-clamp-that-calls-floor-twice.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-08-1339-double-floor-pops-after-add-esp.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-08-1339-isvalidslot-and-gettxd-test-the-slot-pointer.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-08-1339-true-false-returns-fill-eax.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-08-1358-a-crect-temporary-is-eight-bytes-of-frame.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-08-1358-round-robin-registers-shift-after-a-differing-case.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-08-1358-weapon-flag-test-through-isweaponflagset.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-08-1358-x-times-minus-one.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-08-1413-a-redundant-parenthesis-moves-a-reload-in-an-unrolled-loop.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-08-1413-a-scale-by-a-global-loaded-once.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-08-1413-inline-copies-before-pedgeometryanalyser.md` | [What the code does](../decompiling.md#what-the-code-does-game) |
| `2026-11-08-1413-min-with-the-constant-first.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-08-1413-recompute-the-expression-to-keep-the-local-on-the-fpu-stack.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-08-1413-two-getpositions-under-one-test-as-constructor-arguments.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-08-1423-an-inline-callees-body-lets-a-global-stay-in-a-register.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-08-1444-a-uint8-getter-keeps-the-byte-load-apart.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-08-1444-one-cross-jump-and-fp-operand-order-in-cgarage-update.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-08-1445-a-cast-in-each-use-keeps-a-byte-in-ebx.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-08-1445-a-constant-one-ulp-under-a-round-value-is-a-product.md` | [Globals and constants](../decompiling.md#globals-and-constants-data) |
| `2026-11-08-1445-clearmousehistory-is-a-member-on-pc.md` | [What the code does](../decompiling.md#what-the-code-does-game) |
| `2026-11-08-1445-parentheses-keep-a-float-constant-chain-apart.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-08-1520-a-call-argument-evaluated-into-a-local-first.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-08-1520-a-float-cast-moves-the-argument-store-before-this.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-08-1520-a-script-flag-cleared-before-the-call.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-08-1520-a-separate-swap-temporary-gets-its-own-slot.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-08-1534-a-static-global-flips-an-unrelated-product.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-08-1534-ccolpoint-has-an-empty-constructor.md` | [Classes, vtables and exception handling](../decompiling.md#classes-vtables-and-exception-handling-classes) |
| `2026-11-08-1534-parenthesise-a-compound-assignments-quotient.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-08-1553-a-loop-exit-test-moved-into-the-loop.md` | [Loops](../decompiling.md#loops-loops) |
| `2026-11-08-1553-parentheses-keep-a-negated-product-whole.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-08-1559-a-negated-angle-constant-keeps-its-fchs-outside.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-08-1559-pc-plane-code-differs-from-android.md` | [What the code does](../decompiling.md#what-the-code-does-game) |
| `2026-11-08-1600-a-compare-flag-set-in-an-if-keeps-its-frame-slot.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-08-1600-fchs-in-a-determinant-means-negated-slopes.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-08-1642-cl-also-keeps-locals-in-dead-argument-slots.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-08-1642-cl-reorders-a-float-sum-whatever-the-source-order.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-08-1642-rpskins-x86-blend-is-one-function-split-in-four-rows.md` | [What the code does](../decompiling.md#what-the-code-does-game) |
| `2026-11-08-1700-values-computed-before-a-store-stay-in-memory.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-08-1702-commutative-float-operands-are-ordered-by-cl.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-08-1702-inlined-clamp-stores-constants-directly.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-08-1702-strcpy-of-one-character-is-a-word-store.md` | [Globals and constants](../decompiling.md#globals-and-constants-data) |
| `2026-11-08-1734-a-bool-getter-tests-with-shr.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-08-1734-constant-returns-share-the-epilogues.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-08-1734-declaration-order-decides-which-local-is-spilled.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-08-1734-inline-weight-of-a-call-site.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-08-1734-physical-getmatrix-has-no-allocation-check.md` | [Classes, vtables and exception handling](../decompiling.md#classes-vtables-and-exception-handling-classes) |
| `2026-11-08-1745-a-constant-at-a-join-is-an-assignment-in-that-branch.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-08-1745-a-negated-x87-compare-is-an-or-with-the-branches-swapped.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-08-1745-a-ternary-setcc-follows-the-written-condition.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-08-1745-case-order-decides-which-switch-tails-merge.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-08-1745-pc-map-functions-take-fewer-arguments.md` | [What the code does](../decompiling.md#what-the-code-does-game) |
| `2026-11-08-1831-a-copy-passed-as-a-temporary-frees-its-slot.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-08-1831-a-same-file-callee-that-only-reads-keeps-a-pointer-live.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-08-1831-sine-and-cosine-worked-out-once-for-two-vectors.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-08-1845-a-bit-field-set-before-a-status-store-takes-another-register.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-08-1845-a-counting-while-loop-compiles-to-a-division.md` | [Loops](../decompiling.md#loops-loops) |
| `2026-11-08-1845-an-if-else-assignment-keeps-the-initial-null-on-the-stack.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-08-1845-floor-is-cmaths-floors-copy.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-08-1900-a-flag-store-next-to-a-shared-tail-decides-cross-jumping.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-08-1900-an-fdiv-by-a-pooled-constant-is-a-static-const-divisor.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-08-1900-inline-virtuals-in-a-task-header-moved-another-files-schedule.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-08-1940-a-declaration-in-vehicle-h-moves-eventhandler.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-08-1940-findtyrenearestpoint-returns-a-piece-type-minus-13.md` | [What the code does](../decompiling.md#what-the-code-does-game) |
| `2026-11-08-1940-not-less-than-is-not-greater-or-equal.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-08-1940-switch-cases-in-the-order-of-their-constants.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-08-1950-an-inlined-copy-squares-y-first.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-08-1951-a-repeated-expression-keeps-a-value-on-the-x87-stack.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-08-1951-an-index-local-gives-sub-and-add-around-the-address.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-08-1951-two-float-constant-multiplies-folded-on-a-call-result.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-08-1955-a-flag-pushed-from-ecx-without-a-load.md` | [What the code does](../decompiling.md#what-the-code-does-game) |
| `2026-11-08-1955-a-loop-bound-compared-with-jle.md` | [Loops](../decompiling.md#loops-loops) |
| `2026-11-08-1955-androids-unused-local-is-a-hint.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-08-1955-float-compares-through-the-flag-fix-earlier-tails.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-08-1955-which-locals-order-a-commutative-fadd.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-08-1959-a-float-copied-out-as-an-int-stays-in-memory.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-08-1959-set-then-override-keeps-the-branch.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-08-1959-tail-duplication-moves-with-unrelated-cases.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-08-2003-a-constant-first-strcmp-keeps-its-int.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-08-2003-dotproduct-operands-and-a-written-out-magnitude.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-08-2003-scanforblockednodes-passes-the-local-dir.md` | [What the code does](../decompiling.md#what-the-code-does-game) |
| `2026-11-08-2024-a-folded-test-weighs-on-a-blocks-inlining.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-08-2024-a-for-loops-counter-outlives-the-loop.md` | [Loops](../decompiling.md#loops-loops) |
| `2026-11-08-2024-an-inlines-product-is-reassociated.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-08-2024-float-equals-a-literal-is-an-integer-compare.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-08-2024-scale-two-blends-after-their-if-chain.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-08-2027-rect-temporaries-in-sibling-calls-each-get-a-slot.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-08-2027-swapped-twin-functions-break-the-build.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-08-2032-task-createsubtask-finished-case.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-08-2046-a-drafts-static-locals-have-other-names-in-the-nonmatching-build.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-08-2046-a-file-local-inline-gives-the-files-out-of-line-copy.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-08-2046-a-switch-on-the-index-plus-what-was-taken-off.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-08-2046-constant-multiplies-in-one-expression-fold-into-one.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-08-2142-a-late-initialised-local-is-declared-where-it-is-set.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-08-2142-an-inline-getter-moves-scheduling-and-registers.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-08-2142-early-returns-that-read-the-result-local-are-one-return.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-08-2142-fragile-collide-response-flips-with-any-shared-declaration.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-08-2142-gravity-is-a-literal-the-asm-labels-gravity.md` | [Globals and constants](../decompiling.md#globals-and-constants-data) |
| `2026-11-08-2142-three-case-values-as-range-compares.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-08-2143-a-static-const-in-an-unrolled-loop-is-loaded-from-rdata.md` | [Globals and constants](../decompiling.md#globals-and-constants-data) |
| `2026-11-08-2143-a-zeroing-else-without-its-return-moves-the-arm-after-the-return.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-08-2143-an-if-assigned-parameter-keeps-an-inline-select-on-the-x87-stack.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-08-2143-unused-locals-beyond-a-count-not-modulo-eight.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-08-2213-a-reference-local-before-a-call-costs-the-zero-register.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-08-2217-byte-stores-in-reverse-field-order-are-a-chained-assignment.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-08-2217-cl-unrolls-a-short-float-loop-with-a-variable-count.md` | [Loops](../decompiling.md#loops-loops) |
| `2026-11-08-2224-a-bitfield-read-as-less-than-one.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-08-2224-a-literal-aliased-in-one-unit-breaks-other-units-drafts.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-08-2224-a-switchs-first-block-goes-last.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-08-2224-an-int-ternary-sets-all-of-eax.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-08-2224-plus-equals-and-a-written-out-sum-load-in-other-orders.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-08-2244-a-flag-cleared-after-the-call.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-08-2244-a-local-shared-by-two-cases-moves-the-whole-frame.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-08-2244-an-if-around-the-store-shares-the-case-return.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-08-2244-patrol-route-add-keeps-the-false-return-last.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-08-2252-modff-and-powf-are-math-h-inlines-over-doubles.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-08-2325-a-matrix-inverted-into-itself-is-copy-initialised.md` | [Classes, vtables and exception handling](../decompiling.md#classes-vtables-and-exception-handling-classes) |
| `2026-11-08-2325-a-patched-first-instruction-can-still-match.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-08-2325-a-return-false-laid-out-right-after-its-test-is-an-else.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-08-2325-inline-getters-brought-the-collide-response-back.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-09-0039-a-bool-local-puts-the-or-body-first.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-09-0039-a-global-object-before-function-statics-renumbers-their-guards.md` | [Globals and constants](../decompiling.md#globals-and-constants-data) |
| `2026-11-09-0039-a-product-chain-is-reordered-unless-its-factors-are-locals.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-09-0039-a-vector-built-by-its-constructor-stays-on-the-fpu-stack.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-09-0039-an-unused-float-compare-is-two-arms-storing-the-same-value.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-09-0039-cmp-1-sbb-neg-is-less-than-one.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-09-0039-crects-constructor-takes-bottom-before-top.md` | [What the code does](../decompiling.md#what-the-code-does-game) |
| `2026-11-09-0039-gettimestepinseconds-divided-by-a-member-is-reassociated.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-09-0146-bool-set-before-a-compare-chain.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-09-0146-dot-product-term-order-is-not-the-sources.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-09-0146-product-in-each-arm.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-09-0202-guard-words-renumber-with-initialisers.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-09-0202-header-constants-two-headers.md` | [Globals and constants](../decompiling.md#globals-and-constants-data) |
| `2026-11-09-0233-a-call-whose-result-is-dropped-is-an-empty-if.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-09-0233-pc-fireinstanthit-differs-from-android.md` | [What the code does](../decompiling.md#what-the-code-does-game) |
| `2026-11-09-0244-a-files-header-constants-start-its-rdata.md` | [Globals and constants](../decompiling.md#globals-and-constants-data) |
| `2026-11-09-0302-data-check-reads-padding-after-a-constant.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-09-0313-a-clamp-that-copies-the-limit-is-an-if-per-arm.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-09-0313-an-unused-load-of-a-bool-is-an-if-with-identical-arms.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-09-0313-fabs-of-a-double-constant-compared-as-a-float.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-09-0320-initialisers-drop-zero-stores.md` | [Globals and constants](../decompiling.md#globals-and-constants-data) |
| `2026-11-09-0320-named-atexit-labels.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-09-0326-atexit-only-initialisers-have-no-key.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-09-0326-const-class-static-copied-from-another.md` | [Globals and constants](../decompiling.md#globals-and-constants-data) |
| `2026-11-09-0326-made-up-thunk-labels-fail-the-name-check.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-09-0449-a-header-block-is-inside-its-files-bss.md` | [Globals and constants](../decompiling.md#globals-and-constants-data) |
| `2026-11-09-0449-link-order-within-a-folder-is-ascii.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-09-0502-a-files-data-table-strings-come-before-its-header-constants.md` | [Globals and constants](../decompiling.md#globals-and-constants-data) |
| `2026-11-09-0512-adding-a-multiple-of-itself-is-folded-unless-parenthesised.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-09-0550-an-accepted-call-to-max-links-elsewhere.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-09-0606-a-bool-inline-returns-the-mask-without-a-compare.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-09-0606-a-case-assigning-the-default-keeps-its-own-block.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-09-0606-a-conditional-expression-moves-a-functions-registers.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-09-0606-assign-after-the-early-return-test.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-09-0633-a-same-file-callee-keeps-an-x87-value-across-the-call.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-09-0633-switch-case-order-decides-which-calls-share-code.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-09-0645-a-dead-store-keeps-a-case-zero-test.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-09-0645-a-literal-argument-decides-an-inline.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-09-0645-one-return-of-the-variable-instead-of-early-returns.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-09-0651-a-second-alias-label-makes-a-name-contested.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-09-0651-an-early-return-keeps-a-later-call-out-of-line.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-09-0651-callees-defined-in-the-file-let-addresses-stay-unescaped.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-09-0655-a-2d-distance-kept-on-the-fpu-is-two-float-locals.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-09-0655-a-pointer-reloaded-from-a-parameter-on-one-path-is-an-uninitialised-local.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-09-0655-a-results-array-larger-than-its-max-count.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-09-0655-a-switch-whose-tail-loads-the-variable-wants-assignments.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-09-0704-anim-group-enumerators-flip-the-collide-response.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-09-0704-chained-assignment-stores-right-to-left.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-09-0704-early-returns-in-sequence-or-one-test.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-09-0704-for-loop-skipping-comment-lines-calls-twice.md` | [Loops](../decompiling.md#loops-loops) |
| `2026-11-09-0704-group-responses-return-the-callees-allocator.md` | [What the code does](../decompiling.md#what-the-code-does-game) |
| `2026-11-09-0710-a-const-local-copy-of-a-global-keeps-it-in-a-register.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-09-0710-an-eight-byte-struct-local-aligns-the-frame.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-09-0710-locals-scoped-to-their-blocks-shrink-the-frame.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-09-0710-renderware-built-with-the-games-compiler.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-09-0727-a-call-result-in-a-local-keeps-the-arms-pushes-apart.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-09-0727-a-piece-type-switch-is-an-if-chain.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-09-0727-an-if-else-around-the-work-saves-a-register-late.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-09-0727-an-inline-callees-body-lets-a-value-live-across-the-call.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-09-0751-a-2d-magnitude-from-a-copy-initialised-cvector2d.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-09-0751-a-null-store-after-delete-not-skipped.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-09-0751-an-else-arms-call-inlined-at-weighted-72.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-09-0751-enumerators-added-to-a-shared-header-can-flip-another-units-frame.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-09-0753-a-min-of-a-magnitude-with-the-constant-first.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-09-0753-the-time-step-in-the-call-schedules-a-negation-early.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-09-0841-a-local-declared-at-its-use-drops-a-store-and-a-slot.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-09-0841-a-model-test-or-a-cheat-and-wheel-tests-without-parentheses.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-09-0841-a-multiply-in-each-arm-of-an-if-else.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-09-0841-abs-of-an-abs-is-an-out-of-line-call.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-09-0841-cmp-plus-one-jae-is-less-than-a-constant-plus-one.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-09-0841-flags-added-not-ored.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-09-0841-not-greater-is-je-less-or-equal-is-jp.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-09-0841-the-data-check-says-which-sites-use-the-literal.md` | [Globals and constants](../decompiling.md#globals-and-constants-data) |
| `2026-11-09-0841-the-matrix-pointer-flips-a-dot-products-operand.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-09-0841-zeros-assigned-in-each-case-move-cvector-temporaries.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-09-0949-a-statement-copied-into-both-branches-merges-with-other-registers.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-09-1012-assignment-order-in-a-loops-first-if-aligns-its-head.md` | [Loops](../decompiling.md#loops-loops) |
| `2026-11-09-1023-stores-in-every-arm-are-hoisted-above-the-test.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-09-1309-an-unrelated-float-argument-moves-an-faddp.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-09-1327-getforward-hoists-both-getmatrix-calls.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-09-1354-a-declared-then-assigned-vector-keeps-its-temporary.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-09-1440-an-else-chain-merges-returns-forward.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-09-1451-equivalent-pool-ctor-rewrites-new-alias.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-09-1539-a-big-same-file-function-inlined-with-its-switch-folded.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-09-1540-a-flag-set-by-an-if-not-ored.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-09-1545-a-char-array-initialised-with-one-character.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-09-1545-a-guarded-tail-after-a-switch-goes-with-its-first-case.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-09-1546-cdoor-constructor-is-a-memset.md` | [Classes, vtables and exception handling](../decompiling.md#classes-vtables-and-exception-handling-classes) |
| `2026-11-09-1547-a-getter-on-a-call-result-moves-the-call-first.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-09-1548-a-dot-product-through-the-pointer-parameter.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-09-1549-a-dead-initialiser-and-a-reset-give-the-registers.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-09-1550-a-bool-to-a-bitfield-as-if-else.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-09-1551-max-as-an-if-and-loop-products-that-flip-in-pairs.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-09-1606-a-bool-from-a-compare-retests-a-condition.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-09-1614-a-chained-assignment-picks-which-local-stays-in-memory.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-09-1614-a-constant-between-a-global-and-a-call-loads-the-global-late.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-09-1614-a-sentinel-set-on-each-path-that-needs-it.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-09-1614-an-inline-the-original-inlines-only-with-a-higher-inlt.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-09-1637-a-three-term-if-raises-a-calls-inline-weight.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-09-1637-a-zero-added-to-z-turns-its-add-round.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-09-1637-camera-h-declarations-and-4c27d4-by-count.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-09-1637-parentheses-stop-cl-sharing-a-factor-between-two-products.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-09-1642-a-bool-flag-set-from-a-bool-call-with-setne.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-09-1642-a-clamp-of-a-byte-that-folds-to-a-reload.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-09-1642-a-draft-kept-compiled-for-its-inline-copies.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-09-1642-a-heading-kept-on-the-x87-stack.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-09-1642-a-switch-orders-the-funclets.md` | [Classes, vtables and exception handling](../decompiling.md#classes-vtables-and-exception-handling-classes) |
| `2026-11-09-1644-an-inline-pc-calls-out-of-line-inlined-by-one-caller.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-09-1644-fild-then-fsub-is-a-float-subtraction.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-09-1644-two-arms-share-a-call-only-when-it-ends-both.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-09-1657-a-bool-cast-into-a-dword-bit-field-gives-setne-movzx.md` | [Classes, vtables and exception handling](../decompiling.md#classes-vtables-and-exception-handling-classes) |
| `2026-11-09-1657-a-zero-register-in-a-switch-prologue-is-a-zeroed-local.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-09-1657-an-add-in-its-own-statement-is-scheduled-later.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-09-1657-an-early-return-in-a-case-keeps-minus-one-in-a-register.md` | [Classes, vtables and exception handling](../decompiling.md#classes-vtables-and-exception-handling-classes) |
| `2026-11-09-1657-inline-counts-in-shared-headers-flip-three-more-functions.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-09-1657-the-compare-flag-store-pattern-gives-the-source-form.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-09-1657-the-same-call-twice-in-one-condition.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-09-1709-a-vector-declared-then-assigned-keeps-its-temporary.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-09-1710-a-tail-jump-that-keeps-the-callers-argument.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-09-1711-a-store-of-the-default-before-the-test.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-09-1712-an-inline-inlined-at-one-call-site-only.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-09-1732-a-bool-cast-into-a-bitfield-skips-the-zeroing.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-09-1732-an-early-return-joins-the-switchs-shared-return.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-09-1732-sub-je-dec-je-is-a-switch.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-09-1738-a-switch-without-a-default-reads-the-new-temporary.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-09-1738-compare-the-short-field-not-its-int-copy.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-09-1834-a-loop-form-sets-the-inline-weights-after-it.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-09-1837-reread-the-field-instead-of-a-local-copy.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-09-1903-a-shared-store-last-lets-branches-merge-into-the-else.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-09-1910-a-branching-ternary-lays-out-its-true-arm-first.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-09-1914-labels-c-plus-plus-filt-cant-read.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-09-1934-accept-picks-a-second-label-the-nonmatching-link-loses.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-09-1934-pc-ped-to-player-conversations-differs-from-android.md` | [What the code does](../decompiling.md#what-the-code-does-game) |
| `2026-11-09-1934-switch-or-if-chain-from-the-compare-order.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-09-2030-a-table-defined-out-of-order-compares-its-padding.md` | [Globals and constants](../decompiling.md#globals-and-constants-data) |
| `2026-11-09-2048-an-early-return-shares-the-last-copy-when-its-if-wraps-the-rest.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-09-2112-a-post-increment-in-the-call-keeps-a-pool-slots-null.md` | [Loops](../decompiling.md#loops-loops) |
| `2026-11-09-2112-one-condition-for-two-cases-that-return-early.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-09-2130-a-negated-dot-product-against-a-positive-constant.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-09-2130-an-early-return-block-from-a-final-if-return-true.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-09-2146-members-of-a-class-template-count-unused.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-09-2150-a-negated-or-puts-return-true-inline.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-09-2257-pc-transition-finished-has-no-loading-scene-flag.md` | [What the code does](../decompiling.md#what-the-code-does-game) |
| `2026-11-09-2257-test-ja-is-an-unsigned-less-or-equal-zero.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-09-2257-this-kept-on-the-stack-from-a-call-on-another-object.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-09-2347-an-unused-inlines-body-flips-stats-cpp.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-09-2352-a-moved-functions-short-esp-form-is-equivalent.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-10-0033-a-bool-expression-in-an-int8-gives-movsx.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-10-0033-a-vector-divide-written-as-times-one-over.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-10-0033-a-vector2d-divided-through-operator-slash-keeps-a-copy-of-y.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-10-0033-a-wrong-alias-resolves-to-another-function-without-error.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-10-0044-a-first-case-jumping-to-the-end-is-the-else-of-a-negated-if.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-10-0052-a-divisor-named-once-becomes-a-reciprocal.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-10-0140-two-stats-flips-cancel.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-10-0146-a-null-pushed-for-a-ped-argument.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-10-0146-an-accept-repoints-the-files-zero-constant.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-10-0146-two-returns-tail-call-through-the-argument-slot.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-10-0216-array-fill-loop-order.md` | [Loops](../decompiling.md#loops-loops) |
| `2026-11-10-0252-assigning-a-default-constructed-temporary.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-10-0255-a-case-adding-to-a-fallen-through-value-is-one-constant.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-10-0255-a-member-byte-kept-in-bl-across-switches-is-a-local.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-10-0322-component-copies-fix-the-mirror.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-10-0350-a-found-flag-keeps-a-search-loop-unrotated.md` | [Loops](../decompiling.md#loops-loops) |
| `2026-11-10-0410-a-constant-register-store-early-in-a-branch-is-its-first-statement.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-10-0435-an-int8-tested-against-a-float-zero.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-10-0441-a-chunks-placeholders-can-be-another-files-inlines.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-10-0451-a-returned-and-is-an-int-an-if-returning-true-is-a-byte.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-10-0453-an-alias-to-a-second-label-breaks-the-nonmatching-link.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-10-0506-a-switch-of-cvector-temporaries-copied-then-changed.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-10-0519-a-test-that-ends-the-function-as-an-early-return.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-10-0547-a-bitfield-copied-with-shl-sar-is-signed.md` | [Globals and constants](../decompiling.md#globals-and-constants-data) |
| `2026-11-10-0603-operand-pairing-follows-the-count-of-inlined-temporaries.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-10-0620-an-or-in-the-early-returns-puts-the-false-block-last.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-10-0726-a-returned-bool-call-as-setne-is-a-ternary.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-10-0808-an-else-if-chain-keeps-the-first-return-true-in-line.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-10-0836-setne-after-a-bool-call-can-be-if-not-return-false-return-true.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-10-0912-a-bool-set-by-a-call-or-false-is-an-if-else.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-10-0945-one-or-anywhere-puts-the-shared-false-block-last.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-10-1050-finding-emitted-inline-copies.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-10-1105-this-and-a-parameter-swap-registers-until-a-call-result-is-a-local.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-10-1130-a-split-range-test-is-two-tests-in-the-source.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-10-1134-vc10-rejects-flt-max-spellings.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-10-1205-steam-agrees-on-a-rewritten-form.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-10-1239-inline-getter-reorders-float-product.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-10-1242-a-draft-that-try-func-all-calls-a-match.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-10-1304-a-loop-of-one-lets-its-calls-inline.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-10-1350-a-field-stored-back-unchanged-is-a-decrement-and-an-inlined-increment.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-10-1350-a-register-pushed-only-around-a-loop-wants-an-if.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-10-1353-a-constant-argument-makes-a-call-inline.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-10-1441-an-hresult-local-compares-with-a-zero-register.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-10-1506-switch-case-temporaries-dont-share-slots.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-10-1602-a-global-read-at-an-offset-accepts-with-the-wrong-label.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-10-1602-a-value-multiplied-in-twice-wants-two-compound-assignments.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-10-1602-one-call-of-an-inlined-function-stays-a-call.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-10-1603-inliner-weight-is-per-site-not-per-caller-size.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-10-1711-a-statement-after-a-shared-tail-keeps-the-arms-apart.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-10-1721-a-new-member-in-a-shared-class-moves-another-files-registers.md` | [Classes, vtables and exception handling](../decompiling.md#classes-vtables-and-exception-handling-classes) |
| `2026-11-10-1721-a-product-written-out-in-each-sum.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-10-1745-a-switch-with-no-default-leaves-its-variable-unset.md` | [What the code does](../decompiling.md#what-the-code-does-game) |
| `2026-11-10-1849-a-sum-of-squares-follows-the-locals-declaration-order.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-10-1903-a-counter-cleared-at-its-declaration-moves-a-push-past-the-early-returns.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-10-1927-a-negated-product-places-its-fchs-by-how-its-written.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-10-2000-an-inlined-function-with-eh-is-turned-down-before-scoring.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-10-2016-accept-a-vtables-targets-first.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-10-2020-a-clamp-written-twice-keeps-the-int.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-10-2223-a-derived-constructor-that-calls-its-base-is-an-inline-copy.md` | [Classes, vtables and exception handling](../decompiling.md#classes-vtables-and-exception-handling-classes) |
| `2026-11-10-2240-a-key-copy-named-by-the-wrong-getter-reads-the-wrong-label.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-10-2306-a-bool8-call-stored-in-a-bool-is-test-and-setne.md` | [Globals and constants](../decompiling.md#globals-and-constants-data) |
| `2026-11-10-2306-an-int16-returning-xor-eax-is-an-int-ternary.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-10-2306-two-fabs-in-float-locals-give-the-double-fxch.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-10-2326-a-flag-bit-tested-with-shr-is-an-inline-flag-test.md` | [Globals and constants](../decompiling.md#globals-and-constants-data) |
| `2026-11-11-0158-a-byte-wide-bool-copy-against-its-inlined-uses.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-11-0241-a-reload-order-that-only-the-drafts-header-declarations-give.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-11-0327-postfx-labels-blur-and-infrared.md` | [What the code does](../decompiling.md#what-the-code-does-game) |
| `2026-11-11-0403-two-ifs-with-the-same-body-and-a-return-are-the-merged-or.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-11-0425-a-while-loop-before-a-call-keeps-it-a-call-where-a-for-inlines-it.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-11-0435-a-merged-return-follows-the-ifs-polarity.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-11-0540-an-or-chain-copy-returning-al-is-a-ternary.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-11-0741-a-run-of-copies-belongs-to-the-code-after-it.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-11-0755-comdat-selection-tells-a-files-own-functions-from-its-copies.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-11-0934-parentheses-round-a-float-copy-give-fld-fstp.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-11-1114-the-sdks-idioms-dont-move-the-sunk-pushes.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-11-1137-a-memset-local-can-align-the-frame.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-11-1359-a-chained-float-assignment-keeps-it-on-the-fpu.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-11-1359-inline-depth-doesnt-reach-a-callees-callee.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-11-1407-a-negated-float-test-before-an-exit-is-a-positive-test-around-the-rest.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-11-1412-a-draft-ahead-of-a-function-in-its-file-can-be-what-it-needs.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-11-1414-a-pointer-walked-from-a-field-is-an-index-or-a-copy.md` | [Loops](../decompiling.md#loops-loops) |
| `2026-11-11-1415-an-inline-getter-for-one-operand-sets-a-subtractions-load-order.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-11-1421-the-9044-compiler-leas-a-member-address-from-a-fresh-load.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-11-1435-a-delete-without-an-if-tests-the-pointer-before-copying-it.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-11-1435-a-getter-whose-return-is-in-parentheses-isnt-reassociated.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-11-1446-a-blocks-locals-take-dead-argument-slots-where-the-functions-dont.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-11-1446-cl-drops-a-null-test-of-a-pointer-it-has-read-through.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-11-1459-a-float-cast-on-the-divisor-moves-the-stores-after-it.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-11-1459-an-inlined-calls-argument-is-a-global-until-the-first-call.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-11-1459-and-eax-minus-3-means-a-signed-bitfield.md` | [Globals and constants](../decompiling.md#globals-and-constants-data) |
| `2026-11-11-1502-a-draft-later-in-the-file-can-be-what-an-earlier-function-needs.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-11-1509-a-case-that-returns-keeps-the-shared-tail.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-11-1509-a-mask-narrowed-after-an-assignment.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-11-1511-fromsubtract-for-operator-minus-turns-a-difference-s-load-order.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-11-1513-a-helper-inlined-everywhere-can-be-found-by-a-functions-twin.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-11-1514-a-counter-zeroed-ahead-of-the-other-initialisers-is-a-while-loop.md` | [Loops](../decompiling.md#loops-loops) |
| `2026-11-11-1514-a-length-loop-with-its-own-pointer-is-a-for-over-the-pointer.md` | [Loops](../decompiling.md#loops-loops) |
| `2026-11-11-1514-a-loop-unrolled-into-constant-stores-walks-a-pointer.md` | [Loops](../decompiling.md#loops-loops) |
| `2026-11-11-1516-a-match-can-need-several-callee-drafts-compiled.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-11-1524-camera-h-members-flip-pad-tuned-functions.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-11-1525-a-getmodelinfo-per-test-keeps-the-flag-loads-apart.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-11-1525-a-separate-local-for-one-branchs-value-swaps-two-slots-back.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-11-1526-a-copy-kept-in-memory-means-the-source-is-changed-after.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-11-1531-a-half-angle-in-radians-is-androids-degtorad-macro.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-11-1535-a-base-class-copied-through-the-stack-is-a-cast.md` | [Classes, vtables and exception handling](../decompiling.md#classes-vtables-and-exception-handling-classes) |
| `2026-11-11-1537-stack-slots-are-shared-by-scope-not-liveness.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-11-1538-a-flag-set-where-the-original-sets-it-fixes-registers.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-11-1538-a-jump-table-needs-case-0-written-out.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-11-1538-branch-probability-moves-inline-weights.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-11-1538-degtorads-brackets-schedule-the-fmul.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-11-1538-else-if-chain-places-a-shared-return.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-11-1539-a-product-chain-in-the-originals-factor-order.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-11-1539-a-wrap-loop-over-zero-kept-by-a-self-subtraction.md` | [Loops](../decompiling.md#loops-loops) |
| `2026-11-11-1540-case-order-picks-which-identical-stores-merge.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-11-1548-an-alias-row-four-bytes-early-from-an-incremented-index.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-11-1551-a-dead-block-with-only-its-first-call-left-can-be-a-precedence-slip.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-11-1553-a-branchs-own-vector-keeps-sin-and-cos-in-memory.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-11-1553-a-callees-nested-return-null-sets-its-inlined-copys-register.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-11-1553-a-positive-pointer-test-stores-an-immediate.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-11-1553-a-static-const-table-read-in-a-switch-case-folds-to-a-constant.md` | [Globals and constants](../decompiling.md#globals-and-constants-data) |
| `2026-11-11-1553-a-vertex-declarations-offset-is-a-local-beside-the-stride.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-11-1553-a-while-search-loop-keeps-a-later-inline-a-call.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-11-1553-early-returns-give-a-zero-register.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-11-1553-parentheses-round-a-compared-product-move-a-call-cleanup.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-11-1553-tangent-edges-in-a-struct-and-a-cross-product.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-11-1613-a-merged-case-body-still-turns-the-register-rotation.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-11-1615-a-chained-member-and-local-assignment-takes-a-slot.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-11-1616-a-member-store-after-an-address-taken-local-reloads-it.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-11-1617-a-bracketed-fov-scale-keeps-its-two-constants.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-11-1618-a-clamp-on-a-local-sizes-the-frame.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-11-1621-vc10-places-a-branch-that-falls-through-to-the-shared-return.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-11-1628-a-negation-scaled-to-radians-is-degtorad-of-the-negation.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-11-1629-parentheses-round-the-fade-drop-a-dead-value-with-fxch-fstp.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-11-1638-the-9044-compiler-keeps-a-case-that-shares-default.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-11-1639-a-sums-operand-order-follows-code-further-down.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-11-1639-removing-android-parentheses-and-wrapping-an-argument.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-11-1642-a-shared-return-can-need-a-turned-test-and-the-else.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-11-1707-a-setne-on-a-returned-calls-result-means-a-byte-wide-return.md` | [Classes, vtables and exception handling](../decompiling.md#classes-vtables-and-exception-handling-classes) |
| `2026-11-11-1707-fromsubtract-also-sets-the-order-magnitudesqr-sums-the-squares.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-11-1712-a-list-walk-that-loads-through-the-copy-is-a-for-loop.md` | [Loops](../decompiling.md#loops-loops) |
| `2026-11-11-1714-a-search-over-parentheses-matched-five-scheduling-drafts.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-11-1716-fromsubtract-sets-an-inlined-dot-products-term-order.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-11-1719-operator-minus-where-android-has-fromsubtract-can-set-magnitudesqrs-order.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-11-1720-a-branch-to-one-of-two-pushes-is-a-call-in-each-arm.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-11-1744-and-eax-forms-of-a-float-test-against-zero.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-11-1744-merging-asm-files-gives-own-labels-a-cs-prefix.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-11-1754-a-test-of-bit-31-is-a-shift-unless-the-and-is-signed.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-11-1822-a-factor-cl-pulls-out-itself-schedules-unlike-one-written-out.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-11-1823-const-float-locals-count-as-valued-locals.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-11-1824-a-call-written-in-both-arms-hoists-its-argument-load.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-11-1825-a-hoisted-argument-of-both-arms-needs-its-parentheses-in-both.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-11-1825-parentheses-round-a-macro-or-another-statements-argument.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-11-1827-parentheses-round-a-comparisons-sum-fix-integer-loads-further-down.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-11-1853-parentheses-moves-come-in-pairs-and-the-inverse-mass-sum.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-11-1900-a-guarded-denominator-is-an-if-else.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-11-1900-copy-a-chained-member-from-the-stored-one.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-11-1900-parentheses-round-a-header-getters-division.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-11-1920-an-if-whose-body-is-the-same-return-keeps-its-tests-an-empty-body-doesnt.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-11-1931-a-bracketed-negation-plus-a-constant.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-11-1931-a-clamp-on-a-local-in-its-own-statement.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-11-1931-two-spellings-of-min-stop-the-clamps-jump-threading.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-11-1938-a-flag-reused-by-a-second-loop-stays-in-memory.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-11-1938-parentheses-round-a-negated-product-keep-its-neg.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-11-1938-radtodeg-brackets.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-11-1952-a-bitfield-cleared-after-a-global-read-keeps-its-own-store.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-11-2007-a-pointer-or-null-return-branches-when-the-argument-is-cleared.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-11-2016-a-callees-single-return-keeps-its-inlined-copys-slot.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-11-2016-android-getmatrix-where-a-draft-reads-m-pmat.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-11-2016-reading-a-field-through-the-array-moves-the-loop-pointer.md` | [Loops](../decompiling.md#loops-loops) |
| `2026-11-11-2017-a-vector-declared-ahead-of-a-block-of-temporaries-takes-their-slots.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-11-2054-a-search-loop-that-sets-a-flag-isnt-unrolled.md` | [Loops](../decompiling.md#loops-loops) |
| `2026-11-11-2100-a-positive-test-round-the-body-keeps-the-second-returns-copy.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-11-2105-a-flag-returned-from-one-failure-path-is-an-else-if-chain-with-one-return.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-11-2113-a-reused-locals-slot-says-which-variable-a-later-value-went-in.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-11-2133-header-parentheses-act-on-every-call-site.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-11-2204-handlingmgr-h-defines-3-6-before-50.md` | [Globals and constants](../decompiling.md#globals-and-constants-data) |
| `2026-11-11-2211-the-final-return-tests-sense-picks-a-loop-register.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-11-2212-two-lone-calls-bracketed-together.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-11-2220-swapped-memory-operands-show-only-as-data-problems.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-11-2221-a-step-then-a-while-is-not-a-rotated-do-while.md` | [Loops](../decompiling.md#loops-loops) |
| `2026-11-11-2221-a-value-written-out-at-each-use-gets-its-own-slot-and-argument-copies.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-11-2223-a-zero-in-the-files-own-rdata-is-a-function-static.md` | [Globals and constants](../decompiling.md#globals-and-constants-data) |
| `2026-11-11-2306-a-files-listing-compiles-its-drafts-with-nonmatching.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-11-2306-vc6-leaves-statics-and-inlining-alone.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-11-2317-a-made-up-out-of-line-twin-goes-once-the-inlines-copy-is-aliased.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-11-2318-vc6-gives-an-early-null-return-its-own-epilogue.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-11-2318-vc6-ob1-keeps-calls-the-sdk-objects-keep.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-11-2318-vc6-reloads-a-static-global-and-inlines-rwfreelistdestroy.md` | [Globals and constants](../decompiling.md#globals-and-constants-data) |
| `2026-11-11-2325-vc6-keeps-static-helpers-on-the-stack-convention.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-11-2325-vc6-loads-the-empty-strings-byte-for-a-char-array-cleared-with-quotes.md` | [Globals and constants](../decompiling.md#globals-and-constants-data) |
| `2026-11-11-2330-a-store-before-the-end-with-its-own-return-gets-its-own-epilogue.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-11-2333-vc6-drops-d3dxmatrixa16s-alignment-and-its-frame.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-11-2342-renderware-float-to-int-is-int32fromreal.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-11-2342-vc6-inlines-the-image-copy-helpers-by-itself.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-12-0002-a-16-bit-local-zero-extends-inside-the-loop.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-12-0012-vc6-an-inlined-helpers-locals-want-their-initialisers-at-the-declaration.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-12-0012-vc6-old-9044-epilogue-notes-were-early-returns-and-per-branch-calls.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-12-0020-a-block-local-copy-declared-at-the-top-keeps-its-stores-together.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-12-0020-component-assignments-instead-of-the-constructor-swap-a-product.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-12-0022-vc6-for-increments-order-the-induction-updates.md` | [Loops](../decompiling.md#loops-loops) |
| `2026-11-12-0022-vc6-lays-out-the-if-arm-first.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-12-0022-vc6-sum-and-store-orders.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-12-0024-a-vc6-caller-can-need-a-callees-definition-above-it.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-12-0024-vc6-folds-a-division-by-a-constant-at-full-precision.md` | [Globals and constants](../decompiling.md#globals-and-constants-data) |
| `2026-11-12-0024-vc6-follows-the-sdk-macros-brackets.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-12-0024-vc6-merges-a-setter-macro-written-in-each-branch.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-12-0024-vc6-moves-code-with-a-statements-place.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-12-0025-a-global-read-before-the-first-call-is-a-local-at-the-top.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-12-0026-vc6-orders-a-float-sums-terms-itself.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-12-0029-vc6-shares-a-loops-failure-with-the-flag-test-after-it-through-a-break.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-12-0030-vc6-list-walk-returns-from-inside-the-loop.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-12-0031-xor-before-a-16-bit-load-from-the-conditionals-arm-order.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-12-0039-an-inline-that-calls-back-into-its-caller-stays-a-call-there.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-12-0040-vc6-inlines-a-static-with-one-call-site-whatever-its-size.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-12-0048-vc6-pushes-a-calls-arguments-in-each-branch-when-each-branch-has-the-call.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-12-0056-vc6-a-cl13-written-out-macro-can-be-what-stops-its-callers-inlining.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-12-0102-a-callee-defined-after-its-caller-is-inlined-before-its-own-inlines.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-12-0107-a-whole-vector-copy-flips-later-products.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-12-0107-float-zeroes-from-memsets-register.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-12-0107-vc6-inlines-a-function-whose-loop-is-a-call-to-an-inlined-helper.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-12-0108-a-helpers-own-copy-can-match-in-a-form-its-inlined-copies-dont.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-12-0108-an-index-stepped-down-in-place-keeps-its-register.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-12-0108-vc6-a-written-out-level-of-a-recursive-static-is-a-call-in-the-source.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-12-0116-a-repeated-term-bracketed-at-every-copy.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-12-0119-vc6-a-single-call-static-is-kept-once-the-caller-has-inlined-enough.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-12-0120-bracketed-dot-products-fix-an-unrolled-loops-term-order.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-12-0128-a-bracketed-float-member-argument-is-copied-through-the-x87.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-12-0128-a-constant-pair-in-the-files-rdata-can-be-class-statics.md` | [Globals and constants](../decompiling.md#globals-and-constants-data) |
| `2026-11-12-0128-a-frame-layout-difference-can-be-a-different-argument.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-12-0128-an-array-initialiser-after-the-other-stores-shares-a-zero-register.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-12-0128-assignments-at-the-top-of-each-branch-keep-a-variable-in-memory.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-12-0129-a-header-loop-inlines-with-the-index-it-steps.md` | [Loops](../decompiling.md#loops-loops) |
| `2026-11-12-0136-a-new-member-can-replace-an-alignment-pad.md` | [Classes, vtables and exception handling](../decompiling.md#classes-vtables-and-exception-handling-classes) |
| `2026-11-12-0146-definition-order-only-counts-inside-a-call-cycle.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-12-0157-a-real-function-inside-another-files-run-is-a-header-inline-so-skip-it-for-the-files-place.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-12-0208-vc6-a-cleanup-loop-that-decrements-first-is-a-pre-decrement-test.md` | [Loops](../decompiling.md#loops-loops) |
| `2026-11-12-0209-vc6-an-inlined-copy-can-decide-a-store-order-the-standalone-doesnt.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-12-0210-vc6-schedules-a-loop-of-stores-apart-from-the-same-stores-written-out.md` | [Loops](../decompiling.md#loops-loops) |
| `2026-11-12-0217-vc6-rotates-a-for-ever-loop-but-not-while-true.md` | [Loops](../decompiling.md#loops-loops) |
| `2026-11-12-0221-vc6-a-flag-set-from-a-helpers-result-shares-its-eax.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-12-0221-vc6-calls-statics-defined-below-the-caller-once-its-inlining-runs-out.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-12-0226-a-flag-and-a-ternary-move-an-if-arm-out-of-line.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-12-0226-vc6-folds-n-greater-than-1-into-the-loops-first-test-but-not-n-ge-2.md` | [Loops](../decompiling.md#loops-loops) |
| `2026-11-12-0226-vc6-lays-out-the-frame-by-the-block-a-local-is-declared-in.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-12-0226-vc6-sets-a-register-for-a-float-flag-tested-later.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-12-0229-a-big-callee-is-turned-down-before-scoring-whatever-its-eh.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-12-0229-dead-stores-come-back-when-the-locals-address-goes-to-code-cl-drops-later.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-12-0241-returns-that-fall-through-decide-which-copy-of-a-tail-is-kept.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-12-0243-a-missing-copy-points-at-the-emitters-source.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-12-0244-a-copys-name-from-its-references-alias-rows.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-12-0253-vc6-statement-order-around-calls-and-where-a-zero-register-is-free.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-12-0303-a-row-that-ends-without-a-ret-is-split-from-the-next.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-12-0308-a-reference-to-the-matrix-lets-cases-tail-merge.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-12-0308-a-retry-written-as-continue-stops-address-hoisting.md` | [Loops](../decompiling.md#loops-loops) |
| `2026-11-12-0308-comparison-sides-decide-the-cmp-operand-order.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-12-0308-defining-a-called-function-reorders-the-files-compile.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-12-0308-naming-the-equal-parameter-keeps-it-live.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-12-0315-a-loop-with-its-own-counter-swaps-base-and-index.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-12-0319-vc6-bracketed-products-order-a-matrix-sums-terms.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-12-0320-sdk-macros-and-pc-only-statements-in-renderware-near-misses.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-12-0320-vc6-a-clamped-value-in-a-local-and-the-first-local-frees-its-arguments-slot.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-12-0320-vc6-one-copy-of-a-tail-two-arms-share-is-a-flag-tested-after-them.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-12-0331-cl-13-raises-an-inline-s-cost-once-the-caller-has-grown.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-12-0356-vc6-a-cl13-forceinline-helper-inlines-what-the-original-calls-from-it.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-12-0406-a-lea-base-is-cl-s-operand-order-not-the-sources.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-12-0406-cl-13-ignores-where-a-scalar-local-is-declared.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-12-0407-a-shared-call-block-loads-ecx-before-the-last-push.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-12-0418-a-redundant-return-keeps-an-early-exit-from-shrink-wrapping.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-12-0419-vc6-inlines-an-inline-function-defined-after-its-caller.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-12-0424-vc6-base-and-index-ignore-the-sums-form.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-12-0426-a-draft-whose-code-matches-can-still-differ-in-its-strings.md` | [Globals and constants](../decompiling.md#globals-and-constants-data) |
| `2026-11-12-0426-vc6-a-flag-compared-with-true-keeps-true-in-a-register.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-12-0426-vc6-a-search-result-tested-again-puts-the-shared-tail-after-the-found-arm.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-12-0442-vc6-a-value-read-once-into-a-local-sets-a-loops-induction-pointers.md` | [Loops](../decompiling.md#loops-loops) |
| `2026-11-12-0442-vc6-cses-a-subtraction-written-in-both-arms.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-12-0442-vc6-static-inline-inlines-where-plain-static-is-called.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-12-0457-one-call-per-group-of-arms-is-a-result-test-after-them.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-12-0517-implicit-constructors-are-emitted-late-explicit-ones-in-the-head-run.md` | [Classes, vtables and exception handling](../decompiling.md#classes-vtables-and-exception-handling-classes) |
| `2026-11-12-0600-vc6-inlined-helpers-locals-get-a-frame-region-each.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-12-0601-vc6-near-misses-arithmetic-and-loop-forms.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-12-0623-vc6-sdk-macro-brackets-round-lone-operands-set-x87-load-order.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-12-0624-vc6-statement-order-stops-a-cross-jump-between-cases.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-12-0625-vc6-a-bsp-stack-counter-initialised-where-declared.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-12-0643-a-global-arrays-definition-emits-its-classs-generated-constructor.md` | [Classes, vtables and exception handling](../decompiling.md#classes-vtables-and-exception-handling-classes) |
| `2026-11-12-0644-copies-already-emitted-found-by-aligning-the-objects-order.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-12-0651-a-third-pair-of-brackets-is-not-the-second.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-12-0733-vc6-fields-in-function-level-locals-computed-ahead-of-their-conversions.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-12-0734-vc6-sdk-conversion-macros-straight-into-the-destination.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-12-0735-vc6-an-inline-budget-the-original-runs-out-of.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-12-0740-copies-only-a-draft-emits.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-12-0741-an-unused-local-still-emits-the-inlines-copy.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-12-0750-copies-emitted-out-of-the-originals-order.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-12-0804-vc6-an-array-member-indexed-by-a-variable-through-a-local-for-the-array.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-12-0805-a-copy-the-object-emits-in-another-form-means-the-headers-body-is-off.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-12-0805-any-declaration-camera-cpp-gains-flips-process-dw-cammancam.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-12-0815-a-function-defined-ahead-with-string-literals-moves-a-symbol-number-pad.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-12-0816-vc6-a-counter-whose-address-is-taken-keeps-the-imul-by-the-index.md` | [Loops](../decompiling.md#loops-loops) |
| `2026-11-12-0819-vc6-a-pointer-read-through-the-macro-is-copied-first.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-12-0826-shared-byte-copies-placed-by-elimination.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-12-0850-a-conversion-moved-into-an-inline-reorders-a-later-product.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-12-0900-a-sweep-that-skips-matched-names-misses-a-files-own-static-copy.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-12-0911-vc6-a-case-result-returned-once-saves-its-register-in-the-case.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-12-0912-vc6-statement-placement-decides-pointer-steps-and-zero-registers.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-12-0913-batched-variants-change-vc6-inlining.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-12-1005-vc6-flag-or-assigned-and-tail-under-a-later-test.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-12-1008-copy-sweeps-indexed-on-relocated-bytes-missed-global-getters.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-12-1009-process-dw-cammancam-flips-on-an-added-inline-not-a-count.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-12-1049-the-md5-object-is-prebuilt.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-12-1050-patched-functions-have-no-steam-row.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-12-1050-vc6-inlined-helpers-result-set-in-each-case.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-12-1051-try-func-passes-a-relocated-getter-against-a-plain-immediate.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-12-1052-process-dw-cammancam-flips-on-a-plain-declaration-in-vehicle-h.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-12-1101-stepping-pointer-keeps-a-second-induction-pointer.md` | [Loops](../decompiling.md#loops-loops) |
| `2026-11-12-1121-vc6-pushes-a-size-both-arms-pass-ahead-of-the-test.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-12-1142-vc6-padding-a-setter-measures-the-inline-budget.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-12-1215-vc6-a-cl13-do-while-behind-a-test-is-a-for-loop.md` | [Loops](../decompiling.md#loops-loops) |
| `2026-11-12-1222-a-local-set-null-again-in-the-skipping-branch.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-12-1222-explicit-template-instantiation-changes-inline-scores.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-12-1222-vc10-differences-name-source-changes-for-cl-13-drafts.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-12-1223-steam-has-other-source-for-some-functions.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-12-1224-vc10-reads-the-matrix-twice-through-the-uncast-pointer.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-12-1227-vc6-a-constant-argument-pushed-ahead-of-a-calls-arguments-is-a-nested-call.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-12-1227-vc6-not-less-than-is-test-ah-5-greater-or-equal-is-and-eax-100h.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-12-1242-vc6-an-append-at-the-search-index-and-a-null-declared-first.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-12-1256-vc6-a-pointer-null-at-its-declaration-keeps-an-argument-in-ebp.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-12-1259-vc10-keeps-times-180-over-pi-as-two-operations.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-12-1306-vc6-a-c0-only-float-test-is-the-other-arm-first.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-12-1309-a-bracketed-dotproduct-replaces-lone-call-brackets.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-12-1323-a-byte-clamp-as-one-conditional-per-arm.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-12-1323-a-failing-test-jumps-into-a-later-tests-retest.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-12-1323-a-reset-hoisted-out-of-its-if-moves-this-to-ebx.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-12-1323-normalised-scores-hide-which-global-is-read.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-12-1327-brackets-replace-a-sub-expression-local.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-12-1331-a-no-op-float-cast-is-redundant-brackets.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-12-1334-a-call-before-a-join-keeps-its-own-stack-adjust.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-12-1357-a-case-split-off-after-its-label-group.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-12-1358-an-inlined-same-file-callees-shape-sets-its-callers-code.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-12-1359-a-loop-that-counts-at-its-top.md` | [Loops](../decompiling.md#loops-loops) |
| `2026-11-12-1400-combinations-the-one-step-searches-miss.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-12-1408-a-static-initialiser-drops-zero-stores-its-standalone-constructor-keeps.md` | [Classes, vtables and exception handling](../decompiling.md#classes-vtables-and-exception-handling-classes) |
| `2026-11-12-1410-a-by-value-returns-default-in-the-switch.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-12-1411-class-static-const-floats-are-read-from-memory-wherever-defined.md` | [Globals and constants](../decompiling.md#globals-and-constants-data) |
| `2026-11-12-1413-a-cvector-blend-with-the-t-term-first.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-12-1414-a-data-tweak-read-once-into-a-local-sets-a-dot-products-term-order.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-12-1414-brackets-in-a-helpers-return-schedule-its-inlined-integer-loads.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-12-1419-a-never-taken-arm-left-out-puts-a-constant-in-a-register.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-12-1427-a-bound-decremented-alongside-its-count-is-a-decrement-after-the-inner-loop.md` | [Loops](../decompiling.md#loops-loops) |
| `2026-11-12-1427-a-constant-android-keeps-in-a-local-read-from-data-is-a-function-static.md` | [Globals and constants](../decompiling.md#globals-and-constants-data) |
| `2026-11-12-1427-an-increment-in-memory-is-the-last-statement-of-its-block.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-12-1438-a-later-locals-signedness-turns-an-earlier-loops-base-and-index.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-12-1444-a-workaround-for-a-count-flip-goes-once-the-function-stops-depending-on-the-count.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-12-1446-independent-store-order-decides-tail-merging-and-registers.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-12-1459-template-member-copies-come-out-class-by-class.md` | [Classes, vtables and exception handling](../decompiling.md#classes-vtables-and-exception-handling-classes) |
| `2026-11-12-1503-parentheses-round-one-factor-keep-it-loaded-first.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-12-1518-a-loop-step-written-before-the-call-in-each-continue.md` | [Loops](../decompiling.md#loops-loops) |
| `2026-11-12-1519-a-redundant-false-keeps-the-return-constant.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-12-1520-a-float-initialised-at-its-declaration-gets-a-memory-home.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-12-1520-a-returned-vector-is-copied-load-all-first-only-into-a-local-that-doesnt-escape.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-12-1520-a-width-local-vs-the-macro-written-out.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-12-1529-a-float-comparison-through-two-const-locals.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-12-1530-a-flag-tested-negated-first-is-threaded-into-each-case.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-12-1537-a-folded-initialiser-still-writes-its-constructor-copy.md` | [Classes, vtables and exception handling](../decompiling.md#classes-vtables-and-exception-handling-classes) |
| `2026-11-12-1538-memsets-hoisted-to-the-top-of-a-one-block-function.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-12-1539-a-yoda-null-test-keeps-an-inline-test-apart.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-12-1540-a-positive-test-separates-a-shared-constructor-call.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-12-1545-an-arm-laid-out-inside-a-later-loop-is-a-threaded-second-test.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-12-1546-a-function-local-static-is-loaded-ahead-of-a-store-through-this.md` | [Globals and constants](../decompiling.md#globals-and-constants-data) |
| `2026-11-12-1547-a-pointer-stored-first-is-one-the-next-statement-reads-back.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-12-1612-cl13-additionaloptioninput-add-order-is-not-a-period-4-count.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-12-1636-brackets-round-an-argument-place-a-calls-argument-pop.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-12-1811-brackets-round-a-member-through-two-pointers-load-it-first.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-12-1823-mov-eax-for-a-short-return-means-a-local.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-12-1824-a-retyped-function-or-static-renames-its-symbol.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-12-1904-a-register-swap-can-be-the-same-variables-doing-something-else.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-12-1943-one-or-test-keeps-a-shared-return-true.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-12-2022-vc6-an-explicit-compare-with-zero-is-the-inliners-one-node-more.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-12-2049-vc6-reassociates-a-signed-or-chain-and-keeps-an-unsigned-ones-order.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-12-2136-bare-ret-atexit-initialisers-keyed-at-od.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-12-2138-merged-cases-still-set-which-copy-a-third-case-keeps.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-12-2139-a-flag-checked-once-orders-the-two-returns.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-12-2140-a-mov-between-two-counters-means-the-shift-loop-has-its-own.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-12-2152-header-inline-definitions-count-more-than-declarations.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-12-2155-a-slot-one-byte-past-a-moved-function-starts-with-its-tail.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-12-2204-a-first-definer-filter-by-minimum-address-misses-copies.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-12-2204-loadstats-is-count-fragile-and-header-declarations-dont-always-spare-the-pads.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-12-2212-friend-declarations-count-in-the-symbol-buckets.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-12-2212-unconfirmed-bit-getters-can-be-negated.md` | [Classes, vtables and exception handling](../decompiling.md#classes-vtables-and-exception-handling-classes) |
| `2026-11-12-2212-yoda-strcmp-in-an-inline-keeps-the-int.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-12-2235-a-value-left-deep-on-the-x87-stack-is-a-named-local.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-12-2235-a-visible-callee-body-repacks-its-callers-stack.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-12-2235-an-early-return-after-a-call-orders-its-this-push.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-12-2252-an-inline-used-only-inside-another-inline-gets-a-copy-too.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-12-2252-the-first-game-object-has-locale-h-s-dummy-so-it-was-built-with-unsigned-char.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-12-2332-a-constructors-arguments-reference-y-before-x.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-12-2353-invented-inline-getters-cost-symbol-count-room.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-15-2241-an-empty-destructor-libgtasa-declares-is-a-ret-copy-but-its-declaration-counts.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-15-2254-an-inlined-getter-as-an-x87-operand-is-loaded-early-a-local-copy-of-it-folds-back.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-15-2259-a-dead-flag-block-flips-an-inlined-compares-call-order.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-15-2326-a-global-reloaded-after-each-inner-loop-is-a-local-copy-read-again-after-the-pressure.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-15-2350-a-dead-flag-block-renumbers-split-members-and-late-temps.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-16-0001-a-dead-flag-blocks-indexed-constant-store-keeps-a-loop-rolled.md` | [Loops](../decompiling.md#loops-loops) |
| `2026-11-16-0007-a-dead-block-in-an-unrolled-loop-moves-the-overflow-globals-pool-alone.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-16-0010-a-bracket-round-a-whole-quotient-puts-a-615-node-between-fidiv-and-fstp.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-16-0020-rank-drafts-hides-a-swapped-member-pair-and-brackets-count-late-temps.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-16-0035-a-dead-flag-block-keeps-a-masked-ints-dword-and-but-gives-it-a-memory-home.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-16-0048-a-dead-read-after-x-times-2-keeps-the-doubled-value-in-xs-register.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-16-0048-a-free-instruction-one-line-late-is-a-region-cut.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-16-0048-an-unset-local-can-only-join-the-newest-slot.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-16-0051-a-wrapped-statements-continuation-row-pins-its-brackets.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-16-0210-a-bracket-in-one-copy-stops-a-sunk-cross-jump-at-the-bracketed-instruction.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-16-0210-address-taken-locals-declared-early-turn-an-earlier-blocks-temporary-out-of-their-slots.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-16-0224-vc6-a-blends-normal-test-on-the-wrong-pointer-and-an-inline-index-swap-its-pointer-registers.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-16-0315-a-bool-test-the-originals-failed-path-skips-is-a-nested-if.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-16-0315-a-difference-subtracted-in-each-arm-of-a-select-is-stored-before-the-call.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-16-0315-in-an-eh-function-a-getter-passed-to-an-inline-constructor-keeps-a-temporary.md` | [Classes, vtables and exception handling](../decompiling.md#classes-vtables-and-exception-handling-classes) |
| `2026-11-16-0322-vc6-a-missing-scratch-turn-where-the-base-register-is-held-is-a-reload-of-that-base.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-16-0327-a-self-comparison-as-the-first-loop-test-leaves-one-top-test-without-a-frame-slot.md` | [Loops](../decompiling.md#loops-loops) |
| `2026-11-16-0328-a-dwarf-block-after-a-call-keeps-initialiser-temporaries-out-of-escaping-locals.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-16-0329-two-dropped-ranges-reload-order-follows-their-first-pass-range-ids.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-16-0339-a-declared-but-unused-androids-local-with-a-dwarf-location-and-a-counters-column.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-16-0343-a-local-whose-dwarf-location-lasts-one-instruction-holds-the-unscaled-value.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-16-0347-camera-cpps-pins-placed-by-moving-the-top-of-file-block-ahead-of-ghcm.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-16-0404-an-inlined-calls-arguments-stored-before-a-call-and-its-body-after.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-16-0405-a-tv-against-two-front-end-temps-needs-a-window-not-an-equality.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-16-0407-a-parameter-passed-twice-is-kept-in-a-register-across-struct-argument-copies.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-16-0428-a-compare-chain-in-case-order-is-an-if-else-chain-where-android-has-a-switch.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-16-0428-cl-13s-scheduler-memory-edges-follow-the-stored-type.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-16-0429-a-load-hoisted-above-a-test-and-a-constant-multiplied-in-each-arm-is-a-product-per-arm.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-16-0431-a-lerp-whose-operators-share-one-column-is-a-macro-whose-brackets-a-tag-stood-for.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-16-0431-the-local-whose-location-list-starts-after-a-values-last-instruction-is-the-one-assigned.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-16-0437-two-region-cuts-each-need-an-exact-node-count.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-16-0441-a-loop-step-on-the-fors-column-is-strength-reduction.md` | [Loops](../decompiling.md#loops-loops) |
| `2026-11-16-0455-a-value-read-again-keeps-a-sums-operand-out-of-its-register.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-16-0455-of-equal-use-walking-pointer-candidates-the-middle-numbered-one-survives.md` | [Loops](../decompiling.md#loops-loops) |
| `2026-11-16-0500-a-frame-off-everywhere-can-be-one-float-assigned-to-the-wrong-local.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-16-0501-a-nested-tests-false-branch-to-the-next-else-if-compare-is-an-and-in-the-else-if.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-16-0502-a-zero-stored-from-another-variables-register-follows-which-zero-is-defined-first.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-16-0519-a-float-locals-later-range-in-libgtasa-names-the-local-a-value-was-assigned-to.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-16-0530-a-dropped-range-of-a-register-plus-a-constant-is-worked-out-again-at-its-use.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-16-0530-a-missing-scratch-turn-can-be-a-dropped-local-the-dwarf-locates-at-a-call-argument.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-16-0531-a-clamp-with-no-line-of-its-own-is-a-macro-on-its-declarations-line.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-16-0531-vc6-per-arm-registers-mean-a-first-pass-drop.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-16-0536-a-goto-to-a-return-after-an-else-arms-block-lays-that-block-out-after-a-later-loop.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-16-0546-a-dwarf-local-reassigned-or-const-zero-stands-where-a-tag-invented-one.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-16-0546-a-lines-column-gaps-give-its-operand-order-and-the-brackets-its-slack-holds.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-16-0559-vc6-removes-code-free-references-before-it-counts-priorities.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-16-0607-a-function-level-local-the-dwarf-has-in-one-block-joins-another-blocks-slot-group.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-16-0627-vc6-a-float-sum-search-goes-line-by-line-in-issue-order-keeping-every-byte-class.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-16-0731-vc6-a-greedy-search-over-volatile-reads-finds-a-colouring-lever.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-16-0817-cl-13-a-probe-search-measures-how-many-priority-points-a-draft-is-short.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-16-0831-a-byte-test-of-a-mask-is-fused-before-the-narrowing-pass.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-16-0931-a-division-by-a-constant-is-the-same-multiply-but-not-the-same-numbering.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-16-0953-a-bracket-in-a-header-inlines-return-adds-a-scheduler-node-at-every-call.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-16-1008-an-element-pointer-loses-its-home-slot-when-reads-go-through-it.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-16-1022-a-library-section-can-start-inside-a-functions-csv-row.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-16-1042-a-columns-depth-is-settled-by-a-neighbouring-call-and-a-loads-line-by-where-the-global-is-read.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-16-1147-a-pointer-set-again-per-group-gives-the-groups-memory-edges.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-16-1152-a-shared-return-reached-by-several-webs-is-split-per-edge.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-16-1240-a-return-in-place-of-a-cases-break-gives-a-dropped-zero-a-piece-with-ebx.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-16-1247-androids-element-pointer-at-some-sites-moves-priorities-and-scheduler-edges.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-16-1251-a-constant-assignment-written-last-in-each-arm-can-cost-every-constant-its-register.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-16-1306-libjpeg-is-androids-configuration-built-with-the-games-flags.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-16-1307-renderware-s-libpng-converts-floats-with-int32fromreal.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-16-1314-a-dwarf-reference-local-the-text-lacks-can-replace-a-pad-and-getters-after-the-sensitive-point-are-free.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-16-1358-a-dwarf-inlined-operator-on-the-declaration-line-replaces-direct-member-reads.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-16-1400-how-a-fixed-arrays-element-pointer-shows-which-sites-went-through-it.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-16-1418-a-slot-a-variable-uses-only-at-its-last-statements-is-a-second-variable.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-16-1444-an-out-of-line-cvector-operator-call-shows-this-binarys-overload.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-16-1447-vc6-a-pointer-argument-loaded-before-the-others-was-a-local-of-its-own.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-16-1452-vc6-folds-a-loop-guard-an-earlier-test-decides.md` | [Loops](../decompiling.md#loops-loops) |
| `2026-11-16-1453-a-librarys-small-sections-match-in-dozens-of-places.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-16-1453-vc6-read-a-colouring-draft-with-registers-and-slots-masked-first.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-16-1459-library-sections-with-the-same-masked-bytes-are-told-apart-by-what-they-refer-to.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-16-1512-a-masked-cmp-operand-order-is-the-sources-operand-order.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-16-1521-an-early-failure-turned-into-an-else-moves-its-scratch-turn-to-the-end-of-the-block.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-16-1521-vc6-walks-an-or-tests-then-block-after-the-code-that-follows.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-16-1536-two-constants-reload-order-is-the-parity-of-pieces-popped-between-them.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-16-1537-a-byte-tests-register-follows-a-store-hoisted-from-both-arms.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-16-1631-a-test-the-scheduler-hoists-above-a-store-blocks-the-cross-jump.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-16-1734-a-brackets-615-between-two-fmuls-loses-to-a-load-move-the-bracket-in-the-region.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-16-1844-r80c-shared-frame-slots-show-scopes.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-16-2006-an-inlined-parameter-is-a-variable-for-copy-propagation.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-16-2024-a-function-scope-locals-loads-wait-for-pointer-stores-a-block-scope-ones-dont.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-16-2026-a-byte-cast-on-a-masked-compare-narrows-the-and-in-vc6.md` | [Globals and constants](../decompiling.md#globals-and-constants-data) |
| `2026-11-16-2052-vc6-a-value-kept-across-a-byte-store-is-a-local-and-a-constant-set-after-a-loop-guard-is-strength-reduced.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-16-2129-logging-cl-on-windows-stops-at-the-read-only-c2-dll.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-16-2129-statement-ahead-of-abs-blocks.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-16-2131-an-early-continue-in-place-of-a-nested-loop-body-puts-the-next-loops-blocks-back.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-16-2153-vc6-carries-a-constant-stored-to-a-field-into-a-later-compound-assignment-across-a-branch.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-16-2158-a-local-tables-terminator-left-to-the-zero-fill-keeps-the-loops-first-null-test.md` | [Loops](../decompiling.md#loops-loops) |
| `2026-11-16-2205-vc6-the-order-of-plain-bitfield-copies-colours-the-whole-prologue.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-16-2217-a-signed-char-masked-unsigned-keeps-its-movsx-and-a-ternary-bit-test-ands-al.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-16-2227-vc6-shared-frame-slots-give-each-locals-scope-and-identity.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-16-2239-a-dwarf-function-level-local-in-our-block-is-usually-an-early-return-the-rows-columns-show-it.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-16-2248-a-header-inlines-kept-copy-and-another-units-inlined-body-disagree.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-16-2305-a-for-loops-entry-test-numbers-its-compare-ahead-of-the-body.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-16-2311-two-inlines-columns-side-by-side-show-a-bracket.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-16-2320-vc6-a-piece-over-calls-needs-more-uses-than-loads.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-16-2330-vc6-a-named-local-structs-count-is-a-register-candidate-an-array-elements-is-not.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-16-2352-a-new-block-renumbers-a-functions-static-locals-and-only-the-full-link-sees-it.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-16-2357-vc6-adds-to-memory-when-no-register-is-free.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-17-0010-a-guarded-do-while-frees-early-temporaries-for-a-variable-trip-loop.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-17-0010-a-later-part-addressed-through-another-base-register-was-written-through-the-other-expression.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-17-0010-vc6-a-loop-bound-loses-its-register-to-a-cse-temp.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-17-0013-vc6-a-split-pieces-priority-counts-the-ranges-in-its-block-at-the-split.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-17-0031-isthrowweapon-matches-but-weaponinfo-h-has-no-room-for-it.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-17-0038-a-constant-first-compare-keeps-a-masked-load-dword-wide.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-17-0040-vc6-a-busy-local-in-a-quiet-locals-slot-is-several-block-locals.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-17-0050-a-dropped-zero-is-cut-where-another-range-holds-a-callee-saved-register.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-17-0054-an-and-with-a-constant-range-adds-exactly-one-range-to-one-block.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-17-0130-vc6-split-pieces-start-at-uses-and-one-threaded-failure-edge-can-move-them.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-17-0148-5f8180s-window-is-six-wide-with-the-dwarfs-local-order.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-17-0149-vc6-a-folded-first-use-ahead-of-a-temps-lea-dates-its-rematerialisation.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-17-0215-a-loop-bound-written-constant-first-renumbers-temporaries-with-no-code.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-17-0230-vc6-a-held-base-register-is-the-locals-own-piece-not-a-deleted-reload.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-17-0300-arrestcamone-follows-thecamera-which-ties-camera-h-to-the-other-units-windows.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-17-0343-pad-h-inlines-libgtasa-has-flip-519810-in-every-form-tried.md` | [Classes, vtables and exception handling](../decompiling.md#classes-vtables-and-exception-handling-classes) |
| `2026-11-17-0400-vc6-a-local-with-the-most-references-first-takes-the-bottom-slot-so-a-shared-slot-can-be-two-variables.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-17-0405-vc6-an-identical-arms-select-tested-again-right-after-is-free-and-moves-the-colouring.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-17-0421-a-case-arm-written-twice-adds-frame-references-the-cross-jumper-removes.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-17-0421-a-pick-charges-ebx-for-byte-ranges-live-across-calls.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-17-0445-vc6-a-group-boundary-kill-for-a-jcc-edge-lands-on-its-fall-through.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-17-0516-a-strength-reduced-index-against-an-array-load-turns-on-the-arrays-pointer-mod-4.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-17-0517-a-vector-initialised-from-anothers-fields-adds-frame-references-to-the-source.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-17-0609-a-renderware-files-rcsid-places-its-constant-statics.md` | [Globals and constants](../decompiling.md#globals-and-constants-data) |
| `2026-11-17-0609-vc6-copy-the-test-and-share-the-body-through-a-label.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-17-0652-a-call-in-one-arm-cuts-a-struct-fields-piece-and-a-copy-per-arm-restores-it.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-17-0655-where-a-found-result-is-copied-in-a-search-loop-decides-the-loops-registers.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-17-0732-vc6-else-if-arms-each-get-a-group-of-their-own.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-17-0800-cl13-a-callee-compiled-in-the-same-file-lets-loads-pass-stores-to-a-local-passed-to-it.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-17-0919-vc6-pointers-to-a-loops-array-elements-move-the-arrays-base-out-of-its-register.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-17-0932-a-cse-copy-of-a-value-as-its-own-piece-can-hand-back-a-range-that-still-has-a-register.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-17-1009-pad-h-inlines-cost-10-and-camera-cpps-top-includes-and-androids-train-h-pay-for-them.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-17-1131-walking-pointers-stay-apart-only-when-stepped-by-hand-in-other-blocks-or-apart.md` | [Loops](../decompiling.md#loops-loops) |
| `2026-11-17-1147-a-cse-address-temps-first-piece-follows-the-light-path-to-its-next-use.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-17-1200-cl13-a-region-kill-block-cant-grow-past-a-successor-an-earlier-region-holds.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-17-1220-busted-in-arrestcamone-must-go-ahead-of-every-constant-or-right-after-thecamera.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-17-1230-vc6-a-dead-initialiser-numbers-a-copy-first-for-a-products-operand-order.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-17-1230-vc6-an-explicit-goto-to-the-join-decides-which-arm-cross-jumping-keeps.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-17-1230-vc6-one-call-after-two-arms-that-set-its-argument-is-copied-into-both.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-17-1235-a-field-range-dropped-alone-is-cut-at-the-later-arm-of-an-if-else-that-sets-it.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-17-1246-vc6-a-dropped-range-keeps-a-register-in-one-else-if-arm-per-join.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-17-1249-cl-13-group-region-kills-follow-a-register-left-unused-across-the-region.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-17-1325-vc6-else-if-arms-store-to-the-home-even-without-the-grouping.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-17-1401-a-counter-stepped-in-two-blocks-keeps-its-walking-pointers-apart.md` | [Loops](../decompiling.md#loops-loops) |
| `2026-11-17-1405-the-walking-pointer-pair-flag-is-the-latch-copys-last-use-mark.md` | [Loops](../decompiling.md#loops-loops) |
| `2026-11-17-1500-walking-pointers-are-marked-by-the-liveness-before-the-second-pairing.md` | [Loops](../decompiling.md#loops-loops) |
| `2026-11-17-1642-early-returns-as-a-fall-through-to-a-folded-test.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-17-1818-spellings-with-the-same-cfg-give-the-same-order-at-order-regs.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-17-1850-nothing-after-order-regs-makes-a-block-reachable-from-a-jump-that-couldnt-reach-it.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-17-2036-vc10-moves-the-same-chain-so-a-layout-difference-both-compilers-share-is-the-sources.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-17-2125-the-loop-pass-runs-again-after-the-optimisers-folding-and-before-register-allocation.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-17-2129-a-flag-cleared-and-tested-again-threads-its-edges-into-a-far-joins-first-predecessor.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-17-2202-the-loop-pass-keeps-only-blocks-that-reach-the-latch-so-a-block-that-only-leaves-is-never-kept-inside.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-17-2204-a-shared-inline-values-two-stores-follow-the-first-sorts-call-order.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-17-2321-a-found-result-copied-on-every-pass-is-one-variable-kept-after-the-break.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-17-2321-a-parameter-slot-the-original-reads-names-the-variable-even-where-an-equality-test-makes-two-equal.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-17-2337-a-uint16-local-tested-to-pick-between-equal-values-keeps-a-dead-store-with-no-flag.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-17-2352-a-dead-retest-dies-after-order-regs-only-if-the-early-folds-miss-it-and-its-code-repeats-the-test-before-the-jump.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-18-0024-two-computed-factors-of-one-size-are-ordered-by-hash-and-a-bracket-wins-on-size.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-18-0030-vc10-lays-blocks-in-a-target-first-reverse-postorder-and-pulls-each-fall-through-behind-its-block.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-18-0040-a-getter-pointer-below-the-eh-constants-prio-takes-ecx-and-copies-its-load.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-18-0103-steam-inlines-a-callee-vc10-wont-from-our-source.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-18-0108-an-edge-into-a-loop-alive-at-107355ee-changes-the-loops-code-and-one-added-later-cant-move-a-block.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-18-0201-a-loop-the-loop-pass-leaves-alone-needs-a-try-and-a-jump-after-the-width-arm-before-the-late-pass-gives-the-original-layout.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-18-0203-a-zero-in-the-then-arm-of-a-null-test-on-a-variable-is-stored-from-its-register.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-18-0230-between-register-allocation-and-the-late-pass-only-edge-blocks-and-tail-calls-make-a-jump-and-a-dead-jump-is-deleted.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-18-0245-an-address-first-select-also-raises-the-ranges-that-live-through-it.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-18-0435-an-sdk-objects-function-order-shows-the-files-definition-order.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-18-0524-a-function-with-no-symbol-constants-ignores-the-files-declarations.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-18-0623-an-else-arm-laid-inside-a-later-loop-comes-from-an-earlier-edge-to-the-join.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-18-0740-steam-tells-a-plain-getter-from-an-address-first-pointer.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-18-0835-vc10-copies-a-getters-load-into-both-arms-at-the-end-of-an-else.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-18-0835-vc6-one-flag-test-gives-a-memory-compare-or-a-load-by-register.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-18-0903-cl-13s-priorities-can-be-forced-and-counted-block-by-block.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-18-0940-vc6s-drops-and-priorities-can-be-logged-and-forced.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-18-1027-cl-13s-block-weight-counts-constants-and-memory-locals.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-18-1027-vc6s-zero-weighs-only-where-it-is-stored-to-memory.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-18-1327-vc6s-drop-path-and-split-kills-can-be-forced.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-18-1436-vc6-an-inlined-switch-is-numbered-by-the-back-end.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-18-1531-a-locals-loads-wait-for-stores-through-a-pointer-declared-in-its-scope-or-an-inner-one.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-18-1657-vc6-offset-selection.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-18-1722-a-later-use-makes-a-null-tested-parameter-a-variable-for-the-zero-register.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-18-1756-two-null-tests-merged-after-colouring-and-the-zero-register-comes-with-the-triangle.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-18-1827-a-struct-local-is-a-range-only-when-read-by-an-integer-copy.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-18-1922-identical-arms-survive-to-colouring-and-merge-after-it.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-18-1936-a-plain-local-goes-below-two-locals-an-asm-block-stores-to.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-18-2000-weather-public-events-and-private-sound-tags.md` | [What the code does](../decompiling.md#what-the-code-does-game) |
| `2026-11-18-2050-vc6-2weights-through-the-general-blends-macros-is-integer-exact-and-off-only-in-float-order.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-18-2051-water-cannon-audio-channel-enum.md` | [What the code does](../decompiling.md#what-the-code-does-game) |
| `2026-11-18-2116-a-case-written-last-can-still-be-laid-out-with-its-jump-tables-group.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-18-2130-a-push-of-a-pointer-or-zero-before-one-call-is-two-call-sites.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-18-2132-vc6-general-skin-blends-normal-y-and-z-lines-need-the-normals-operand-first-and-no-natural-text-gives-it.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-18-2151-a-bracket-in-a-shared-inline-picks-which-of-two-units-matches.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-18-2151-an-index-variable-stepped-per-vertex-gives-the-same-edges-as-a-pointer-set-again.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-18-2234-pad-h-takes-one-declaration-not-two-ghcm-at-3-flips-helichasecam.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-19-0610-a-global-made-file-static-keys-its-initialiser-by-its-c-name.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-19-0610-a-real-row-right-after-a-files-named-constants-can-be-the-next-one.md` | [Globals and constants](../decompiling.md#globals-and-constants-data) |
| `2026-11-19-0611-a-tagged-pad-can-be-retuned-to-let-a-backed-form-in.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-19-0611-among-r15c-variants-with-libgtasas-code-the-location-lists-pick-the-access-path.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-19-0611-libgtasas-declaration-lines-place-a-renderware-files-statics-and-vc6s-numbers-follow.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-19-0612-token-alignment-with-androids-file-gives-false-names-at-small-values-and-across-switches.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-19-1136-count-fragile-functions-follow-a-units-total-new-symbols-mod-64.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-19-1233-a-change-that-removes-an-inlines-last-use-in-a-file-drops-its-out-of-line-copy-even-where-it-was-inlined.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-19-1233-a-files-enum-or-static-table-moved-into-the-function-the-dwarf-puts-it-in-keeps-cl-13s-bytes.md` | [Globals and constants](../decompiling.md#globals-and-constants-data) |
| `2026-11-19-1233-a-one-column-call-statement-row-can-hold-an-assignment-inside-an-argument.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-19-1233-a-pads-new-count-after-a-form-change-can-be-past-the-range-swept-before.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-19-1233-a-ret-row-at-the-closing-brace-is-a-return-per-path-a-return-var-has-a-row-of-its-own.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-19-1233-a-switch-whose-returns-are-one-return-psubtask-needs-a-default-to-keep-cls-compare-tree.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-19-1233-a-test-with-no-not-column-in-libgtasas-row-is-x-equals-false.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-19-1233-an-if-at-the-previous-tests-column-two-lines-after-its-brace-is-else-alone-on-a-line.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-19-1233-androids-whole-function-text-changes-the-bytes-where-a-narrow-change-toward-the-rows-keeps-them.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-19-1233-clang-puts-every-token-of-a-nested-macro-at-the-outermost-expansions-column.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-19-1233-clangs-column-for-a-bare-or-is-the-or-and-each-not-equal-zero-moves-it.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-19-1233-two-products-a-fixed-distance-apart-on-one-row-and-more-on-the-next-are-wrapped-call-arguments.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-19-1828-a-header-only-some-fragile-units-read-pays-them-apart-and-a-unit-can-follow-only-what-precedes-one-include.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-19-1947-the-count-is-c1xxs-symbol-serial-a-pch-keeps-it-and-androids-headers-cant-give-the-originals.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-19-2241-vc6s-bss-is-its-name-buckets-then-the-initialised-ones-in-definition-order.md` | [Globals and constants](../decompiling.md#globals-and-constants-data) |
| `2026-11-19-2311-a-column-that-stays-put-whatever-the-blocks-depth-is-the-lines-own-mixed-whitespace.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-19-2311-a-const-value-on-a-local-assigned-in-switch-arms-can-still-be-assign-and-break-through-a-jump-table.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-19-2311-a-count-payment-is-a-declaration-libgtasas-dwarf-has-and-no-libgtasa-unit-defines.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-19-2311-a-dwarf-local-with-no-location-though-its-value-is-plain-was-folded-into-a-later-use.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-19-2311-a-family-the-dwarf-seems-not-to-name-can-be-a-class-scope-anonymous-enum.md` | [Globals and constants](../decompiling.md#globals-and-constants-data) |
| `2026-11-19-2311-a-macros-cast-is-one-symbol-from-its-site-on-so-it-reaches-only-the-fragile-functions-after-it.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-19-2311-a-pointer-member-call-at-the-statements-column-is-a-macro-at-the-methods-column-a-plain-call.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-19-2311-a-region-a-tab-deeper-than-androids-text-is-one-wrapping-block-not-a-code-less-level.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-19-2311-an-inlined-calls-parameter-locations-give-the-argument-order-by-their-kinds.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-19-2311-cl-folds-a-float-constant-expression-passed-to-cos-in-double-a-float-local-rounds-it.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-19-2311-invented-locals-against-the-dwarf-half-go-renames-are-free-and-a-scalars-scope-is-free-where-a-cvectors-isnt.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-19-2311-libgtasas-inlined-call-records-name-the-helper-the-original-called-and-none-for-an-accessor-is-a-direct-read.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-19-2311-merged-identical-copies-drop-their-blocks-locals-so-a-block-scoped-dwarf-local-rules-out-a-duplicated-path.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-19-2311-the-splice-test-compiles-one-candidate-at-a-time-in-androids-file-and-reads-code-rows-and-dwarf.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-20-0038-a-count-fragile-function-changes-only-when-its-unused-temporaries-release-order-does.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-20-0038-parameter-names-cost-no-symbols-and-what-a-function-bodys-statements-cost.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-20-0044-what-a-pads-unused-local-costs-and-which-zero-code-constructs-cost-the-same.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-20-0045-a-pads-matching-counts-say-whether-it-is-a-residue-a-threshold-or-a-window.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-20-0048-a-dead-store-in-a-location-list-is-a-symbol-cl-counts.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-20-0048-a-dot-products-argument-order-only-matters-when-both-arguments-keep-a-reference-temporary.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-20-0048-a-products-member-load-columns-give-its-operand-order.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-20-0136-a-location-list-of-constants-after-an-if-is-an-update-not-a-fresh-store.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-20-0136-a-switch-with-four-or-more-targets-takes-a-direct-or-byte-indexed-table-by-its-span.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-20-0136-an-and-not-return-gets-sete-only-when-the-second-tests-false-is-its-own-return.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-20-0136-two-if-rows-at-one-column-and-a-ret-at-the-brace-are-returning-ifs.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-20-0138-an-inlined-callees-loops-and-tests-dont-count-toward-its-callers-block-frequencies.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-20-0138-cl13-scores-no-callee-over-about-450-and-the-inline-keyword-changes-nothing-at-o2.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-20-0230-a-numbering-probe-works-on-its-own-functions-c2-numbers-so-nothing-outside-the-function-can-stand-in.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-20-0248-a-pointer-aliases-an-address-taken-local-only-when-it-got-its-value-inside-the-locals-scope.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-20-0248-address-taken-locals-share-a-slot-only-across-sibling-scopes-and-an-aggregate-assigned-costs-one-temporary.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-20-0248-two-equal-spill-temporaries-swap-slots-when-a-product-of-two-equal-factors-commutes-on-their-numbers-mod-4.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-20-0306-a-constant-range-that-starts-after-the-declarations-with-a-line-0-row-is-a-statement-not-initialisers.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-20-0306-a-count-fragile-unit-with-no-room-is-paid-by-going-round-to-64-and-camera-follows-the-sum-after-camera-h.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-20-0306-a-dwarf-crgba-local-where-pc-stores-the-four-bytes-stays-tagged-as-pcs-crgba-constructor-is-out-of-line.md` | [Classes, vtables and exception handling](../decompiling.md#classes-vtables-and-exception-handling-classes) |
| `2026-11-20-0306-a-loop-top-row-repeated-at-each-pass-is-a-while-on-a-flag-set-first-not-a-do-while.md` | [Loops](../decompiling.md#loops-loops) |
| `2026-11-20-0306-a-prelude-shim-can-reach-only-our-body-our-file-or-one-function-and-our-definition-header-can-be-rewritten.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-20-0306-an-unused-bool-the-dwarf-gives-const-1-was-declared-without-an-initialiser.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-20-0306-pcs-8-bit-text-and-rwrgba-brace-inits-compile-in-androids-files-through-templates-a-body-only-struct-and-a-sed-ed-symlink-tree.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-20-0330-vc6-only-volatile-keeps-a-read-from-folding-and-no-sdk-text-reads-a-plain-value-through-it.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-20-0345-vc6-node-costs-of-the-sdks-release-macros-and-which-levers-they-can-stand-for.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-20-0415-a-loop-step-at-the-keywords-column-is-two-body-steps-merged-not-a-header-increment.md` | [Loops](../decompiling.md#loops-loops) |
| `2026-11-20-0421-a-real-precompiled-header-frees-header-touched-bss-but-no-header-list-lands-as-the-tree-is.md` | [Globals and constants](../decompiling.md#globals-and-constants-data) |
| `2026-11-20-0709-a-dwarf-local-whose-declaration-line-has-no-row-and-no-inlined-call-was-declared-then-assigned-later.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-20-0710-an-inlined-calls-call-line-places-an-assignment-and-locals-on-one-declaration-line-are-one-declaration.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-20-0710-inlined-this-temporaries-move-cl-13s-bytes-by-their-count-not-their-place.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-20-0711-a-for-whose-counter-step-is-a-statement-at-the-bodys-end-in-libgtasa-was-a-while-and-cl-takes-it.md` | [Loops](../decompiling.md#loops-loops) |
| `2026-11-20-0711-a-frameless-leaf-functions-ret-often-has-no-epilogue-row-of-its-own.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-20-0711-clang-merges-per-arm-readnone-maths-calls-into-one-on-the-first-arms-line.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-20-0711-r15c-gives-a-for-init-declaration-its-own-lexical-block-so-a-function-level-loop-variable-was-declared-before-the-loop.md` | [Loops](../decompiling.md#loops-loops) |
| `2026-11-20-0711-the-epilogue-row-doesnt-count-returns-for-an-aggregate-returned-by-value.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-20-0714-cl-13-gives-the-same-bytes-for-a-returned-comparison-and-if-return-true-false.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-20-0715-a-no-location-dwarf-variable-listed-before-the-parameters-is-a-function-local-static-whose-scope-the-dwarf-cant-show.md` | [Globals and constants](../decompiling.md#globals-and-constants-data) |
| `2026-11-20-0716-what-a-dwarf-function-local-static-costs-under-cl-13.md` | [Globals and constants](../decompiling.md#globals-and-constants-data) |
| `2026-11-20-0717-a-same-bytes-build-doesnt-test-function-local-statics-order-and-the-originals-isnt-declaration-order.md` | [Globals and constants](../decompiling.md#globals-and-constants-data) |
| `2026-11-20-0717-an-empty-location-list-backs-a-declaration-but-contradicts-a-store-androids-text-adds.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-20-0717-one-splice-compile-serves-all-four-dwarf-sweeps-and-a-re-sweep-keys-its-deltas-on-libgtasas-lines.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-20-0735-under-the-real-precompiled-header-updatecarai-has-no-window-and-requesttxd-inlines.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-20-0833-a-commute-rank-adds-a-called-functions-symbol-number-so-a-sqrt-distance-follows-the-callees-declaration.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-20-1028-a-result-locals-initialiser-holds-its-register-on-every-path-that-reaches-the-return-without-reassigning-it.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-20-1028-a-returned-selects-base-constant-is-the-value-written-second.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-20-1028-an-address-taken-locals-initialiser-stays-on-its-side-of-a-call.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-20-1028-any-return-inside-a-switch-makes-the-earliest-identical-break-tail-the-kept-copy.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-20-1048-a-bare-block-after-an-early-returning-if-was-the-ifs-else.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-20-1048-a-brace-epilogue-right-after-a-block-scope-destructor-marks-the-scope-end-not-a-return-count.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-20-1048-a-dwarf-local-with-a-location-means-not-every-arm-returns-even-under-a-brace-epilogue.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-20-1048-a-merged-selects-row-follows-the-tests-orientation-and-cl-can-choose-the-orientation.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-20-1048-a-tail-call-on-line-0-is-two-calls-merged-and-x-equals-call-return-x-keeps-the-epilogue-on-the-return-row.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-20-1049-a-rowless-declaration-line-isnt-evidence-alone-a-calls-bl-row-on-a-later-line-is.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-20-1049-an-assignment-inside-a-condition-shows-as-the-call-line-and-the-compare-row-on-one-line.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-20-1050-a-loop-variable-in-a-block-declared-before-the-header-was-declared-in-the-enclosing-block-and-scalar-scope-moves-are-free.md` | [Loops](../decompiling.md#loops-loops) |
| `2026-11-20-1050-a-rename-is-byte-neutral-unless-the-new-name-shadows-a-member-or-global-the-body-uses.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-20-1050-clangs-dwarf-names-only-the-c2-d2-constructor-so-a-c1-d1-lookup-finds-no-subprogram.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-20-1050-header-inlines-compare-through-a-vfs-overlay-of-androids-header-and-a-body-scoped-char-macro-keeps-8-bit-texts-columns.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-20-1051-function-local-statics-addresses-run-in-reverse-order-of-their-first-reference-in-pcs-code.md` | [Globals and constants](../decompiling.md#globals-and-constants-data) |
| `2026-11-20-1052-a-logical-operator-starting-a-continuation-line-takes-the-short-circuit-branchs-row-so-the-line-break-shows.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-20-1052-a-switchs-compare-chain-takes-the-switch-statements-column-an-if-chains-the-conditions.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-20-1052-cl-picks-between-row-fitting-forms-by-a-float-tests-sense-jp-or-je-after-test-ah-41h.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-20-1052-re-measure-a-blocked-payments-cost-on-current-main-before-paying-it.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-20-1109-a-pad-that-a-top-of-file-shift-doesnt-move-is-function-local-only-a-real-calls-symbol-number-follows-the-includes.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-20-1313-an-unused-local-moves-a-later-functions-bytes-through-a-key-its-file-declares-after-it.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-20-1313-unused-cvectors-number-a-functions-reference-temporaries-two-later-each.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-20-1317-reordering-declarations-within-a-header-without-changing-the-count-moved-no-fragile-function-under-the-real-precompiled-header.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-20-1317-under-the-real-precompiled-header-camera-cpp-is-the-binding-count-fragile-unit-and-a-header-move-it-reads-costs-about-57.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-20-1318-a-parameter-that-shadows-a-member-is-written-this-arrow-member-and-the-equals-column-tells-the-spellings-apart.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-20-1318-r15c-drops-the-location-of-a-vector-copy-it-splits-into-registers-so-the-floats-location-lists-decide.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-20-1318-under-r15c-a-locals-stack-slot-follows-its-declaration-so-a-name-swap-needs-the-declarations-swapped-too.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-20-1321-a-row-on-an-unused-locals-declaration-line-fixes-the-declarators-length-and-backs-an-initialiser-call.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-20-1321-unused-plain-locals-are-byte-neutral-except-in-camera-cpp-where-a-declaration-moves-other-functions.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-20-1322-a-redefinition-error-in-a-splice-is-a-wrong-overload-pick-not-a-name-clash.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-20-1322-androids-sarray-takes-pcs-std-vector-calls-through-an-overlay-copy-whose-additions-sit-on-an-existing-line.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-20-1324-a-break-that-adds-a-tail-copy-re-pairs-other-paths-cross-jumps.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-20-1324-an-initialisers-position-isnt-free-across-a-loop.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-20-1324-if-x-return-true-return-false-in-a-switch-case-is-a-select-under-cl-even-where-another-case-returns-true.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-20-1326-a-cl-needs-pcs-order-measured-against-androids-whole-text-can-be-wrong-for-one-swap.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-20-1326-a-dwarf-name-paired-by-use-can-hold-the-negation-of-pcs-variable.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-20-1326-a-one-entry-location-list-picks-between-if-else-init-then-if-and-assign-in-test-forms-with-the-same-rows.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-20-1342-under-the-precompiled-header-zero-initialised-globals-follow-the-plain-ones-in-definition-order.md` | [Globals and constants](../decompiling.md#globals-and-constants-data) |
| `2026-11-20-1513-the-bss-starts-at-8e3ee0-inside-the-data-sections-file-bytes.md` | [Globals and constants](../decompiling.md#globals-and-constants-data) |
| `2026-11-20-1524-a-declaration-row-at-the-initialisers-first-column-holding-a-globals-load-is-a-macro-initialiser.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-20-1524-a-rowless-load-of-a-globals-address-sits-on-its-first-uses-row.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-20-1524-an-equals-k-entry-at-a-locals-start-tells-t-r-equals-k-from-a-default-arms-r-equals-k.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-20-1525-after-a-failed-build-copy-the-compact-exe-over-build-gta-sa-original-exe-before-trusting-try-func.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-20-1525-an-unused-locals-scope-is-the-lexical-block-whose-address-range-holds-its-lines-rows.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-20-1526-cl-keeps-the-source-order-of-same-value-tests-chained-assignments-constant-stores-and-an-x87-copys-store.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-20-1526-most-line-diff-hunks-are-shared-mobile-or-pairing-noise-and-no-large-row-backed-class-is-left.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-20-1528-a-default-arms-place-an-else-continue-an-else-if-and-a-statement-only-feeding-call-arguments-move-free-under-cl.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-20-1528-a-one-case-switch-that-returns-is-if-x-ne-k-return-b-return-a-under-cl.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-20-1528-cl-keeps-the-block-order-of-if-x-return-a-else-and-changes-it-for-the-inverted-form.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-20-1528-equals-true-on-a-bool-calls-result-costs-3-bytes-under-cl.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-20-1529-r15c-puts-an-inlined-calls-call-line-where-the-call-starts-and-a-merged-ldrd-on-the-second-arguments-line.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-20-1530-libgtasas-jump-table-for-a-small-switch-is-a-compare-chain-on-pc-that-cl-wont-give-from-a-switch.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-20-1530-pcs-cpad-getpad-is-out-of-line-so-libgtasas-inlined-getpad-0-accessor-costs-the-call.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-20-1531-an-ifs-last-test-takes-the-row-of-the-conditions-start-which-tells-one-multi-line-if-from-nested-ifs.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-20-1531-cl-drops-a-null-test-on-a-pointer-already-dereferenced-or-returned-on-so-libgtasas-extra-guards-are-free.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-20-1531-locals-one-dwarf-block-below-a-tested-pointer-or-a-const-locals-location-entries-show-an-if-block.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-20-1535-a-global-after-a-files-function-statics-is-the-next-files.md` | [Globals and constants](../decompiling.md#globals-and-constants-data) |
| `2026-11-20-1704-a-stores-place-is-where-its-location-lists-range-starts-so-a-range-starting-at-a-tests-row-puts-it-before-the-test.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-20-1705-a-null-tests-spelling-shows-in-where-the-pointers-load-sits-on-the-if-line.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-20-1706-a-file-scope-global-moved-into-its-function-as-a-static-keeps-cl-13s-bytes-but-needs-its-own-data-row.md` | [Globals and constants](../decompiling.md#globals-and-constants-data) |
| `2026-11-20-1706-a-function-local-statics-declaration-line-places-it-and-one-after-a-tests-row-is-inside-that-tests-block.md` | [Globals and constants](../decompiling.md#globals-and-constants-data) |
| `2026-11-20-1707-a-two-valued-static-libgtasa-keeps-in-data-with-its-value-has-a-non-constant-store.md` | [Globals and constants](../decompiling.md#globals-and-constants-data) |
| `2026-11-20-1708-the-same-condition-columns-in-a-sister-function-mean-the-same-text-so-read-the-sisters-spelling.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-20-1708-two-arms-that-inline-the-same-callee-are-ordered-by-the-inlined-records-call-lines.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-20-1708-with-two-equal-length-names-a-compares-column-tells-its-operand-and-its-constant-tells-the-name-not-the-compare-order.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-20-1709-a-pointer-declared-at-the-dwarfs-later-line-instead-of-the-top-took-another-frame-slot-in-findweaponlockontarget.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-20-1709-cl-13-left-addthisones-stepmatrix-member-stores-free-to-take-libgtasas-row-order.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-20-1710-insertnumberinstrings-length-loop-is-a-while-with-the-count-first-which-cl-matches-as-it-did-the-for.md` | [Loops](../decompiling.md#loops-loops) |
| `2026-11-20-1710-libgtasa-spells-63-headers-in-another-case-and-line-diffs-two-exact-name-compares-miss-them.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-20-1711-a-dwarf-pointer-local-is-ruled-out-where-pc-reloads-the-member-at-every-use-after-calls.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-20-1712-a-no-code-locals-dwarf-block-starting-at-the-next-tests-first-instruction-is-the-enclosing-ifs-body.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-20-1814-an-extern-then-a-later-definition-orders-bss-by-the-definition-and-a-constructed-one-costs-numbers.md` | [Globals and constants](../decompiling.md#globals-and-constants-data) |
| `2026-11-20-1846-which-local-a-merged-switch-case-used-is-in-the-location-list-ranges-not-dwcmps-shapes.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-20-2131-a-forced-helper-written-out-moves-every-dollar-t-by-its-named-locals.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-20-2142-a-files-data-is-in-the-dwarfs-declaration-line-order-and-folded-constructors-come-last.md` | [Globals and constants](../decompiling.md#globals-and-constants-data) |
| `2026-11-20-2142-process-dw-birdycam-follows-its-own-statics-numbers.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-20-2153-camera-cpps-count-window-follows-its-own-bss-placement-so-a-free-header-fit-can-vanish-within-the-hour.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-20-2154-a-for-init-counter-gets-its-own-block-even-when-the-loop-is-the-whole-body-and-the-dwarf-dump-finds-the-loops-line-diff-cant-map.md` | [Loops](../decompiling.md#loops-loops) |
| `2026-11-20-2155-r15c-keeps-androids-nested-blocks-so-a-dwarf-function-scope-local-with-depth-1-rows-is-a-flat-early-return.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-20-2158-a-while-headers-columns-fix-the-loop-form-even-under-a-strength-reduced-stride-and-the-step-search-runs-to-the-loops-next-statement.md` | [Loops](../decompiling.md#loops-loops) |
| `2026-11-20-2158-two-loop-counters-location-lists-say-which-loop-each-one-drives.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-20-2200-inlined-call-lines-fix-a-conditions-line-grouping-even-when-llvm-reorders-the-tests.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-20-2202-after-a-wave-of-merges-a-re-sweep-mostly-finds-what-earlier-fixes-left-behind-and-rsws-delta-missed-csweeps-dead-stores.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-20-2324-cl13s-inline-cap-is-an-immediate-450-in-c2-and-only-forceinline-skips-it.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-20-2330-a-c-common-is-placed-by-a-row-that-reserves-its-room-in-the-script.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-20-2353-a-member-loads-column-shows-which-pointer-it-was-read-through.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-20-2353-an-unused-local-pad-moves-one-temporarys-c2-number-across-a-rank-wrap.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-21-0004-a-member-read-through-a-pointer-is-always-multiplied-after-a-float-variable-unless-it-is-a-paren.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-21-0004-a-redundant-float-bracket-is-one-paren-node-plus-one-on-every-later-tv-and-four-other-forms-give-the-same.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-21-0004-the-tagged-bracket-issues-measured-each-bracket-is-a-paren-count-and-none-has-a-backed-stand-in-yet.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-21-0055-a-commons-alignment-gap-is-the-room-of-whatever-the-linker-laid-out-before-it.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-21-0057-protchecks-header-constants-come-out-in-the-originals-order-only-without-the-precompiled-header.md` | [Globals and constants](../decompiling.md#globals-and-constants-data) |
| `2026-11-21-0112-a-loop-decrement-on-line-0-is-two-source-decrements-merged-an-init-of-n-minus-1-and-the-step.md` | [Loops](../decompiling.md#loops-loops) |
| `2026-11-21-0112-a-missing-inlined-cvector-constructor-record-doesnt-rule-out-the-constructor-the-columns-do.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-21-0115-a-declaration-line-directly-followed-by-the-loop-headers-row-leaves-no-line-for-a-separate-init.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-21-0116-a-load-from-a-locals-slot-on-the-path-that-skips-every-assignment-means-pcs-declaration-has-no-initialiser.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-21-0116-a-loop-test-row-ahead-of-the-body-rows-with-an-unconditional-first-pass-is-a-while-after-a-rowless-constant-reset-not-a-do-while.md` | [Loops](../decompiling.md#loops-loops) |
| `2026-11-21-0117-a-member-calls-column-tells-if-p-f-from-bool-b-equals-p-f-which-puts-it-14-columns-later.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-21-0117-a-tags-lever-can-stop-being-needed-after-unrelated-changes-so-remove-it-on-todays-main-before-looking-for-a-stand-in.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-21-0117-vc6-compiles-x-q-x-colon-1-and-x-eq-0-q-1-colon-x-as-the-plain-if-not-x-x-equals-1.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-21-0117-vc6-keeps-a-bracketed-negation-sign-first-without-the-brackets-it-negates-the-product-or-folds-the-sign-and-a-split-is-forwarded-back.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-21-0118-cl-writes-a-files-own-rdata-constants-in-definition-order-so-define-them-as-one-block-in-the-originals-order.md` | [Globals and constants](../decompiling.md#globals-and-constants-data) |
| `2026-11-21-0120-an-object-whose-same-file-constructor-only-stores-zeros-lands-with-the-zero-initialised-statics-and-has-no-crt-xcu-entry.md` | [Globals and constants](../decompiling.md#globals-and-constants-data) |
| `2026-11-21-0120-data-maps-count-status-can-be-wrong-an-unnamed-label-is-often-an-array-or-struct-element-read-at-a-fixed-address.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-21-0120-run-tool-wont-run-the-data-tools-so-run-them-read-only-with-devenv-env-and-probe-count-windows-with-try-func-and-fi-pads.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-21-0120-two-data-placements-that-each-fit-a-count-window-can-overflow-it-together-so-measure-them-combined.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-21-0236-an-alias-row-that-sends-a-files-own-constant-to-another-address-marks-a-source-form-pc-doesnt-have.md` | [Globals and constants](../decompiling.md#globals-and-constants-data) |
| `2026-11-21-0237-a-4-byte-gap-ahead-of-an-8-aligned-array-says-where-its-section-can-start.md` | [Globals and constants](../decompiling.md#globals-and-constants-data) |
| `2026-11-21-0237-a-data-runs-trailing-zeros-can-be-the-next-objects-alignment-padding.md` | [Globals and constants](../decompiling.md#globals-and-constants-data) |
| `2026-11-21-0238-data-maps-readers-owner-is-the-unit-that-reads-an-address-not-the-one-that-defines-it.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-21-0240-a-uniform-plus-1-before-the-code-in-a-case-body-is-the-originals-deeper-case-indent.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-21-0242-re-test-a-tags-count-levers-together-as-two-that-each-still-differ-alone-can-match-as-a-pair.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-21-0243-the-precompiled-header-didnt-compile-with-no-output-can-be-another-wines-server-on-the-prefix.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-21-0254-an-unused-file-scope-const-float-is-dropped-so-an-unread-one-in-rdata-was-a-class-member-or-extern.md` | [Globals and constants](../decompiling.md#globals-and-constants-data) |
| `2026-11-21-0315-an-leas-base-and-index-swapped-in-a-loop-is-a-strength-reduced-temporarys-rank-window-work-it-out-before-trying-forms.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-21-0355-a-degree-constant-one-ulp-apart-in-pc-and-libgtasa-was-an-expression-cl-folds-in-double-and-clang-per-float-op.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-21-0358-a-file-statics-dwarf-declaration-line-gives-the-definition-order-where-androids-text-disagrees-and-a-class-statics-definition-has-none.md` | [Globals and constants](../decompiling.md#globals-and-constants-data) |
| `2026-11-21-0359-a-c-global-without-a-value-is-a-common-in-cl-13-so-one-inside-a-files-bss-needs-an-initialiser-and-so-does-everything-after-it.md` | [Globals and constants](../decompiling.md#globals-and-constants-data) |
| `2026-11-21-0400-an-sdk-static-the-games-copy-reads-with-other-registers-is-a-global-there.md` | [Globals and constants](../decompiling.md#globals-and-constants-data) |
| `2026-11-21-0401-a-static-member-made-const-changes-every-readers-alias-row-from-2ea-to-2eb.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-21-0401-dw-at-accessibility-gives-the-access-section-of-a-declaration-nothing-defines.md` | [Classes, vtables and exception handling](../decompiling.md#classes-vtables-and-exception-handling-classes) |
| `2026-11-21-0401-libgtasas-dwarf-keeps-typedef-names-so-a-plain-int-there-backs-int-over-int32.md` | [Globals and constants](../decompiling.md#globals-and-constants-data) |
| `2026-11-21-0401-under-the-precompiled-header-no-definition-puts-a-zero-global-after-the-dynamically-initialised-header-constants.md` | [Globals and constants](../decompiling.md#globals-and-constants-data) |
| `2026-11-21-0403-splice-a-written-out-form-before-reading-a-one-column-offset-as-a-macro-as-a-bracket-or-alignment-spaces-shift-the-columns.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-21-0406-one-unit-has-one-inline-body-so-a-header-form-that-fits-one-call-site-and-not-another-is-a-lever.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-21-0406-to-tell-whether-a-bracket-was-there-compare-the-rows-first-operator-column-with-a-never-bracketed-sister-row.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-21-0444-a-diffs-count-cost-per-fragile-unit-is-predicted-from-one-logging-compile-per-unit-and-a-64-shift-map.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-21-0448-a-switch-compares-in-ascending-order-before-any-case-body-so-an-interleaved-or-unsorted-chain-is-an-if-chain.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-21-0526-a-statement-epilogue-not-on-the-functions-last-line-is-still-its-only-return-when-the-later-lines-are-a-same-file-inline.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-21-0526-an-in-class-header-inlines-closing-brace-is-at-column-2-so-a-column-test-for-the-brace-reads-it-as-a-statement-epilogue.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-21-0528-with-one-return-after-an-all-break-switch-cl-keeps-the-originals-layout-only-when-identical-case-tails-are-written-once-per-label.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-21-0529-a-same-value-default-store-isnt-always-free-under-r15c-so-splice-each-class-u-arm.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-21-0530-a-call-per-arm-in-pcs-bytes-rules-out-androids-single-call-form-even-where-libgtasas-rows-back-it.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-21-0530-a-class-u-arm-made-from-an-early-return-can-carry-over-its-inverted-test-so-measure-androids-order-with-the-arm-as-an-else.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-21-0530-cl-13-rejects-an-initialised-static-in-a-brace-less-case-so-a-dwarf-with-statics-declared-inside-cases-is-mobiles-text-not-pcs.md` | [Globals and constants](../decompiling.md#globals-and-constants-data) |
| `2026-11-21-0531-a-count-fragile-function-sees-only-the-symbols-ahead-of-it-so-pads-after-it-do-nothing-and-moving-a-declaration-past-it-is-a-lever.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-21-0531-an-asm-data-file-whose-start-address-has-a-config-data-row-is-dead-as-buildpy-never-links-it.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-21-0532-a-dwarf-locals-type-of-another-underlying-type-must-be-compiled-bool8-for-bool-goes-either-way-and-int32-for-a-16-bit-compare-doesnt-fit.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-21-0536-an-early-return-whose-test-jumps-straight-to-the-one-return-with-no-code-was-an-empty-arm-and-the-next-test-on-else-if-columns-its-else-if.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-21-0652-the-sdk-objects-of-the-skin-blends-and-vertex-declarations-equal-the-exe-but-carry-no-source-shape.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-21-0652-vc6-a-real-cast-or-unary-plus-round-float-arithmetic-is-the-same-paren-node-as-a-bracket.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-21-0652-vc6-a-volatile-read-is-a-rank-lever-it-outranks-every-plain-read-and-the-fresh-load-follows-from-the-order.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-21-0714-a-file-scope-global-the-exe-puts-after-a-header-constant-or-among-function-statics-in-function-order-was-a-function-static.md` | [Globals and constants](../decompiling.md#globals-and-constants-data) |
| `2026-11-21-0714-a-one-line-inline-just-above-a-header-function-fools-a-brace-balance-end-search-so-map-both-ends-through-the-diff.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-21-0714-after-merging-origin-main-check-the-merge-changed-no-file-main-didnt-touch-as-a-stale-file-merge-reverts-silently.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-21-0714-cl-folds-an-inline-cvector-constructor-with-constant-arguments-into-data-after-the-files-plain-data.md` | [Globals and constants](../decompiling.md#globals-and-constants-data) |
| `2026-11-21-0714-const-on-a-local-or-a-by-value-parameter-is-byte-neutral-under-cl-13-and-doesnt-change-the-decorated-name.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-21-0714-header-inlines-already-have-libgtasas-names-typedef-spellings-and-qualifiers-so-sweep-cpp-bodies-for-them.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-21-0714-one-shared-call-that-several-case-labels-reach-doesnt-back-writing-them-out-apart-so-a-form-cl-needs-that-way-is-a-lever.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-21-0720-a-string-literals-symbol-number-is-taken-at-its-first-use-in-the-unit-and-shared-by-every-later-copy.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-21-0720-camera-cpps-keys-are-all-in-its-own-include-stream-and-its-functions-keep-at-49-and-54-to-63-so-boat-h-pays-for-header-moves.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-21-0801-a-selectany-guid-comes-ahead-of-its-files-rdata-when-defined-after-the-headers-so-it-belongs-to-the-next-file.md` | [Globals and constants](../decompiling.md#globals-and-constants-data) |
| `2026-11-21-0826-four-files-rdata-hold-unread-copies-of-specialfx-h-s-mission-colours-after-their-header-constants.md` | [Globals and constants](../decompiling.md#globals-and-constants-data) |
| `2026-11-21-0826-pc-folds-a-colour-global-into-data-only-when-it-isnt-a-crgba-an-inline-crgba-constructor-would-leave-an-atexit-stub-per-object.md` | [Globals and constants](../decompiling.md#globals-and-constants-data) |
| `2026-11-21-0831-pedintelligence-h-and-player-h-in-the-precompiled-header-place-pedintelligence-bss-and-the-build-still-matches-protchecks-constants-follow-no-header-list.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-21-0836-constants-in-another-files-block-are-literals-and-limits-makes-every-numeric-limits-constant.md` | [Globals and constants](../decompiling.md#globals-and-constants-data) |
| `2026-11-21-1049-a-sweep-of-every-unit-finds-24-count-fragile-functions-eight-of-them-new-and-the-release-order-model-picks-the-shifts.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-21-1111-a-class-templates-static-const-defined-in-its-header-is-a-comdat-per-using-unit-and-the-exe-keeps-the-first-in-link-order.md` | [Globals and constants](../decompiling.md#globals-and-constants-data) |
| `2026-11-21-1111-an-include-added-to-the-header-a-unit-reads-first-pulls-whole-later-headers-ahead-of-its-key-so-androids-includes-can-pay-in-either-direction.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-21-1111-r15c-keeps-a-one-if-range-test-only-in-the-originals-operand-order-but-two-ifs-fit-either-order-so-the-rows-must-pick-one-if.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-21-1111-splice-each-respelled-site-alone-to-find-the-one-that-moves-a-location-list-and-a-bracket-can-fit-the-same-columns-as-another-pointer.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-21-1223-header-constant-initialisers-follow-the-units-read-order-and-every-unit-that-reads-camera-h-has-one.md` | [Globals and constants](../decompiling.md#globals-and-constants-data) |
| `2026-11-21-1433-an-unread-run-between-two-units-data-can-be-a-libgtasa-global-that-nothing-on-pc-reads.md` | [Globals and constants](../decompiling.md#globals-and-constants-data) |
| `2026-11-21-1433-in-a-parameterless-function-fnscope-noloc-calls-every-no-location-variable-a-static-so-split-them-by-die-order.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-21-1435-a-data-rows-size-is-its-slot-up-to-the-next-row-not-its-sections-size.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-21-1436-a-function-no-sweep-could-splice-is-invisible-to-every-re-sweeps-new-items-so-list-the-never-compared-ones-and-open-them-with-a-view-struct-prelude.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-21-1650-header-pool-lists-the-backed-count-payments-per-header-a-fragile-unit-reads.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-21-1655-a-no-location-variable-only-on-the-concrete-die-of-a-function-with-an-abstract-origin-is-a-static.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-21-1657-a-variable-die-owned-by-the-function-but-declared-on-a-line-inside-a-nested-block-is-a-static-so-read-each-blocks-own-rows.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-21-1657-an-unused-locals-constant-dwarf-location-is-its-initialiser-when-nothing-else-assigns-it.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-21-1657-when-a-form-rests-on-androids-text-git-log-l-it-name-the-commit-and-say-when-the-rows-cant-decide.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-21-1700-identical-bytes-under-both-compilers-dont-back-a-text-and-a-compound-times-equals-has-one-column-where-x-equals-e-times-k-has-two.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-21-1701-a-never-compared-functions-missing-dwarf-local-is-mobile-code-a-form-pcs-bytes-rule-out-or-byte-neutral-so-try-the-local-alone.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-21-1701-a-one-byte-data-section-can-start-at-an-odd-address-so-a-byte-after-another-units-bool-can-be-the-next-units.md` | [Globals and constants](../decompiling.md#globals-and-constants-data) |
| `2026-11-21-1929-link-70-lays-out-the-original-but-the-sources-dont-emit-its-order.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-21-1958-a-predicated-store-of-0-0-with-no-record-is-a-conditional-zero-store-so-libgtasas-dist2d-zeroes-z-and-calls-magnitude.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-21-1958-a-selects-row-and-column-give-the-source-shape-ternary-if-else-braced-or-not-init-then-if-or-switch.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-21-1958-a-sqrt-record-with-no-magnitude-record-and-no-row-for-z-is-a-2d-sum-written-out.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-21-1958-alias-rows-that-must-stay-though-their-unit-doesnt-use-them-contested-names-a-librarys-string-and-constants-into-another-units-data.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-21-1958-an-alias-row-is-used-only-when-a-relocation-in-a-kept-section-names-it-and-each-data-placement-leaves-its-units-local-rows-stale.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-21-1958-expand-min-and-max-before-counting-a-functions-inlined-helper-records-as-a-macro-names-each-argument-twice.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-21-1958-reordering-plain-local-declarations-is-byte-neutral-under-cl-13-so-declare-where-the-dwarf-does-and-leave-the-assignment-in-place.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-21-2049-nonmatching-ld-link-sends-labels-of-unplaced-data-to-the-next-thing.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-21-2238-a-dead-stores-value-that-both-compilers-drop-is-invented-even-where-the-rows-back-the-store.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-21-2238-an-add-a-compare-and-a-select-all-at-one-column-are-a-min-macro-not-a-ternary.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-21-2238-androids-indices-into-a-shared-buffer-that-equal-pcs-byte-offsets-mean-its-element-type-changed-not-its-count.md` | [Globals and constants](../decompiling.md#globals-and-constants-data) |
| `2026-11-21-2238-try-func-doesnt-check-a-data-sections-size-or-where-a-global-lands-in-it-so-read-the-kept-object.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-21-2244-cl-13-emits-a-function-after-the-files-others-when-it-waits-for-a-callee-or-an-inline.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-22-0113-the-order-search-takes-seconds-when-seeded-and-limited-to-a-functions-neighbours.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-22-0207-a-calls-row-column-is-the-callees-first-character-a-static-calls-class-qualifier-and-a-member-calls-member-name.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-22-0207-a-return-type-fix-changes-the-decorated-name-so-check-config-matched-for-an-out-of-line-copy-before-making-it.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-22-0207-an-else-if-conditions-column-is-four-past-an-if-nested-one-tab-deeper-in-an-else-so-the-head-row-tells-the-two-chains-apart.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-22-0207-cl-13-compiles-a-for-loop-clearing-a-bool-array-member-to-the-same-bytes-as-memset-so-a-dwarf-counter-backs-the-loop.md` | [Loops](../decompiling.md#loops-loops) |
| `2026-11-22-0207-llvm-merges-an-early-out-arms-loop-step-with-the-end-of-body-step-so-the-rows-cant-place-pcs-second-step.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-22-0207-under-vc6-an-sdk-macros-integer-and-pointer-work-is-free-but-each-cast-it-adds-costs-a-count-number-and-its-brackets-or-store-order-change-the-code.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-22-0207-unused-dwarf-locals-in-a-loader-mobile-rewrote-name-pcs-live-counter-and-buffer-when-their-types-pick-them-out-one-to-one.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-22-0320-a-header-move-is-paid-by-androids-classes-in-a-header-the-same-units-read-after-every-key.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-22-0402-a-mobile-class-that-drops-a-run-of-members-keeps-its-neighbours-order-so-a-placeholder-beside-a-named-member-used-as-androids-text-uses-the-dwarf-name-takes-it.md` | [Classes, vtables and exception handling](../decompiling.md#classes-vtables-and-exception-handling-classes) |
| `2026-11-22-0402-an-extern-that-only-gives-a-global-its-symbol-number-early-is-an-unbacked-count-key-so-check-cwbases-decl-site-and-removing-it-is-a-fix.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-22-0402-under-vc6-an-inline-helper-whose-only-job-is-a-locals-scope-gives-the-same-bytes-as-a-bare-block-with-that-local.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-22-0402-vc6s-symbol-count-includes-type-declarations-so-check-the-dwarf-for-types-our-file-merged-before-calling-a-placement-count-blocked.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-22-0500-most-comdats-from-another-object-are-a-few-functions-defined-in-another-file.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-22-0512-a-for-loop-ahead-of-a-call-can-make-it-inline-where-the-same-loop-as-a-while-keeps-the-call.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-22-0559-header-pools-adds-include-mobile-arities-and-pc-globals-under-binary-names.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-22-0700-the-bank-loader-object-sorts-where-aepcbankloader-cpp-would-not-where-aebankloader-cpp-would.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-22-0900-cpools-save-and-load-inline-cost-pedgroups-key-4-and-nothing-backed-pays-55.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-22-1124-a-dwarf-block-under-an-if-doesnt-brace-pcs-body-when-the-exe-has-the-early-return-layout.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-22-1124-a-libgtasa-inlined-call-our-text-lacks-can-be-a-statement-mobile-added-so-check-pcs-bytes-before-calling-it-a-payment.md` | [What the code does](../decompiling.md#what-the-code-does-game) |
| `2026-11-22-1124-a-local-in-a-header-inline-costs-one-count-symbol-in-every-unit-that-reads-the-header-called-or-not.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-22-1124-an-in-function-pad-moves-its-own-functions-c2-numbers-and-its-locals-also-count-for-the-later-functions-of-the-unit.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-22-1124-an-inline-only-dwarf-subprogram-keeps-its-locals-scope-depth-under-r15c-so-a-flat-abstract-tree-is-the-originals-text.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-22-1124-clang-puts-a-constructors-or-destructors-body-in-a-lexical-block-of-its-own-so-a-local-in-that-block-was-declared-at-function-scope.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-22-1155-no-header-count-gives-a-backed-form-pcs-bytes-most-tagged-functions-have-one-release-order.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-22-1156-a-float-getters-return-bracket-is-a-header-form-that-turns-its-callers-x87-code-round.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-22-1158-what-each-declaration-costs-in-symbol-numbers-measured-so-cwpredict-counts-classes-enumerators-and-redeclarations-right.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-22-1209-link-70-pulls-library-members-in-symbol-order-not-member-order.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-22-1210-the-rw-sdks-rpworld-lib-has-d3dx9-lib-in-it-and-rwcore-lib-d3d9-lib.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-22-1211-zlib-and-libpng-take-renderwares-flags-and-mt-doesnt-change-their-bytes.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-22-1330-several-dwarf-locals-can-share-a-name-so-pair-a-local-with-the-die-at-its-declaration-line-before-taking-its-type.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-22-1436-a-declaration-in-the-middle-of-a-unit-doesnt-give-a-backed-form-pcs-bytes-either.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-22-1438-an-inline-getters-shape-or-a-members-type-doesnt-give-trts-backed-forms-pcs-bytes.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-22-1441-a-calls-operand-rank-is-its-callees-declaration-serial-so-two-calls-to-one-function-move-together.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-22-1500-androids-header-includes-and-dwarf-homes-are-a-backed-pool-and-header-payments-need-try-func-not-the-shift-map.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-22-1527-androids-rwmbr-renderware-includes-are-mobiles-source-build-so-theyre-no-backed-count-payment-for-pc.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-22-1543-a-dwarf-local-with-a-constant-that-our-text-lacks-entirely-is-byte-neutral-almost-always-so-sort-a-scans-hits-by-androids-use-count.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-22-1543-a-located-dwarf-local-holding-a-call-result-our-text-indexes-with-directly-is-a-named-copy-pc-folded.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-22-1800-a-free-functions-forward-declaration-leaves-nothing-in-libgtasa-so-only-a-call-ahead-of-its-definition-shows-one-existed.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-22-1800-a-kept-form-that-libgtasas-rows-or-dwarf-contradict-gets-a-fakematch-tag-unless-pcs-original-plausibly-differs.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-22-1800-pcs-bytes-rule-a-dwarf-local-out-only-when-cl-13-would-keep-it-at-every-place-its-scope-allows.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-22-2018-a-merged-chained-stores-row-column-sits-on-one-members-equals-so-the-rows-tell-a-chain-from-one-store-a-line.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-22-2046-cl-13-compiles-the-precompiled-headers-inlines-at-the-end-of-the-unit-and-their-users-wait-for-them.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-22-2106-a-library-row-can-name-the-wrong-member-of-an-inline-copy-and-its-member-looks-unpulled.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-22-2106-libcmts-pull-order-says-which-crt-names-the-game-spelled-the-old-way-and-that-libcpmt-came-first.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-22-2211-an-inline-copy-in-the-wrong-object-is-a-use-written-out-or-a-use-the-original-didnt-have.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-22-2235-a-constructor-costs-a-call-only-outside-its-own-unit-and-config-matcheds-ctor-rows-include-header-inline-copies.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-22-2235-libgtasas-inlined-call-lines-place-statements-line-diff-cant-and-icls-kit-compares-them-for-every-function.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-22-2336-vc6-emits-a-static-after-its-first-out-of-line-user-so-androids-order-gives-the-sdk-objects.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-22-2351-a-library-member-whose-code-is-only-static-data-has-no-line-in-links-map-and-looks-unpulled.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-23-0047-a-loop-bounds-column-gives-its-length-not-its-name-so-pin-the-headers-spacing-from-the-less-than-row-first.md` | [Loops](../decompiling.md#loops-loops) |
| `2026-11-23-0047-a-pure-definition-move-leaves-line-diffs-results-unchanged-so-check-a-move-by-its-line-multiset-and-blank-separated-chunks.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-23-0047-an-inlined-call-whose-call-line-is-its-ifs-row-line-was-a-one-line-if.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-23-0047-cl-13-folds-x-times-pi-over-180-into-one-multiply-so-the-folded-spelling-is-never-pc-evidence-and-libgtasas-columns-decide.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-23-0047-cl-13-gives-the-same-bytes-for-a-for-or-a-while-loop-head-and-for-swapped-independent-inline-setters-but-not-two-stores-to-one-object-or-swapped-and-operands.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-23-0047-try-func-alls-vc10-side-compiles-without-the-precompiled-header-so-a-header-must-declare-every-parameter-type-it-uses-itself.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-23-0047-tycs-line-diff-tables-held-no-header-inlines-and-an-inline-only-function-is-compared-by-the-column-shapes-of-each-inlined-instances-own-lines.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-23-0053-the-order-and-the-bss-disagree-on-every-class-header-of-the-precompiled-header.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-23-0119-an-objects-data-and-bss-are-two-runs-under-link-so-compare-the-data-by-input-section-group.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-23-0222-a-guid-runs-order-tells-the-sdk-version-and-what-came-before-it-and-a-plain-rdata-section-comes-where-its-last-defined-member-is.md` | [Globals and constants](../decompiling.md#globals-and-constants-data) |
| `2026-11-23-0222-a-precompiled-inline-reaches-the-back-end-once-the-unit-has-compiled-as-much-as-comes-before-it-in-the-header.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-23-0230-a-header-inlines-parameter-type-is-in-its-mangled-name-so-retyping-one-that-config-matched-lists-breaks-the-build-with-identical-code.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-23-0230-a-macros-operations-take-the-macro-names-column-and-an-operator-outside-it-keeps-its-own-so-the-columns-show-the-operand-order.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-23-0230-clang-emits-the-type-of-every-explicit-cast-so-an-unreferenced-pointer-type-in-a-libgtasa-unit-is-a-cast-in-that-units-code.md` | [Classes, vtables and exception handling](../decompiling.md#classes-vtables-and-exception-handling-classes) |
| `2026-11-23-0230-clang-reuses-a-repeated-conversions-value-only-for-the-same-expression-so-a-conversion-with-no-row-of-its-own-has-the-form-of-the-one-it-reuses.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-23-0230-one-row-at-a-declared-names-column-for-several-element-stores-is-an-aggregate-initialiser.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-23-0230-the-open-fakematch-tags-resisted-every-evidence-source-of-the-last-passes-so-what-keeps-them-open-is-on-cls-side.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-23-0232-the-overlay-files-are-their-own-objects-in-androids-overlay-group-not-in-their-main-units-run.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-23-0346-a-header-constant-only-object-is-placed-by-its-data-not-by-the-unit-its-constants-are-filed-under.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-23-0350-a-guid-librarys-guids-inside-a-game-objects-rdata-run-were-defined-there-under-initguid.md` | [Globals and constants](../decompiling.md#globals-and-constants-data) |
| `2026-11-23-0404-a-template-inlines-callers-come-out-after-the-units-other-functions-where-a-plain-inlines-dont.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-23-0422-cite-libgtasas-rows-by-their-absolute-line-and-a-dwarf-local-by-the-function-that-holds-it.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-23-0429-link-meets-an-objects-names-in-its-symbol-tables-order-and-a-dlls-iat-follows-where-each-was-first-met.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-23-0429-three-runs-of-zeros-asm-keeps-and-the-delay-load-names-padding-are-the-linkers-own.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-23-0429-under-opt-noref-every-function-an-object-emits-stays-so-a-definition-the-original-lacks-moves-everything-after-it.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-23-0456-a-zero-gap-in-a-files-data-can-be-cls-padding-ahead-of-an-8-aligned-array-once-everything-ahead-is-defined.md` | [Globals and constants](../decompiling.md#globals-and-constants-data) |
| `2026-11-23-0524-cl-13-and-vc6-sort-a-simple-commutative-pair-themselves-so-libgtasas-operator-columns-choose-its-written-order-and-the-swap-needs-no-tag.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-23-0530-androids-includes-dont-bring-held-back-functions-forward-what-comes-ahead-of-the-units-own-headers-does.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-23-0537-cl-lists-a-functions-new-externals-after-it-last-used-first-so-the-iat-follows-function-order.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-23-0537-cl-writes-out-every-inline-a-unit-calls-so-one-the-original-has-no-copy-of-was-never-called.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-23-0537-zeros-after-a-string-literal-that-nothing-points-at-are-the-literals-own.md` | [Globals and constants](../decompiling.md#globals-and-constants-data) |
| `2026-11-23-0600-a-precompiled-header-payment-has-to-sit-next-to-the-move-not-just-total-64.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-23-0640-weathers-audio-headers-are-in-the-precompiled-header-so-a-payment-after-weather-h-leaves-the-scanners-sound-symbols-behind.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-23-0656-an-implicit-conversion-sits-where-the-converted-expression-starts-so-conversions-and-widening-loads-are-column-anchors-besides-the-operators.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-23-0659-a-bracket-libgtasas-columns-can-see-is-evidence-not-class-ub-cl-13-ignored-it-at-twelve-sites-and-every-placement-must-be-tried.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-23-0700-a-pool-member-a-precompiled-inline-uses-is-instantiated-in-the-pch-and-its-callers-stop-waiting-where-the-originals-wait.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-23-0709-a-units-copies-of-one-headers-inlines-come-out-in-the-headers-declaration-order.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-23-0709-an-inline-call-or-a-bracket-inside-an-inline-spends-the-x87-budget-of-its-callers.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-23-0709-only-a-units-first-delete-of-a-class-waits-for-its-scalar-deleting-destructor.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-23-0806-a-files-declarations-among-its-functions-block-its-reorder-and-can-be-gathered-ahead-of-them.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-23-1012-a-one-column-macros-operand-order-shows-only-in-which-lines-keep-rows-and-a-ternary-macros-arm-order-in-its-conditional-moves-condition-code.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-23-1012-libgtasas-columns-tell-a-min-max-macro-from-an-inline-cmaths-call-or-a-written-out-ternary-and-cl-13-gave-the-inline-the-macros-bytes-at-fourteen-sites.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-23-1015-declare-locals-in-the-order-and-place-libgtasas-decl-lines-and-scopes-show-not-in-the-die-order-of-a-one-line-declaration.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-23-1015-pair-a-local-with-a-differently-named-dwarf-local-by-declaration-line-block-type-and-the-use-rows-columns-and-rename-only-where-one-candidate-is-left.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-23-1130-an-accessor-whose-only-instruction-clang-reuses-leaves-no-inlined-record-so-its-absence-doesnt-rule-the-call-out.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-23-1237-a-getter-against-a-member-read-is-settled-by-a-main-file-row-at-the-members-load-column-not-by-a-missing-inlined-record.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-23-1237-an-icl-miss-or-extra-record-is-a-helper-call-against-a-written-out-body-only-where-the-two-texts-differ-at-the-mapped-line-and-cl-13-gave-both-the-same-bytes-at-eleven-sites.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-23-1300-a-declaration-costs-one-plus-its-parameters-named-or-not-and-keyframesinblocks-plus-one-fits-anywhere-ahead-of-weather-h.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-23-1432-a-const-value-0-on-a-flag-assigned-a-calls-result-is-clang-dropping-the-range-and-a-0-then-1-list-can-be-a-literal-true-store-or-b-equals-x-or-y-so-splice-before-converting.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-23-1432-a-constant-initialiser-whose-range-libgtasa-starts-at-the-declaration-is-free-under-cl-13-unless-the-locals-address-escapes.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-23-1432-libgtasas-dwarf-can-put-a-script-commands-address-passed-local-in-an-inner-block-where-cl-13s-frame-needs-it-at-the-cases-top.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-23-1635-a-compare-at-the-switch-keywords-column-is-a-one-case-switch-when-the-operands-load-or-the-case-bodys-row-three-lines-down-confirms-it-a-braced-arms-closing-brace-puts-a-locals-select-there-too.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-23-1635-a-reference-accessor-of-a-global-object-leaves-no-inlined-record-so-only-the-columns-shift-shows-it.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-23-1635-clang-5-emits-no-label-dies-so-libgtasas-dwarf-cant-back-or-rule-out-a-goto-but-a-splice-tells-a-goto-from-a-duplicated-tail-by-its-line-0-row.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-23-1635-libgtasas-ranges-rows-and-die-orders-give-a-locals-statement-shape-a-separate-assignment-the-order-first-set-a-copy-in-an-else-arm-or-an-if-not-a-ternary.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-23-1635-same-typed-locals-androids-drafting-swapped-show-only-in-their-location-lists-so-vote-by-the-def-and-use-rows-lines-and-by-column-only-at-an-arithmetic-operator.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-23-1817-a-file-local-body-for-a-header-inline-is-backed-only-while-that-file-is-its-only-user-so-a-second-user-tags-the-copies-and-keeps-the-reads.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-23-1817-a-row-on-a-locals-dwarf-line-with-its-value-set-there-is-an-initialiser-at-the-use-no-row-there-is-a-bare-declaration-and-the-columns-decide.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-23-1817-a-store-or-call-on-a-libgtasa-line-0-row-is-copies-merged-so-the-original-wrote-it-more-than-once-and-if-a-or-b-x-k-is-two-arms.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-23-2046-a-line-0-tails-copies-go-where-the-rows-leave-exactly-their-lines-one-guard-per-test-both-arms-for-a-store-the-false-path-runs-and-an-ours-only-line-0-store-is-statement-order.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-23-2320-a-local-whose-range-starts-on-a-sum-just-before-an-inlined-sqrt-is-assigned-the-sum-and-then-its-root.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-23-2320-a-merged-if-chain-keeps-its-first-compare-with-the-operands-load-at-the-conditions-column-a-switch-splits-the-two-and-line-0-for-the-later-compares-shows-neither.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-23-2320-a-parameters-location-list-says-whether-the-original-reassigned-it-copied-it-or-only-reused-its-register.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-23-2320-an-rv-note-whose-premise-is-a-statement-form-holds-only-for-the-forms-tried-so-re-splice-it-with-the-dwarfs-type-and-both-senses-of-a-select.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-23-2320-cl-13-orders-a-float-expressions-constants-differently-when-one-comes-through-a-constant-local-so-a-backed-local-that-moves-them-is-a-tag-not-an-rv-note.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-23-2320-every-c-style-or-named-cast-costs-its-unit-one-symbol-wherever-its-parsed-a-functional-cast-costs-none-and-libgtasas-conversion-column-shows-whether-the-cast-was-written.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-23-2320-r15c-can-test-the-second-side-of-a-cheap-and-first-so-read-the-source-order-from-the-and-columns-not-the-instructions.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-23-2320-two-same-name-dies-one-of-them-in-an-inner-block-whose-row-sits-at-a-declarations-columns-are-a-shadowing-block-declaration.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-23-2330-cl-aligns-a-global-array-to-8-so-two-arrays-back-to-back-have-padding-between-them.md` | [Globals and constants](../decompiling.md#globals-and-constants-data) |
| `2026-11-24-0050-ml-7s-model-flat-gives-an-object-an-empty-text-and-data-aligned-to-16.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-24-0125-cl-aligns-an-object-of-64-bytes-or-more-to-8-and-link-70s-debug-records-are-in-rdata.md` | [Globals and constants](../decompiling.md#globals-and-constants-data) |
| `2026-11-24-0211-a-header-inline-the-unit-parses-before-a-precompiled-inline-it-calls-is-ready-holds-every-caller-to-the-end.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-24-0257-a-constructors-mem-initializer-stores-keep-the-lines-theyre-written-on-so-libgtasas-store-lines-give-the-lists-order-and-stores-above-the-brace-row-are-a-list.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-24-0257-a-dwarf-local-our-text-lacks-goes-at-its-dies-scope-and-androids-assigned-form-of-it-often-gives-a-range-libgtasa-lacks-where-an-unused-declaration-doesnt.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-24-0257-a-loops-first-test-at-an-if-condition-column-a-level-above-the-latch-and-lines-before-it-is-an-explicit-if-round-the-loop.md` | [Loops](../decompiling.md#loops-loops) |
| `2026-11-24-0257-clang-puts-a-not-tests-compare-at-the-calls-column-and-an-equals-zero-tests-compare-at-the-equals.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-24-0257-libgtasas-headers-are-tab-indented-and-a-header-lines-columns-are-the-union-of-every-copy-so-fit-them-on-token-starts-at-one-shift-per-function.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-24-0257-pair-a-lines-rows-by-code-offset-an-inversion-is-operand-order-and-an-operator-nearer-the-start-than-the-left-operands-shortest-spelling-puts-the-operands-the-other-way-round.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-24-0257-rsw12s-sweep-classes-over-report-line-0-is-the-first-rows-line-order-flags-come-from-androids-inlined-callees-and-e-is-no-list-not-no-location.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-24-0551-a-form-that-moves-no-count-key-can-still-need-a-payment-between-two-keys-and-a-sib-order-that-survives-every-shift-isnt-a-count-block.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-24-0551-a-row-after-the-swapped-expression-bounds-the-right-operands-room-a-relational-flip-can-change-clangs-bytes-and-a-large-constant-offset-is-a-second-statement-or-a-chained-assignment.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-24-0551-an-inlined-constructors-call-line-shows-how-a-constructor-was-written-decl-plus-0-is-an-implicit-base-a-list-line-an-explicit-one-and-a-same-class-init-at-decl-plus-2-a-body-of-init.md` | [Classes, vtables and exception handling](../decompiling.md#classes-vtables-and-exception-handling-classes) |
| `2026-11-24-0551-libgtasas-dwarf-gives-each-inlined-getrandomnumberinrange-its-min-and-max-so-a-constant-folded-into-min-was-added-outside-and-the-adds-row-gives-the-form.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-24-0558-a-named-const-local-pays-a-pad-of-unused-locals-where-it-folds.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-24-0731-a-float-constant-passed-through-a-named-local-is-a-value-argument-to-cl-13s-inliner-so-it-can-keep-a-call-out-of-line-where-an-always-true-test-did.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-24-0731-a-stores-row-is-at-its-equals-so-stores-at-the-first-and-second-equals-of-one-line-are-a-chained-assignment-and-a-test-at-a-double-paren-with-its-store-on-that-line-is-an-assignment-inside-the-test.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-24-0731-an-inline-defined-after-its-class-costs-3-where-an-in-class-body-costs-2-and-an-include-move-pays-a-header-change-only-where-the-fragile-units-key-is-a-header-symbol.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-24-0731-cl-13-pads-of-unused-locals-count-locals-not-positions-so-n-used-locals-naming-values-the-code-already-computes-pay-them-anywhere-in-the-function.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-24-0731-header-inlines-that-touch-a-files-statics-first-put-them-last-of-its-plain-globals-so-zero-initialise-the-ones-the-original-has-after-them-and-a-matching-exe-doesnt-prove-the-order.md` | [Globals and constants](../decompiling.md#globals-and-constants-data) |
| `2026-11-24-0813-a-used-local-payment-is-still-a-pad-when-its-locals-are-there-only-to-be-counted-used-once-unknown-to-the-dwarf-and-noted-as-the-mechanism.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-24-0813-an-incremented-local-pad-can-yield-to-one-used-bool-holding-a-compare-and-a-dead-temporary-or-dead-calls-to-a-few-used-locals.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-24-1032-an-inlined-parameters-copy-is-substituted-into-its-rotated-loop-guard-a-named-locals-isnt.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-24-1058-an-inline-that-calls-an-inline-whose-body-comes-later-is-compiled-at-the-end-of-the-unit-and-no-il-releases-its-callers.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-24-1059-an-include-move-that-frees-a-waiter-raises-the-count-until-the-definitions-are-reordered.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-24-1400-the-original-defined-its-files-in-androids-order-and-its-held-functions-come-out-in-passes-over-that-order.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-24-1405-a-declaration-copys-signature-can-disagree-with-its-definition-unseen-so-the-home-takes-the-definitions-and-a-callers-local-may-need-its-type.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-24-1405-a-files-own-macro-isnt-a-copy-of-a-header-inline-that-libgtasa-inlines-nowhere-in-the-file-so-count-the-inlines-users-before-tagging-it.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-24-1405-a-header-that-must-stay-free-of-windows-h-can-still-declare-directx-typed-functions-with-long-for-hresult-and-structs-by-their-tag.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-24-1405-a-stand-in-can-carry-a-signature-the-bytes-need-that-its-home-lacks-so-compare-the-calls-pushes-and-this-with-the-homes-declaration-before-replacing-it.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-24-1405-brackets-in-a-macro-body-stop-cl-13-folding-its-constant-into-a-later-multiply-so-a-bracket-variant-of-a-home-macro-can-be-what-the-bytes-need.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-24-1405-once-an-inlines-body-is-defined-out-of-class-in-the-cpp-the-order-of-the-headers-that-declare-it-no-longer-orders-its-copies.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-24-1405-read-a-dwarf-locals-location-before-calling-it-unused-one-with-a-range-is-used-and-the-rows-give-its-uses.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-24-1405-the-directx-9-sdks-d3d9-h-goes-in-by-relative-path-and-replaces-copied-d3d-defines-and-vtable-stand-ins-ahead-of-initguid-h-and-of-rwcore-h.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-24-1405-the-sdks-rpdbgerr-h-can-be-included-with-a-one-line-rpplugin-h-in-the-including-files-folder-so-a-renderware-files-own-rwerror-copy-goes-home.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-24-1405-two-fragile-functions-whose-keys-move-together-can-want-disjoint-windows-so-write-each-window-as-a-range-of-one-keys-number-and-solve-for-the-payment.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-24-1430-vc6-an-inlined-call-refers-to-its-pointer-arguments-right-to-left.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-24-1430-vc6-statement-shapes-move-a-functions-address-temporaries-together-so-their-parity-holds.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-24-1445-a-call-result-local-is-commuted-as-a-symbol-then-forwarded-and-sorted-first-again-and-a-float-local-set-from-a-sum-of-split-members-is-numbered-before-them.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-24-1445-cl-13s-inline-verdict-is-a-frequency-threshold-a-callee-of-early-e-stays-out-of-line-at-a-site-of-frequency-f-when-e-is-at-least-518-over-6-plus-1-over-f.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-24-1445-giving-a-copied-declaration-macro-or-inline-its-home-what-to-check-at-each-step.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-24-1647-a-count-window-is-mod-64-so-when-a-units-keys-move-together-price-the-moves-as-one-subset-sum-of-measured-deltas-that-wraps-them-back-in-from-below.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-24-1647-a-home-for-a-global-the-unit-defines-between-two-of-its-keys-moves-only-the-keys-ahead-of-the-definition-and-cwpredict-misprices-it.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-24-1647-a-key-behind-a-first-include-that-pulls-in-every-header-moves-only-when-another-header-leaves-the-stretch-ahead-of-it.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-24-1647-a-live-constant-store-through-a-counter-indexed-address-keeps-a-loop-rolled-as-a-dead-ones-did-and-its-position-sets-the-latch-steps-but-it-still-steers.md` | [Loops](../decompiling.md#loops-loops) |
| `2026-11-24-1647-a-struct-locals-split-members-are-numbered-at-their-first-il-reference-from-pools-with-holes-so-only-an-earlier-reference-moves-one.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-24-1647-after-4095-four-fragile-units-have-no-upward-room-and-camera-has-two-symbols-downward-so-a-change-to-a-shared-header-has-to-be-measured-on-every-unit.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-24-1647-if-r-return-true-return-false-folds-to-setne-unless-another-path-reaches-the-test-with-r-known-so-a-failed-call-in-the-same-if-keeps-the-branch-a-goto-gave.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-24-1647-one-more-used-local-moves-a-later-loops-temporaries-as-far-as-one-bracket-pair-so-natural-locals-pay-a-bracket-pad-only-one-for-one.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-24-1647-reading-a-getters-member-or-static-directly-drops-one-pool-of-32-temporaries-with-no-code-change-and-two-such-rewrites-still-drop-only-one.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-24-1647-the-rw-sdks-public-headers-name-its-per-module-headers-in-their-automatically-derived-from-lines-so-a-renderware-declaration-copy-goes-home-to-one-named-that-way.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-24-2045-a-declaration-scanner-row-is-home-in-androids-header-then-the-sdk-modules-then-the-definers-so-a-pc-only-name-in-its-definers-own-header-stays.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-24-2045-a-fragile-functions-keep-map-has-gaps-so-test-a-combined-move-against-all-64-shifts-not-only-the-room-round-0.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-24-2113-a-dwarf-decl-file-for-a-renderware-struct-or-typedef-names-its-home-header-ahead-of-the-definers-own-header.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-24-2113-vc6-count-windows-wrap-mod-64-too-so-measure-a-renderware-home-by-a-pad-sweep-at-the-home-header-with-the-move-applied.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-24-2250-libgtasas-specification-dies-give-each-header-inlines-definition-line-so-an-in-class-body-the-dwarf-has-after-the-class-shows-which-inlines-waited-in-the-original.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-24-2250-moving-an-in-class-inline-body-after-its-class-costs-one-symbol-plus-one-per-parameter-in-every-reader-and-can-make-a-unit-that-relied-on-its-il-start-waiting.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-24-2252-a-renderware-struct-whose-dwarf-body-is-in-libgtasas-platform-header-goes-to-pcs-d3d9-twin-included-right-after-its-typedef-and-a-decl-file-in-a-cpp-sends-a-type-back-into-its-c.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-24-2252-androids-badevice-cpp-includes-its-driver-header-so-a-core-renderware-unit-including-d3d9device-h-for-a-driver-function-follows-android.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-24-2256-a-forward-declaration-of-a-static-just-before-its-first-user-is-a-plain-declaration-order-when-libgtasa-defines-the-static-above-its-user-and-android-declares-every-static-in-its-header.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-24-2256-a-held-function-android-defines-in-a-file-of-its-own-that-sits-where-that-files-object-would-sort-is-a-separate-object-so-no-order-or-include-in-its-unit-frees-it.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-24-2353-an-order-fragile-key-survives-an-include-move-when-its-declaring-header-moves-ahead-of-the-moved-one-and-a-pad-at-either-end-of-the-include-list-shows-whether-include-order-can-help.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-24-2353-check-a-comments-callers-inline-it-claim-with-a-scan-of-the-exes-direct-calls-to-the-copy.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-24-2353-class-template-members-wait-by-the-same-rule-so-a-pools-flag-accessors-below-new-and-delete-held-every-pooled-operator-new-and-delete.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-24-2353-function-local-statics-follow-emission-order-so-moving-a-static-free-callee-later-can-move-its-callers-statics.md` | [Globals and constants](../decompiling.md#globals-and-constants-data) |
| `2026-11-24-2353-libgtasas-dwarf-definition-lines-for-every-header-inline-find-the-headers-where-a-caller-waits-in-one-build-and-not-the-other.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-24-2353-the-order-of-in-class-inline-definitions-sets-the-order-of-their-comdat-copies-not-the-order-the-file-uses-them.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-25-0016-score-a-units-function-local-statics-against-config-datas-original-addresses-as-mains-own-can-be-out-of-order-and-link7s-data-bytes-in-place-can-fall-while-the-order-improves.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-25-0128-check-a-line-cite-against-the-commit-that-first-wrote-it-not-the-last-pass-that-renumbered-it.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-25-0139-a-caller-held-by-a-waiting-in-class-inline-comes-out-in-place-when-the-inlines-body-is-written-out-at-the-call.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-25-0139-androids-order-can-define-a-function-above-a-same-file-callee-the-original-had-it-below-so-check-each-android-order-move-for-that-before-blaming-a-header-inline.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-25-0139-seventeen-units-come-out-in-the-originals-order-only-with-yu-of-an-empty-precompiled-header-so-they-look-built-outside-the-games-header.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-25-1027-a-walk-from-a-global-reads-through-its-register-when-a-named-copy-guards-it-and-the-arm-stores-the-variable-again.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-25-1100-ld-matches-a-call-to-one-of-two-identical-copies-through-an-alias-but-link-calls-the-objects-own-definition-so-swap-the-names-instead.md` | [Globals and constants](../decompiling.md#globals-and-constants-data) |
| `2026-11-25-1200-a-class-templates-in-class-member-calling-another-templates-member-waits-to-the-end-of-the-unit-and-libgtasas-dwarf-has-those-bodies-after-the-classes.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-25-1300-vc6-a-static-referred-to-once-is-always-offered-and-one-referred-to-twice-only-under-175.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-25-1302-a-scheduler-region-count-is-paid-by-single-bracket-pairs-anywhere-ahead-of-the-cut.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-25-1407-a-code-less-tests-spelling-class-decides-which-c2-passes-it-reaches-a-literal-a-known-variable-or-a-threaded-repeat.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-25-1407-a-late-temporarys-number-is-32-times-the-pools-opened-before-the-late-pass-plus-the-late-temporaries-before-it-so-a-dead-block-in-a-big-function-moves-only-pools.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-25-1407-a-loops-exit-flow-is-split-evenly-over-its-exits-so-a-return-in-the-body-makes-it-hotter-than-a-flag-and-break.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-25-1407-a-register-parameters-home-slot-is-live-through-the-loop-that-holds-its-first-il-reference.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-25-1407-a-split-member-is-numbered-at-its-first-direct-read-in-the-callers-il-and-reads-through-inline-operators-dont-count.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-25-1407-a-switch-on-a-byte-read-once-into-a-local-keeps-the-address-separate-where-a-switch-on-the-pointer-folds-the-base-into-the-load.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-25-1407-a-vc6-re-read-forced-by-aliasing-keeps-its-address-temporary-so-only-volatile-gives-a-read-a-rank-of-its-own.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-25-1407-an-inlined-rwfastrealtouint32-is-an-asm-block-so-vc6-treats-it-as-a-call-for-memory-and-the-x87-stack.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-25-1407-an-objects-rdata-copies-of-a-headers-static-const-aggregates-keep-their-order-under-ld-and-link-alike-so-emulate-order-cant-move-one.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-25-1407-c2s-numbers-can-be-replayed-from-one-hooked-log-so-a-count-pads-window-can-be-predicted-before-compiling-a-form.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-25-1407-d3d9rasterclear-generics-per-row-re-read-of-pixels-is-cl-13-aliasing-and-its-volatile-buys-the-register-for-zero.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-25-1407-no-code-less-test-changes-register-priority-a-blocks-colouring-weight-is-1-shifted-by-its-loop-depth-not-the-inliners-frequency.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-25-1407-swap-only-a-code-less-tests-class-to-find-which-pass-it-steers.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-25-1407-vc6-has-no-type-based-aliasing-so-any-pointer-or-global-store-struct-copy-call-or-asm-block-makes-later-pointer-reads-load-again.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-25-1407-vc6-strips-a-bracket-or-cast-round-a-bare-pointer-read-before-the-late-operand-sort-so-its-rank-is-the-pointers-symbol-number-mod-8.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-25-1407-vc6s-camerasync-region-count-needs-a-paren-node-between-each-products-fmul-and-its-store-and-no-single-readable-pair-sits-there.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-25-1428-a-precompiled-inline-holds-its-caller-when-its-offset-in-the-creators-il-is-past-the-callers-offset-in-the-units.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-25-1535-a-units-emission-order-is-its-il-records-in-order-held-on-a-late-pch-inline-a-later-or-held-own-record-or-an-implicit-member-first-used-there-except-in-a-call-cycle.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-25-1543-a-dead-store-to-a-local-whose-address-escapes-survives-only-when-a-call-can-follow-it-in-the-locals-scope-so-a-surviving-one-is-that-locals-own-assignment.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-25-1543-a-declaration-androids-own-first-draft-makes-in-the-same-file-is-at-home-there-so-date-both-sides-with-git-log-l-before-tagging-it.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-25-1543-a-guarded-do-while-gets-a-for-loops-numbers-but-not-its-down-counter.md` | [Loops](../decompiling.md#loops-loops) |
| `2026-11-25-1543-a-precompiled-inline-is-expanded-into-a-recursive-caller-where-the-same-body-read-as-text-is-not.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-25-1543-a-stand-ins-signature-is-read-from-the-exes-call-sites-so-fix-the-home-declaration-and-price-the-dropped-parameters-in-the-fragile-units.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-25-1543-a-volatile-read-at-a-call-can-buy-a-register-permutation-by-taking-a-long-ranges-reference-out-of-a-block-which-lowers-another-ranges-priority.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-25-1543-an-expression-written-twice-that-c2-merges-adds-early-temporaries-and-leaves-no-code-so-it-moves-every-late-number-by-whole-pools-only.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-25-1543-an-inline-budget-that-fits-shows-a-shared-start-was-out-of-line-but-not-how-many-functions-it-was-or-what-they-return.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-25-1543-an-inline-call-statement-with-an-unused-result-holds-one-early-temporary-from-the-import-to-its-own-expansion.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-25-1543-androids-needed-here-redeclaration-at-its-own-place-is-a-backed-count-payment-and-between-two-keys-it-moves-only-the-later-ones.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-25-1543-cl-folds-a-mask-under-a-narrower-consumer-only-within-one-expression-so-a-named-value-with-two-consumers-keeps-it.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-25-1543-printmaps-probe-moves-the-crects-t-numbers-as-its-early-temporary-wins-pool-1024-from-the-locals-so-read-the-t-numbers-before-calling-a-probe-no-numbering.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-25-1543-replays-case-5-probe-is-two-probes-a-dead-getslot-numbered-in-any-class-and-two-pools-of-class-v-terms.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-25-1543-single-bracket-pairs-that-pay-a-scheduler-count-are-plain-code-and-only-nodes-ahead-of-the-cut-in-stream-order-count.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-25-1543-vc6-homes-the-struct-member-defined-first-of-two-live-across-a-test-unless-its-also-live-past-the-join.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-25-1543-vc6-orders-same-size-locals-by-memory-references-so-one-members-frame-home-can-reorder-the-whole-frame.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-25-1543-vc6-pushes-callee-saved-registers-after-an-early-return-in-written-out-code-too-so-only-labels-argument-order-t-parameters-and-frame-regions-show-an-expanded-copy.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-25-1706-a-dwarf-only-declaration-nothing-defines-can-be-left-out-to-widen-a-room-as-well-as-put-in-to-pay-for-a-move.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-25-1706-a-unit-whose-keys-sit-in-two-groups-has-a-two-dimensional-count-map-so-sweep-a-shift-of-the-later-group-alone-before-calling-it-out-of-room.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-25-1722-a-float-loop-with-as-many-indirect-loads-as-stores-stays-rolled-so-a-bound-read-through-the-pointer-can-replace-an-indexed-constant-store.md` | [Loops](../decompiling.md#loops-loops) |
| `2026-11-25-1842-clang-puts-a-member-reads-row-at-the-member-names-column-for-an-array-element-as-for-a-pointer-so-the-operands-length-not-a-bracket-tells-the-spellings-apart.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-25-1845-a-backed-precompiled-header-payment-is-a-home-move-into-it-of-something-pc-has-paid-down-with-declarations-nothing-defines.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-25-1846-a-headers-bss-effect-needs-its-inline-bodies-in-the-pch-so-a-precompiled-class-whose-bodies-each-unit-parses-breaks-the-bss-as-if-the-header-were-out.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-25-1846-no-way-of-making-or-using-the-precompiled-header-frees-the-seventeen-units-without-freeing-the-originals-holds-elsewhere-as-both-lie-on-one-axis.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-25-2232-a-vc6-scheduler-count-in-rw-code-can-come-from-the-brackets-libgtasas-columns-place-with-the-sdks-own-macros.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-25-2234-a-casts-place-inside-a-sum-pinned-by-libgtasas-columns-can-give-the-late-numbering-a-dead-block-stood-in-for.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-25-2255-a-call-result-forwarded-into-a-sum-can-be-the-leas-index-when-the-sums-other-operand-is-the-variable-it-assigns.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-25-2256-a-matrixs-translation-read-through-its-members-numbers-them-where-gettranslate-doesnt-and-the-columns-tell-the-two-apart.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-26-0033-a-column-fit-can-prove-androids-text-is-the-originals-so-an-rdata-order-that-needs-another-read-is-the-precompiled-headers-not-the-sources.md` | [Globals and constants](../decompiling.md#globals-and-constants-data) |
| `2026-11-26-0033-a-folded-flag-test-can-be-the-originals-test-of-a-flag-it-sets-in-both-arms-and-libgtasas-line-0-stores-show-it.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-26-0033-a-run-of-declaration-less-lines-in-a-classs-dwarf-in-its-groups-order-is-where-mobile-dropped-members-and-pcs-copy-order-confirms-it.md` | [Classes, vtables and exception handling](../decompiling.md#classes-vtables-and-exception-handling-classes) |
| `2026-11-26-0033-a-whole-clean-up-on-one-libgtasa-row-at-its-statement-start-is-a-macro-and-one-used-at-every-exit-carries-null-checks-that-fold.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-26-0033-check-a-cast-moved-to-fit-libgtasas-columns-by-running-every-operand-value-through-both-forms.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-26-0033-libgtasas-columns-pin-a-brackets-position-never-a-count-so-fit-a-one-pair-whitespace-padded-form-before-calling-a-count-backed.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-26-0033-the-originals-text-can-be-rebuilt-from-libgtasas-line-and-column-table-fit-candidates-with-colfit-then-test-the-fitting-text-under-cl-13.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-26-0033-vc6-grouping-a-sums-first-two-terms-in-the-statement-that-makes-an-address-temporary-renumbers-it-so-a-plain-bracket-can-replace-a-volatile-rank-read.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-26-0033-where-r15c-puts-each-constructs-row-the-column-conventions-round-4-calibrated.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-26-0159-vc6-cross-jumps-into-a-do-while-0-statement-macros-copy-so-the-sdks-macro-start-stop-picks-which-arms-check-survives.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-26-0320-a-bracket-is-honest-as-one-pair-or-as-the-sdks-own-macro-text-and-a-pad-only-when-nested-or-counted-whatever-the-bytes-need.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-26-0320-a-call-to-a-later-defined-function-holds-its-caller-even-when-the-callee-compiles-to-nothing-and-libgtasas-definition-order-places-what-the-emission-model-cant.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-26-0320-a-reversed-line-0-row-means-androids-text-writes-an-exit-in-more-places-than-the-original-and-line-0-epilogues-mean-another-return-structure.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-26-0320-check-that-a-pr-claiming-a-decompiling-md-correction-actually-changed-decompiling-md.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-26-0320-compare-the-inline-lists-of-pcs-own-text-and-libgtasa-an-inline-only-libgtasa-has-on-a-line-with-rowless-neighbours-is-an-operator-the-original-used.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-26-0320-vc6-ranks-a-product-by-its-operands-classes-and-where-no-natural-order-bracketing-ranks-a-sums-terms-right-only-term-order-can.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-26-0320-vc6s-cross-jumper-keeps-the-later-arms-copy-once-that-copy-is-inside-a-do-while-0-so-only-the-deciding-arms-wrapper-matters.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-26-1001-a-definition-order-that-fits-link7s-score-against-libgtasa-and-pcs-own-copy-evidence-must-say-so-in-its-comment.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-26-1001-a-local-that-steers-the-compiler-is-readable-when-it-is-used-names-something-real-and-carries-every-relevant-use.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-26-1001-ccolsphere-and-ccolpoint-declare-no-constructor-the-implicit-ones-give-the-same-bytes-and-guards-and-the-originals-emission-order.md` | [Classes, vtables and exception handling](../decompiling.md#classes-vtables-and-exception-handling-classes) |
| `2026-11-26-1001-cl-13s-holds-forward-calls-hold-callers-an-implicit-member-holds-its-first-user-once-per-constructor-link-and-pass-mates-come-out-in-definition-order.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-26-1001-colfits-macro-hint-on-an-assignment-is-a-compound-assignment-a-qualified-callees-row-sits-at-its-start-and-constant-operands-leave-no-row.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-26-1001-the-originals-inline-copies-and-function-static-guards-show-its-emission-passes-where-link7-scores-neither.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-26-1001-vc6-a-named-copy-of-a-value-changed-in-place-moves-colour-priorities-the-x87-home-is-a-stack-slot-decision-and-locals-have-scheduler-node-costs.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-26-1001-vc6-numbers-locals-by-first-use-ranks-an-early-offset-read-by-its-symbols-index-and-renumbers-unevenly-across-block-scoped-declarations.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-26-1438-a-header-inline-body-goes-where-the-originals-copies-put-it-and-one-the-count-keeps-out-of-its-header-is-tagged-but-check-androids-provenance-first.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-26-1438-a-pair-that-contains-another-isnt-nested-so-single-plain-pairs-each-needed-alone-pass-the-bracket-standard-even-where-the-columns-rule-them-out.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-26-1438-a-units-header-inline-copies-inside-its-own-run-give-the-originals-include-order-and-androids-include-lists-dont.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-26-1438-cl-13-numbers-locals-by-first-use-as-vc6-does-but-a-block-scope-renumbers-nothing-a-named-copy-is-propagated-away-and-only-import-time-il-moves-split-members.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-26-1438-cl-13-writes-a-vtable-next-to-the-first-function-that-stores-it-so-an-in-class-constructor-can-misplace-a-whole-rdata-run.md` | [Classes, vtables and exception handling](../decompiling.md#classes-vtables-and-exception-handling-classes) |
| `2026-11-26-1438-cl-13s-cross-jumper-ignores-a-do-while-0-unlike-vc6s-so-only-where-a-jump-is-written-threaded-or-starts-decides-the-kept-copy.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-26-1438-link7s-bytes-in-place-are-cumulative-so-two-wrong-sizes-can-cancel-and-the-object-count-is-the-honest-measure.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-26-1438-the-maintainers-rulings-of-2026-11-26-fakematch-issues-close-only-when-no-tag-is-left-2167s-statics-are-readable-and-script9-was-built-with-the-pch.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-26-1438-the-originals-precompiled-inline-copies-fit-one-pch-order-but-ours-cant-take-all-of-it-because-our-units-il-is-shorter.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-26-1438-under-yu-a-units-own-static-consts-come-out-in-definition-order-and-precompiled-ones-after-them-in-reverse-of-first-reference.md` | [Globals and constants](../decompiling.md#globals-and-constants-data) |
| `2026-11-26-1438-vc6-leaves-no-copy-of-a-static-it-expands-at-every-call-and-cl-13-always-leaves-one.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-26-1438-what-each-readable-construct-costs-cl-13s-scheduler-and-temporaries-and-where-a-brackets-temporaries-are-made.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-26-1812-a-count-payment-adds-only-what-pc-has-and-may-remove-a-dwarf-declared-member-pc-lacks-though-the-original-probably-had-it-as-an-unused-inline.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-26-1812-a-function-the-original-also-held-with-pass-mates-on-both-sides-in-our-order-and-libgtasas-has-no-definition-order-lever.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-26-1812-a-header-edit-moves-only-the-count-keys-that-see-it-so-measure-each-key-with-cwprobe-instead-of-assuming-every-reader-shifts-alike.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-26-1812-a-header-inline-waits-on-a-precompiled-one-by-the-units-il-offset-gap-not-because-its-header-is-the-first-with-bodies-so-measure-the-gap-before-moving-an-include.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-26-1812-a-units-head-copies-of-its-own-classes-inlines-give-the-originals-member-order-inside-the-class-where-libgtasa-and-pc-can-differ.md` | [Classes, vtables and exception handling](../decompiling.md#classes-vtables-and-exception-handling-classes) |
| `2026-11-26-1812-inlining-an-own-function-defined-later-in-the-file-makes-the-caller-wait-as-calling-it-does.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-26-1812-the-original-held-cvector-magnitude-too-its-only-copy-4082c0-is-late-in-streamings-run-so-freeing-it-would-misplace-its-110-callers.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-26-1812-the-originals-requestmodel-calls-requesttxd-and-no-streaming-h-placement-of-a-precompiled-body-comes-after-a-caller-defined-after-the-whole-pch.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-27-0130-a-dead-store-that-keeps-a-value-a-variables-definition-is-told-from-a-numbering-probe-by-sweeping-the-numbering-with-and-without-it.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-27-0130-a-function-with-no-code-can-be-held-by-its-dead-il-and-libgtasas-code-less-line-ranges-and-dwarf-kept-locals-show-where-the-original-compiled-code-out.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-27-0130-a-merge-isnt-a-ruling-so-check-the-rulings-text-before-citing-a-merged-pr-as-precedent-for-a-tag-class.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-27-0130-before-calling-a-function-held-in-the-original-try-plain-forms-that-reach-what-libgtasa-inlined-there-or-a-late-header-helper-and-take-own-inline-from-pcs-cpp-not-dw-at-inline.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-27-0130-canbedeleteds-switch-is-its-own-not-an-inlined-helpers-and-a-return-true-after-the-switch-gives-the-originals-layout.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-27-0130-cl-13-charges-a-read-to-the-variable-it-names-after-copy-propagation-so-reading-a-global-instead-of-its-fresh-local-copy-lowers-the-locals-colour-priority-with-the-same-code.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-27-0130-cl-13-drops-a-dead-blocks-string-literals-unless-its-flag-is-a-global-and-libgtasas-dwarf-keeps-a-const-0-local-flag-so-look-there-for-a-compiled-out-block.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-27-0130-cl-13-early-temporaries-removed-in-the-import-walk-move-later-pools-so-a-pointer-local-for-a-repeated-plain-array-index-is-a-readable-numbering-lever.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-27-0130-class-k-needs-proof-in-the-functions-own-bytes-or-a-use-only-emitted-artifact-and-emission-order-alone-isnt-that-proof-as-k-is-written.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-27-0130-the-first-child-constructor-a-unit-parses-is-the-first-user-of-the-bases-implicit-destructor-so-the-originals-late-copies-give-the-headers-class-order.md` | [Classes, vtables and exception handling](../decompiling.md#classes-vtables-and-exception-handling-classes) |
| `2026-11-27-0130-vc6-count-scheduler-nodes-per-half-ahead-of-each-cut-and-an-address-temporarys-number-moves-by-one-per-statement-or-pair-ahead-of-the-vectors-first-read.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-27-0447-cl-13-ranks-a-memory-operand-by-its-symbols-rank-shifted-left-8-and-a-product-by-the-higher-plus-twice-the-lower-plus-48-and-pointer-locals-only-take-early-temporaries-away.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-27-0447-cl-13-rewrites-a-loops-entry-test-onto-a-copys-source-only-when-the-source-is-a-parameter-an-inlined-helpers-parameter-or-a-global-copy-used-again-outside-its-block.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-27-0447-cl-13-scores-an-already-compiled-callee-on-its-cost-and-always-inlines-one-not-yet-compiled-so-in-a-call-cycle-compile-order-decides-requesttxds-call.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-27-0447-comparing-a-functions-locals-with-libgtasas-dwarf-checks-a-numbering-pad-and-pad-names-are-member-names-while-const-0-loop-counters-are-clang-5-artefacts.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-27-0447-crope-updates-x-members-are-numbered-by-the-inliner-at-operator-minus-equals-and-operator-minus-and-a-c2sim-replay-shows-no-backed-form-pays-both-of-its-sites.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-27-0447-libgtasas-definition-order-gives-wanteds-whole-emission-run-pass-by-pass-the-originals-cpool-templates-are-in-streamings-unit-end-batch-and-one-function-stays-unexplained.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-27-0447-vc6-decides-whether-a-float-stays-on-the-x87-stack-from-the-last-use-flags-of-the-optimisers-final-liveness-pass-and-tracks-struct-members-by-a-byte-of-their-own.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-27-0447-vc6-weighs-a-block-by-its-loop-depth-times-the-ranges-it-references-and-once-the-blocks-code-is-fixed-only-three-kinds-of-change-keep-the-bytes.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-27-0447-vc6s-statement-position-lever-reaches-only-a-commutative-operand-order-decided-by-temporary-numbers-mod-4-so-check-the-log-before-sweeping.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-27-0612-a-called-empty-inline-is-never-byte-neutral-in-cl-13-as-it-leaves-a-copy-the-original-may-lack-so-gate-inline-changes-on-link7s-text-bytes-and-objects-at-address.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-27-0612-a-fakematch-comment-is-a-claim-about-the-mechanism-so-rewrite-it-when-the-model-changes-and-audit-the-rewrite-like-code.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-27-0612-asm-data-left-after-a-class-k-change-can-move-without-a-header-change-an-unread-array-leaves-its-sections-alignment-to-the-previous-row-and-guid-null-is-written-by-hand.md` | [Globals and constants](../decompiling.md#globals-and-constants-data) |
| `2026-11-27-0612-cl-13-an-inlined-functions-return-shape-changes-its-callers-numbering-as-if-return-true-return-false-gives-each-copy-a-return-local-and-one-return-a-c2-temporary.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-27-0612-find-l-or-grep-r-on-deps-follows-wines-z-drive-to-the-whole-filesystem-so-search-each-sdk-directly-and-never-deps-wine.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-27-0612-vc6-copies-the-epilogue-into-each-final-arm-so-returning-a-pointer-in-every-arm-adds-a-colouring-use-per-block-with-the-same-code.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-27-0958-cl-13-writes-a-units-file-scope-data-in-reverse-definition-order-and-a-functions-literals-with-the-function-so-rdata-order-is-evidence-for-emission-order.md` | [Globals and constants](../decompiling.md#globals-and-constants-data) |
| `2026-11-27-0958-cl-13-writes-an-implicit-members-copy-at-its-first-users-slot-and-holds-the-user-and-a-classs-virtual-inlines-after-the-first-vtable-store-in-body-order.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-27-0958-cl-13-writes-an-inlines-copy-where-its-body-is-parsed-so-definition-order-decides-and-every-called-inline-gets-one.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-27-0958-cl-13-writes-class-template-copies-at-the-units-end-classes-in-the-order-their-complete-type-is-first-needed-members-in-declaration-order.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-27-0958-inline-copies-are-link-7s-hidden-order-21-own-functions-against-about-1076-copies-and-copy-order-changes-no-bytes-so-only-seq3-sees-it.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-27-0958-libgtasa-records-no-include-order-so-the-originals-copy-order-is-the-evidence-a-header-pair-wrong-in-every-unit-is-an-include-inside-a-header-and-in-one-unit-a-cpp-include.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-27-0958-read-every-dwarf-declaration-of-a-class-not-just-its-entry-as-179-member-lines-sit-outside-it.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-27-0958-three-identical-unread-tables-in-three-units-data-are-a-headers-static-table-and-cl-13-writes-a-units-constants-in-first-declaration-order.md` | [Globals and constants](../decompiling.md#globals-and-constants-data) |
| `2026-11-27-0958-two-wrong-offsets-that-cancel-pass-bytes-in-place-so-measure-link-7-per-commit-and-expect-a-right-fix-to-look-like-a-regression.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-27-0958-vc6-lays-out-je-ret-jmp-next-as-jne-next-and-a-copy-of-the-return-block-so-an-early-return-flips-a-tests-polarity-but-cant-give-a-jump-to-another-label.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-27-1141-an-own-stub-among-the-originals-inline-copies-is-a-header-inline-copy-not-a-precompiled-merge.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-27-1142-a-precompiled-copys-place-in-the-original-bounds-its-pch-offset-by-the-units-records-around-it-and-no-list-meets-every-units-bounds.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-27-1301-a-pgrep-f-wait-loop-never-ends-as-it-matches-its-own-shells-command-line-so-wait-on-a-captured-pid.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-27-1301-cl-13s-later-passes-walk-held-items-in-definition-order-so-a-later-passs-clone-run-gives-the-headers-class-order-and-a-held-g-gives-its-constructors-place.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-27-1301-compiling-each-yu-unit-without-the-pch-makes-280-of-352-worse-so-the-original-used-yu-across-the-game-and-only-two-units-improve.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-27-1301-inside-one-function-cl-13-writes-its-new-literals-in-descending-order-of-first-reference-so-aeweathers-rdata-is-function-order-not-literal-order.md` | [Globals and constants](../decompiling.md#globals-and-constants-data) |
| `2026-11-27-1301-pay-a-count-window-by-giving-back-an-earlier-prs-payment-declarations-first-price-with-il-dump-and-measure-the-room-the-trade-spends.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-27-1330-a-stub-at-a-header-inlines-place-is-named-by-the-dwarfs-declaration-lines-and-its-use-by-a-no-location-local.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-27-1530-cl-13-writes-a-class-templates-copies-in-rounds-each-rounds-in-class-bodies-ahead-of-its-after-class-bodies-so-where-a-body-is-decides-its-place.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-27-1648-a-claim-on-a-file-names-which-kinds-of-lines-it-covers-or-two-claims-overlap-by-silence.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-27-1648-a-cpp-written-in-the-exes-emitted-order-makes-cl-13-hold-other-functions-than-the-original-so-put-its-definitions-in-libgtasas-dwarf-order.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-27-1648-a-stubs-identity-and-use-can-come-from-both-binaries-literals-and-eventhandlers-4b8760-is-getmaxbloodpoolradius-held-by-a-three-part-rdata-knot.md` | [What the code does](../decompiling.md#what-the-code-does-game) |
| `2026-11-27-1648-a-vtable-group-with-an-inline-constructor-is-anchored-where-its-class-is-declared-so-no-cpp-construction-order-moves-it-only-include-order.md` | [Classes, vtables and exception handling](../decompiling.md#classes-vtables-and-exception-handling-classes) |
| `2026-11-27-1648-a-wait-loop-on-a-line-a-job-never-prints-polls-on-after-the-job-ends-so-wait-on-the-job-and-check-the-pattern-against-its-output-first.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-27-1648-cl-13-gathers-an-overload-set-at-its-first-declarations-vtable-slot-in-reverse-declaration-order-but-writes-the-copies-in-declaration-order.md` | [Classes, vtables and exception handling](../decompiling.md#classes-vtables-and-exception-handling-classes) |
| `2026-11-27-1648-count-the-copies-left-by-cause-and-by-owner-so-the-unclaimed-causes-and-the-next-leads-show.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-27-1648-upward-count-room-is-the-scarce-direction-so-price-a-precompiled-header-change-against-the-0-1-3-shifts-and-the-payment-menu.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-27-1700-a-byte-identical-copy-nothing-calls-by-name-is-misnamed-not-misplaced-so-name-it-by-cls-emission-order.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-27-1736-the-precompiled-copies-bounds-are-the-units-il-not-the-pchs-so-no-pch-content-change-meets-more-than-half-of-them.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-27-1738-libgtasa-cannot-see-a-call-to-an-empty-inline-or-a-virtual-call-on-this-in-a-constructor.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-27-1923-a-header-whose-precompiled-copies-lead-every-object-gives-only-lower-bounds-so-a-units-fitted-shift-is-a-minimum-not-its-il-difference.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-27-2129-a-declaration-at-the-class-end-gives-a-body-after-the-class-its-copy-order-in-a-plain-class-but-not-in-a-class-template.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-27-2129-a-header-body-that-libgtasas-dwarf-and-android-define-in-the-cpp-goes-there-and-takes-its-symbols-out-of-every-other-reader.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-27-2129-accessors-nothing-calls-whose-copies-sit-in-their-classs-run-are-header-inline-copies-so-write-them-in-class-and-call-them.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-27-2129-cl-13-writes-an-implicit-destructors-copy-at-the-first-global-of-its-type-and-a-constructor-needing-a-generated-helper-waits-to-the-end-of-pass-1.md` | [Classes, vtables and exception handling](../decompiling.md#classes-vtables-and-exception-handling-classes) |
| `2026-11-27-2129-most-include-order-copies-left-cant-move-by-include-lines-alone-so-predict-each-move-with-the-include-model-and-compile-only-its-best.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-27-2129-the-originals-precompiled-header-had-the-maths-and-animation-headers-early-and-timer-streaming-and-cutscenemgr-late-and-an-added-include-line-can-rebuild-that-order.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-28-0151-a-header-body-moved-to-its-cpp-takes-its-symbols-from-every-reader-so-each-move-frees-count-room-and-shifts-it-between-units.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-28-0151-eventhandlers-and-aeweathers-rdata-knot-came-undone-in-two-steps-and-the-right-first-step-dropped-main-to-75-percent.md` | [Globals and constants](../decompiling.md#globals-and-constants-data) |
| `2026-11-28-0151-libgtasas-symbol-binding-decides-a-cpp-definitions-inline-spelling-a-strong-t-symbol-is-a-plain-definition-and-a-weak-w-one-an-inline.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-28-0151-link7s-text-in-place-can-count-a-mov-eax-imm-ret-with-another-immediate-as-equal-as-both-immediates-read-as-branches-into-the-image.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-28-0151-two-prs-that-each-pass-can-break-a-count-window-together-so-predict-the-pair-from-one-prs-shift-and-the-others-map.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-28-0514-a-new-sdk-under-deps-has-to-reach-the-main-checkout-and-every-worktree-or-their-builds-fail-at-its-first-include-once-the-pr-merges.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-28-0514-a-reader-that-includes-a-header-itself-ahead-of-the-one-under-test-agrees-with-any-order-so-only-a-reader-that-gets-it-through-that-header-is-evidence.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-28-0514-a-strict-text-check-compares-each-function-at-its-own-address-byte-for-byte-with-pointers-resolved-by-name-and-catches-identical-getters-of-a-shifted-block-counted-in-place.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-28-0514-an-include-move-can-reorder-the-copies-link-discards-in-objects-that-dont-keep-them-so-the-image-shows-nothing-and-only-a-per-object-compare-sees-it.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-28-0514-events-hs-place-in-eventhandler-cpp-and-its-own-tail-follow-the-originals-copy-runs-and-three-include-prs-took-seq3-from-424-to-342.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-28-0533-cpx-a-g-that-waits-comes-out-at-the-end-of-pass-1-ahead-of-the-held-functions-so-own-functions-after-it-in-the-original-were-held.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-28-0533-cpx-a-virtual-inline-after-the-anchors-other-virtuals-in-the-original-had-its-body-after-the-functions-ahead-of-it-and-a-template-used-only-by-held-functions-comes-out-ahead-of-them.md` | [Classes, vtables and exception handling](../decompiling.md#classes-vtables-and-exception-handling-classes) |
| `2026-11-28-0933-a-header-that-includes-another-only-for-an-in-class-body-puts-that-headers-copies-ahead-in-every-reader-so-moving-the-body-to-its-cpp-breaks-the-chain-and-places-the-copies.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-28-0933-a-precompiled-copy-written-at-its-first-users-place-backs-the-include-that-brings-that-user-and-cwprobe-maps-identical-at-all-64-shifts-show-no-hidden-payment.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-28-0933-a-same-bytes-form-that-only-moves-a-hold-is-a-steering-choice-not-the-case-where-pcs-bytes-accept-only-one-form.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-28-0933-an-include-block-placed-by-a-count-sweep-is-honest-but-not-evidence-of-the-originals-place-so-whether-it-is-steering-is-the-maintainers-call.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-28-0933-cen7s-census-by-cause-162-of-the-379-copies-left-wait-on-the-maintainer-and-89-unclaimed-need-no-symbol.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-28-1157-a-held-body-holds-every-body-that-inlines-it-so-caesound-holds-each-audio-entity-constructor-and-a-destructor-that-only-calls-doesnt-wait.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-28-1157-an-include-that-no-pc-inline-body-dereferences-can-be-a-mobile-only-edit-so-check-which-bodies-libgtasas-dwarf-inlines-its-members-from.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-28-1157-fluffs-and-weaponinfos-first-records-sit-below-the-pchs-0x438-reserve-so-no-pch-that-holds-cvector-or-cmatrix-keeps-them-in-pass-1.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-28-1157-hld5s-whole-program-hold-predictor-p-f-s-puts-our-order-right-but-for-1697-of-24810-functions-and-a-call-to-a-waiting-out-of-line-function-waits-too.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-28-1157-inv-py-lists-a-classs-inline-copies-written-in-the-reverse-of-the-originals-order-and-checks-each-pair-against-libgtasas-dwarf.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-28-1157-libgtasas-definition-dies-say-where-a-body-sits-apart-from-where-its-declared-and-most-pairs-with-no-single-dwarf-line-were-overloads-or-folded-constructors.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-28-1540-a-cost-on-the-gap-between-two-count-keys-cant-be-paid-by-a-header-declaration-which-moves-every-key-alike-so-the-payment-has-to-be-real-symbols-between-them.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-28-1540-a-template-clone-that-calls-a-setter-waits-for-the-setters-copy-and-libgtasas-inlined-frames-say-whether-the-original-called-it-or-assigned-the-member.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-28-1540-an-il-line-record-takes-one-byte-of-line-below-line-128-and-three-from-128-on-so-a-pch-gap-hold-depends-on-the-files-line-numbers-not-only-its-order.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-28-1540-build-pch-keeps-three-pch-files-per-header-digest-and-the-od-one-is-written-last-so-name-the-o2-one-by-pch-path-and-read-waits-py-as-gaps.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-28-1540-moving-a-global-past-a-function-renumbers-its-static-guard-so-rename-the-config-data-row-and-check-it-with-reorder-pys-renames.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-28-1540-one-16-byte-copy-out-of-place-shifted-155-camera-functions-by-0x10-so-rank-a-misplaced-copy-by-the-span-it-shifts-not-its-size.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-28-1540-since-the-12-43z-ruling-an-include-line-placed-by-the-originals-copy-run-goes-in-untagged-with-a-comment-and-libgtasas-file-tables-cant-place-one.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-28-1901-a-payment-of-real-declarations-is-paid-in-every-window-the-header-reaches-so-it-moves-other-units-rooms-and-can-block-later-payments.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-28-1901-a-precompiled-header-change-reopens-the-holds-it-moves-so-re-read-the-units-whose-gaps-it-crossed-and-their-backed-orders.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-28-1901-a-second-maths-free-pch-for-17-units-measured-in-process-with-a-control-gains-24-copies-and-24-kb-of-image-and-is-the-maintainers-build-decision.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-28-1901-an-include-line-is-copies-only-when-the-originals-run-has-that-headers-own-copies-there-and-il-only-when-it-is-there-for-byte-room.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-28-1901-seq3s-28-in-four-rpworld-objects-are-repeated-asm-labels-colliding-in-its-name-map-not-copies-out-of-order.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-28-1901-under-yu-a-units-function-order-depends-only-on-what-the-pch-holds-and-yu-itself-decides-the-bss-so-adding-units-to-no-pch-units-loses-their-bss.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-29-0217-a-hold-fixed-by-a-precompiled-offset-has-a-margin-in-bytes-so-list-each-margin-and-the-precompiled-header-changes-that-would-cross-it-before-measuring-one.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-29-0217-a-stub-defined-between-two-include-lines-comes-out-between-those-headers-copies-so-the-originals-run-places-it-and-three-places-are-bound-by-gates-not-evidence.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-29-0217-an-rdata-object-off-its-address-is-usually-copies-out-of-order-as-literals-and-vtables-follow-their-first-users-copy-and-link-7s-rdata-bytes-in-place-hide-a-swap-of-pointers.md` | [Globals and constants](../decompiling.md#globals-and-constants-data) |
| `2026-11-29-0217-cl-13-holds-the-first-precompiled-call-cycle-partner-a-function-references-so-a-held-partners-copy-says-which-reference-came-first-and-requestanimations-needs-an-invented-one.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-29-0217-copies-held-in-the-original-by-no-text-of-their-unit-say-the-originals-precompiled-header-held-other-bodies-for-those-units-and-no-single-list-change-reproduces-it.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-29-0217-link-7-image-bytes-follow-the-copy-each-objects-shift-starts-from-not-the-count-of-copies-so-rank-by-anchor-and-charge-refused-functions-to-the-callee.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-29-0217-the-rv-ruling-turns-a-placement-tag-into-a-note-only-where-mobile-has-no-trace-of-the-function-and-pcs-bytes-reject-every-precompiled-form.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-29-0628-a-compiler-generated-member-is-written-after-the-declaration-holding-its-first-user-h-is-one-helper-per-unit-and-a-call-to-a-held-inline-holds-its-caller-even-uninlined.md` | [Classes, vtables and exception handling](../decompiling.md#classes-vtables-and-exception-handling-classes) |
| `2026-11-29-0628-a-cross-audit-of-the-other-fleets-merged-prs-runs-each-squash-against-its-parent-and-reads-a-fitted-order-against-libgtasas-definition-lines.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-29-0628-the-callers-never-hold-a-precompiled-wrapper-only-its-own-il-can-so-no-text-of-pathfind-places-removepathregion-and-no-streaming-h-difference-explains-its-wait.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-29-0628-the-first-function-that-stores-a-vtable-anchors-its-group-of-inline-virtuals-in-definition-order-and-each-member-waits-by-its-own-key.md` | [Classes, vtables and exception handling](../decompiling.md#classes-vtables-and-exception-handling-classes) |
| `2026-11-29-0628-when-the-image-census-runs-out-of-unclaimed-work-split-it-by-what-would-move-each-byte-and-treat-proved-blocked-as-blocked-only-under-todays-rules.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-29-1046-a-copies-only-include-line-can-fit-short-of-exact-or-cost-image-bytes-through-the-rdata-section-order.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-29-1046-an-out-of-class-body-parsed-after-the-vtable-anchor-is-written-at-its-parse-place-so-a-trivial-virtual-ahead-of-a-waiting-g-was-defined-late-in-the-cpp.md` | [Classes, vtables and exception handling](../decompiling.md#classes-vtables-and-exception-handling-classes) |
| `2026-11-29-1046-libclang-tags-each-il-body-with-its-include-piece-so-the-predictor-searches-include-moves-and-finds-8-copies-only-ones-in-25234.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-29-1046-the-merged-order-predictor-gets-318-units-exact-and-its-search-of-every-backed-definition-order-finds-one-gain-which-a-count-window-blocks.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-29-1813-a-header-first-reached-through-a-parent-takes-the-parents-place-so-some-copy-runs-need-several-include-lines-moved-together-and-a-single-line-search-cant-see-them.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-29-1813-a-header-inlines-copy-moves-only-with-its-bodys-parse-place-or-a-hold-and-a-precompiled-getter-holds-an-in-class-caller-only-below-a-small-il-gap-so-handy-and-script12-have-no-source-form.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-29-1813-an-implicit-virtual-destructor-nothing-else-refers-to-is-written-right-after-g-and-a-waiting-anchor-brings-its-whole-group-so-sim4-predicts-our-order-but-for-116-of-25780.md` | [Classes, vtables and exception handling](../decompiling.md#classes-vtables-and-exception-handling-classes) |
| `2026-11-29-1813-cl-13-writes-every-template-instance-at-the-units-end-and-its-later-passes-walk-held-own-functions-and-instances-in-one-key-order-so-games-run-reads-as-passes-pcs-bodies-cant-hold.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
