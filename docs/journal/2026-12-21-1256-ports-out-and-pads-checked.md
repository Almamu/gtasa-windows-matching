# 2026-12-21: the ports' traces out, and every pad checked (ports)

The user's decision (2026-12-21): this repository only builds the original, so every trace of the ports goes. The
IDE projects' Normal|Win32 stays, as a non-matching build of the IDE's own compiler, with no port defines; the clang
builds go.

## Done

- **src/.** The blocks no matching build compiles, stripped with unifdef: `PLATFORM_LINUX`, `GTASA_PORT_NO_EAX`,
  `GTASA_PORT_NO_QUICKTIME`, `GTASA_PORT_USERTRACKS_FFMPEG`, `GTASA_PORT_IJG_JPEGLIB`, `GTASA_RENDER_SETS`, `__clang__`,
  `_WIN64`, `__aarch64__`, `__LP64__`, `_M_X64`, `__x86_64__` (16 files). The port-only headers `Arch64Serialize.h` and
  `portcpu.h` go, with Pools.h's unused `VEHICLE_POOL_SLOT_SIZE_64` and AEUserRadioTrackManager.cpp's `#undef` for
  modern.py's forced precompiled header; the ports' comments are trimmed to what the matching build needs.
- **IDE projects.** Normal|x64 goes everywhere (vs2025 by hand, the rest by gen-ide.py). Normal|Win32 defines
  `NONMATCHING` alone and links the game's own audio (EAX's DirectSound) in place of OpenAL Soft. GTA_PORT's C forms of
  RenderWare's three `.asm` files were already gone from src/, so Normal assembles them with the IDE's MASM
  (`BuildCustomizations\masm` in vs2010 and vs2025, `masm.rules` in vs2005). vs2005 loses `port\windows\vc8`, which
  no longer existed and which nothing needs.
- **Tools.** `modern.py`, `modernlink.py`, `modernx64.py`, `modernrender.py`, `vkspirv.py` and `release-notes.py` go,
  with what only they called (vc7.py's LLVM lookups, link7.py's `response_layout` and `library_order`, build.py's
  NONMATCHING resources) and linksymbols.py's ELF reading. fetch-deps.py, extract-deps.sh and package-deps.py drop
  D3DX 43, OpenAL Soft and FFmpeg.
- **Environment and vendored code.** `nix/linux-port-shell.nix` goes; ci-shell.nix loses its `modern` shell and
  devenv.nix lld-link, libglvnd, the Vulkan headers and shaderc. `thirdparty/khronos` and
  `thirdparty/vulkan-headers-1.4.357` go.
- **Docs.** `docs/linux-port.md` and `docs/macos-port.md`, README's Linux port and Releases sections, ide/README.md's
  x64, OpenAL/FFmpeg and modern-compiler sections, and the ports' passages of decompiling.md, third-party.md, ROADMAP and
  CONTRIBUTING.
- **Pads.** Every invented pad of src/ checked against what the compiler lays out on its own. AEAudioHardware.h's
  `_padDA9` was the compiler's own alignment and went. Outside replay.h the others are real storage or a size the struct
  needs, or libGTASA's own members (HeapBlockDesc's `pad`, script.h's `Pad`, CColPoint's `pad`/`pad2`). In replay.h
  three are needed for the layout and say so; the other twelve are the compiler's own gaps, but more than 8 of them gone
  and the exe no longer matches ([symptoms](../symptoms/2026-12-21-1228-explicit-pads-counted-by-the-build.md)), so
  they stay.

Checked: the matching build (`matches`), `gen-ide.py --check` and `check-build-tools.py` after each step.

## Learned

- **Normal|Win32 was broken before this.** It defined `GTA_PORT` for C forms that the earlier unifdef pass had already
  removed from src/, excluded RenderWare's `.asm` files, and linked OpenAL Soft, whose backend was in the removed
  `port/`. Normal now has what it needs, but it hasn't been built since: this machine has no Visual Studio.
- **Pads can be counted.** A pad the layout doesn't need can still be one the build needs: see the symptom file.

## Next

- Build Normal|Win32 in Visual Studio 2022 or 2026, vs2010 and vs2005 (MASM's settings for the three `.asm` files are
  the IDE's defaults).
- ~~`build.py --nonmatching --fixes`~~: done the same day, at the user's word that only the matching build matters
  here. `--fixes` goes from build.py and link7.py, with decompiling.md's Fixes section and third-party.md's SilentPatch
  section, `thirdparty/silentpatch`, src/'s `GTA_FIXES` comments (the SilentPatch ones keep the bug they describe as
  "PC's bug"), and `tools/build-scm.py` with README's scripts section (the fixed scripts, whose `scm/` submodules this
  repository no longer has).
