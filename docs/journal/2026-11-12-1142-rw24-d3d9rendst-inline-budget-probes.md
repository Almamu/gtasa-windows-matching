# 2026-11-12: d3d9rendst.c's inline budget, measured (rw24)

No match. `_rwD3D9RenderStateOpen` (7fcac0) and `_rwD3D9RenderStateReset` (7fd100) inline more setter calls than the
original. Probing RwD3D9SetRenderState's size shows the two callers want different sizes, so their own source forms
differ from the original as well; notes in Open's comment.

**Learned**
- docs/decompiling.md (symptom 2026-11-12-1142, listed in docs/symptoms/README.md)

**Left**
- All three drafts (also `_rwD3D9RWSetRenderState`, 7fe420, not probed beyond the counts).
