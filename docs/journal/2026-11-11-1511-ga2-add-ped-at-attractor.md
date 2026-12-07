# ga2: CPopulation::AddPedAtAttractor

## Done

- `CPopulation::AddPedAtAttractor` (614210, sa_modern#245) matches with `vDiff.FromSubtract(effectPos, pPed->GetPosition())`
  where Android subtracts with `operator-`, which loaded the y difference first.

## Learned

- FromSubtract for a `-` turned the difference's load order round here, and not in IsApproachable (5ea220), whose
  difference is in a dot product
  (docs/decompiling.md (symptom 2026-11-11-1511, listed in docs/symptoms/README.md)).

## Left

- 5ea220 stays a draft: FromSubtract for `w` and DotProduct for the last dot product were 13 to 15 bytes off.
