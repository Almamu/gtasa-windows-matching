# 2026-11-21: symptoms from the audit, lever-set, data and single-return passes (doc13)

**Done:** went through the rules written down since doc12 (sa_modern#3659): aud11 sa_modern#3655, lev2 sa_modern#3656, wcf's fix of sa_modern#3645 (open),
cnr sa_modern#3660, datF sa_modern#3661 and aud12 sa_modern#3664. crN (sa_modern#3663) wrote its own file,
[an lea's base/index swap in a loop is a loop temporary's rank window](../symptoms/README.md),
which explains CastShadowEntityXY's nearest lever-set miss, so it's cited there, not repeated.

New files:

- floats: [a degree constant one ulp apart in PC and libGTASA was an expression](../symptoms/README.md) (wcf),
  [compare a row's first operator column with a never-bracketed sister row](../symptoms/README.md) (aud12);
- data: [a file static's DWARF declaration line gives the definition order where Android's text disagrees](../symptoms/README.md) (aud11, aud12),
  [a C global without a value is a common in cl 13](../symptoms/README.md) (datF),
  [an SDK static whose reader comes out with other registers is a global](../symptoms/README.md) (datF),
  [no definition puts a zero global after the header constants under /Yu](../symptoms/README.md) (datF),
  [libGTASA's DWARF keeps typedef names](../symptoms/README.md) (aud11);
- classes: [DW_AT_accessibility gives an undefined declaration's access section](../symptoms/README.md) (aud11);
- calls: [one unit has one inline body](../symptoms/README.md) (aud12, against lev2's CosTabel piece);
- tools: [a static member made const changes every reader's alias row](../symptoms/README.md) (aud11),
  [splice before reading a one-column offset as a macro](../symptoms/README.md) (cnr).

Extended rather than duplicated:
- 11-21-0118: file constants as `static TweakFloat` before their readers still come out as the file's own `.rdata`,
  so the `extern` device isn't needed (wcf; Stats.cpp's four blocks are a lead).
- 11-20-1028: cnr landed the single returns as class U notes, with GetDoorStatus's same-value default and
  CTaskComplexSequence::CreateNextSubTask's NULL arms.
- 11-20-1528: a DWARF block local backs the `else` (CanCopJoinPursuit, cnr).
- 11-21-0242: lev2's -1/+1 pair in CGarage::Update (equal net count isn't enough) and ParseToken's one carrying local.
- 11-21-0117: an untagged omission can stop being needed too (World's DWARF `Diff`, cnr).

**Learned:** three of the rules are about what one piece of evidence can and can't say: a site that matches with
either body chooses nothing, a class static's definition has no line to order it, and a hand count of columns misses
brackets and alignment that a splice reproduces. In each the fix was to look for the evidence that does decide (every
inline site, the file-scope globals' lines, a compiled splice) before landing or tagging.

**Next:** Stats.cpp's TweakFloat blocks as statics before their readers (needs `try-func.py --all`, 55a780);
TaskGoTo.cpp's `g_PedIkDiffDot`/`g_VehicleAtRestSqr` order (DWARF 63 < 65, unmeasured); Stats'
GetFatAndMuscleModifier single return with U arms once sa_modern#3645 lands.
