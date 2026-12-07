# CGlass::CalcAlphaWithNormal, and more of the parentheses search (gc5)

**Done:** `CGlass::CalcAlphaWithNormal` (71acf0, sa_modern#305) matches with its last `DotProduct` call in parentheses, which
keeps LookDir.z on the x87 stack as the original does. Parentheses round a whole call are a FAKEMATCH (sa_modern#1763).

**Tried, left:** the search of the symptom of 2026-11-11-1714 (docs/symptoms/README.md)  on `CLines::RenderLineWithClipping` (6ff4f0, 23 bytes),
`FxManager_c::CalcFrustumInfo` (4a9140, 33), `CDarkel::DrawMessages` (43cec0, 3), `CGlass::BreakGlassPhysically`
(71cf50, 10) and `CColourSet::Interpolate` (55f870, 29) matched none.

**Next:** sa_modern#1763 suggests trying `DotProduct`'s return in parentheses in its header, as
the symptom of 2026-11-11-1435 (docs/symptoms/README.md)  did for two getters, with every user of it checked.
