# Explicit pads the layout doesn't need can still be needed by the build

Family: classes

**Symptom:** a `uint8 _padN[...]` member sits where the compiler would leave the same gap anyway (before a 2- or
4-aligned member, or at the tail of a 4-aligned struct), and removing it keeps every offset and size, yet the exe stops
matching. In replay.h (2026-12-21), any 8 of the packets' 15 such pads could go and the build matched; any 9 or more, in
any combination, and it didn't. Keeping the line count, with a comment line in place of each pad, changed nothing: it's
the members, not the lines. replay.cpp's own functions all still matched (`try-func.py`), so the difference is elsewhere,
in a unit that includes replay.h: the same family as `CColPoint`'s missing `friend class CCarCtrl;` (a name more in every
unit that includes it, +1 on Stats.cpp's keys).

**Try:** build after removing a pad, even one the layout can't need. When the count matters, keep the explicit pads: they
are readable as they are, where keeping only some, to hold a count, would be a workaround. A pad that is the compiler's own
alignment and alone (AEAudioHardware.h's `_padDA9`, before a `DSCAPS`) went without a difference.
