# IDE projects

Visual Studio solutions for building the game from the IDE (ROADMAP.md, Phase 3; sa_modern#3740, sa_modern#3739, sa_modern#4839). Each has two
configurations (the user's, 2026-12-02):

- **Matching** (Win32): the original's tools from `deps\` (cl 13 for the game, VC6
  SP5 for RenderWare, ML 7 and VS.NET 2002's LINK 7.0) make the compact and normal exes the repository is held to.
  In vs2025 and vs2010 MSBuild runs those tools itself, in parallel
  ([below](#vs2025-and-vs2010-msbuild-runs-the-original-tools-4821)), with no Python: the post-link patcher and
  the SecuROM pass are C programs it builds with the same tools; in vs2005
  VCBuild runs the same steps as custom build steps ([below](#vs2005-vcbuild-runs-the-same-steps-as-custom-build-steps-4821)),
  and VS.NET 2002 runs the same commands as custom build steps too, deps' cl 13 for the game and libjpeg
  ([below](#vsnet-2002-vs2002-3739)).
- **Normal** (Win32): the game built by the IDE's own compiler, as any Visual Studio project is: the source files,
  include folders, defines and libraries are in the project files, and Visual Studio compiles and links them itself.
  No Python, no build events, no custom build steps, nothing generated at build time. Build, get `gta_sa.exe`, debug
  it with its PDB. It defines `NONMATCHING` (every file's drafts), with `WIN32`, `_WINDOWS` and the `_CRT_*` and
  `_WINSOCK` deprecation silencers, and nothing else of the game's. It links the game's own libraries as the original
  does: EAX's DirectSound (`eax.lib` from `deps\eax-unified\lib`, `dsound.lib`), QuickTime 6's `qtmlClient.lib`, and
  D3DX from DirectX 9.0b (`deps\dx90bsdk`). RenderWare's three `.asm` files (`baprocfp.asm`, `x86matml.asm`,
  `x86matvc.asm`) are assembled by the IDE's own MASM (vs2025 and vs2010: `BuildCustomizations\masm.props` and
  `masm.targets`; vs2005: `masm.rules`).

| Folder | Open | For | Matching | Normal |
|---|---|---|---|---|
| `vs2025/` | `gtasa.sln` (`.vcxproj` projects) | Visual Studio 2012 and later: 2017, 2019, 2022, 2026 | MSBuild targets running deps\'s tools (`ide\matching.targets`) | the installed Visual Studio's own toolset and newest Windows 10/11 SDK |
| `vs2010/` | `gtasa.sln` (`.vcxproj`, ToolsVersion 4.0) | Visual Studio 2010 | the same `ide\matching.targets` | VC10 (`v100`) |
| `vs2005/` | `gtasa.sln` (`.vcproj` 8.00) | Visual Studio 2005 (and 2008, which converts it) | custom build steps running deps\'s tools, the same commands as `ide\matching.targets` | VC8 |
| `vs2002/` | `gtasa.sln` (`.vcproj` 7.00) | VS.NET 2002 | native: custom build steps running deps\'s tools (cl 13, VC6, ML, RC, LIB, LINK 7.0), the same commands as `ide\matching.targets` ([below](#vsnet-2002-vs2002-3739)) | none ([why](#vsnet-2002-vs2002-3739)) |

**`vs2025/`'s projects are the source** (sa_modern#4817, the user's decision of 2026-12-03): they're kept by hand, in Visual
Studio or a text editor, and say what's compiled and how, for every build: tools/build.py and every IDE's Matching read
the units, compilers, flags and precompiled headers from them, and `tools/gen-ide.py` writes the other folders'
projects and `matching.targets` from them ([keeping them current](#keeping-them-current)).

## Matching

### vs2025 and vs2010: MSBuild runs the original tools (sa_modern#4821)

vs2025's and vs2010's Matching (Win32) is MSBuild's own build of the original tools, no NMake and no build.py: both
`gtasa.vcxproj` import `ide\matching.targets` in Matching only, after the C++ targets, so its `Build`, `Rebuild` and
`Clean` take the place of the Makefile project's. It's one file for both, as it uses nothing MSBuild 4.0 (VS2010's)
doesn't have (property functions, `[MSBuild]::Modulo`, `$(MSBuildNodeCount)`, Exec's `EnvironmentVariables`, item
groups in targets), and it builds on its own too: `msbuild -m ide\matching.targets`. `tools/gen-ide.py` writes it, from the checked-in response files
(`link\gta_sa.rsp`, sa_modern#4816, and `link\lib\*.rsp`, sa_modern#4817) and the canonical projects' Matching settings (`vs2025\`'s
units, compilers, flags and precompiled headers, sa_modern#4817), so they can't disagree (`gen-ide.py --check` fails when it's
stale, as when a response file or a unit's precompiled header changes). Each step is a target with inputs and outputs, so a build redoes only what's out of date:

| Target | Runs | Into |
|---|---|---|
| `GtasaPchJob` (`GtasaPch` items) | cl 13 `/Yc` of each precompiled header's unit: `src\Game\win\event.cpp` for `precompiled.h` (its object too), `ide\pch\precompiled_*.cpp` for C's and for the other headers | `build\pch\gtasa*.pch` |
| `GtasaPlainJob` (`GtasaPlain` items) | ML 7 (`/c /coff /Cp`) of asm\'s two files (HASP4's code and data) and RenderWare's three `.asm`; libjpeg (cl 13, from `thirdparty\prepared\jpeg-6b`), libpng and zlib (VC6, from `thirdparty\prepared\libpng-1.0.12` and `thirdparty\zlib-1.1.3`) a file at a time with their projects' Matching flags, as `tools/libsource.py` compiles them | `build\obj\`, `build\link7\asm\`, `build\link7\libjpeg\` ... |
| `GtasaUnitJob` (`GtasaUnit` items) | every unit of the response files with build.py's command: cl 13 with `/O2 /Gy /GX /MT /J` and its precompiled header (`/FI` and `/Yu` of `precompiled.h` or of the header its `PrecompiledHeaderFile` names, none where it's `NotUsing`), VC6 with `/O2 /Gy /GX /MT /G5 /Ob2` for RenderWare | `build\src\<stem>.obj`, build.py's names |
| `GtasaResources` | RC of `src\Game\win\gta_sa.rc` | `build\rsrc\gta_sa.res` |
| `GtasaArchives` | LIB of each `link\lib\*.rsp`, in `build\link7` | RenderWare's 14 archives |
| `GtasaLink` | LINK 7.0 of `link\gta_sa.rsp`, in `build\link7`; copied as `build\gta_sa_normal.exe`, the normal exe (LINK's own, sa_modern#4822) | `build\link7\gta_sa.exe` and its map |
| `GtasaPatcher` | cl 13 and LINK 7.0 of `tools\postlink\postlink.c` (sa_modern#4822) with `tools/postlink.py`'s flags (`PATCHER_CL_FLAGS`, `PATCHER_LINK_FLAGS`) | `build\postlink\postlink.exe` |
| `GtasaSecurom` | the SecuROM pass (the user's option 2 of 2026-12-03): cl 13 of capstone's x86 disassembler from `thirdparty\prepared\capstone-5.0.9` (capstone 5.0.9 with its C89 patches) and LIB of `capstone.lib`, then cl 13 and LINK 7.0 of `tools\securom\securom.c` with it, with `tools/postlink.py`'s flags (`CAPSTONE_CL_FLAGS`, `SECUROM_CL_FLAGS`, `securom_commands`) | `build\securom\securom.exe` |
| `GtasaCompact` | the patcher over LINK's exe (the dump's IAT, the delay-load names' padding, the debug records, the game's headers, the file's end, from `tools\postlink\`'s data files), then the SecuROM pass over its output (`securom.exe <exe> <map> . --objects build\src`: capstone's text of cl's code assembled again by deps' ML, with `tools\securom\securom.csv`'s sequences and `asm\securom\`'s bytes), which sizes cl's code from `build\src`'s objects | `build\gta_sa.exe`, held to `link\gta_sa.sha256` |

**Parallel compiles.** cl 13 has no `/MP`, and one `Exec` waits for its command, so the three compile targets run as
jobs: `GtasaCompiles` builds `ide\matching.targets` again with MSBuild's task, `BuildInParallel`, once per job (a
project instance each, its job number a global property), and each job compiles every `GtasaJobs`-th item by the
item's `Index`, each item with its own inputs and outputs as before. There are two waves, each one MSBuild task: the
precompiled headers, asm/ and the libraries first, then the units, so no unit starts before the header it uses
(`/Yu` of a `.pch` that's being written fails). `GtasaJobs` is MSBuild's node count, `$(MSBuildNodeCount)`, at most
64: `msbuild -m` (or `-m:N`) on the command line, and in Visual Studio its "maximum number of parallel project
builds" (Tools > Options > Projects and Solutions > Build And Run), the processor count by default; without `-m` it's
1 and the build runs as one job, as before. `/p:GtasaJobs=N` sets it outright (16 on the 8-thread laptop below was no
faster than 8).
The system headers and libraries are `deps\`'s (`INCLUDE` and `LIB` as `tools/vc7.py` sets them), never the installed
Visual Studio's. Every header of `src\` is an input of every compile, as nothing says which unit includes which: a
header change recompiles the game (37 s at 8 jobs on the laptop below), a source change only its unit, the archive
it's in, the link and the passes (6 s), and a build with nothing changed takes 2 to 4 s. MSBuild's own CL task isn't used:
it gives cl options cl 13 doesn't have (`/FS`, `/Zc:inline`, `/diagnostics`, `/errorReport`) in a UTF-16 response
file. Clean removes `build\src`, `build\pch`, `build\rsrc`, `build\postlink`, `build\securom`, `build\link7`, asm/'s
two objects and the two exes. cl's, ML's, LIB's and LINK's messages reach the error list as MSBuild errors and
warnings; a compact exe that isn't `link\gta_sa.sha256`'s fails the build with the SecuROM pass's message.

`thirdparty\prepared\libpng-1.0.12\` is libpng as RenderWare compiles it (`thirdparty\libpng-1.0.12` with
`thirdparty\patches\libpng-1.0.12` applied, `libsource.prepared`), written by libsource.py (through gen-ide.py) as
`thirdparty\prepared\jpeg-6b\` is, and compiled from there by `tools\build.py` too (sa_modern#4817): its `.c` files have to be
next to the changed `png.h`, as cl looks in a file's own folder first.

Tried (lk7, 2026-12-03) with Visual Studio 2026's MSBuild (18.12) on the user's Windows 11 laptop:
`MSBuild ide\vs2025\gtasa.vcxproj /p:Configuration=Matching /p:Platform=Win32` from nothing built in 2 min 6 s, 0
errors, and `build\gta_sa.exe` is `23343eaa...`, the compact exe. Every object (470 units, asm\'s 2, RenderWare's 3
`.asm`, libjpeg's 36, libpng's 14, zlib's 11) and RenderWare's 14 archives are the same as `tools\build.py`'s on
the same machine but for what cl writes about the compile (the time stamp, the object's and source's paths in
`.debug$S`, RenderWare's `#pragma comment(user)` dates, the `.file` record); the normal exe differs from build.py's
only in LINK's time stamps and PDB GUID (18 bytes). The same command lines run under wine on Linux by a prototype
NMake makefile gave the same objects and the compact exe too.

Tried in parallel (lk9, 2026-12-03, same laptop, i7 with 8 threads, Visual Studio 2026's MSBuild 18.12), every run
ending in `build\gta_sa.exe` `23343eaa...`:

| Run | Time |
|---|---|
| from nothing, one job (`msbuild ide\matching.targets -m:1`) | 122.5 s |
| from nothing, 8 jobs (`-m`): `ide\matching.targets`, `vs2025\gtasa.vcxproj`, `/p:GtasaJobs=16` | 45.8 s, 39.2 s, 40.8 s |
| from nothing, `devenv ide\vs2010\gtasa.sln /build "Matching\|Win32"` (the IDE's own parallel builds) | 45.6 s |
| from nothing, .NET Framework 4's MSBuild (`C:\Windows\Microsoft.NET\Framework\v4.0.30319`, VS2010's engine) `/m` | 42.5 s |
| nothing changed (`-m`; vs2025, vs2010 projects; Framework MSBuild) | 2.3 s; 4.2 s, 4.2 s; 4.7 s |
| one `.cpp` touched (`Timer.cpp`): its unit, `GtasaArchives`' check, the link, the patcher, the SecuROM pass | 6.0 s |
| one header touched (`Timer.h`): every unit again | 37.2 s |

About 2.7 times faster from nothing; the objects of the parallel build (470 units, asm\'s 2, RenderWare's 3 `.asm`,
libjpeg's 36, libpng's 14, zlib's 11) are `tools\build.py`'s on the same machine but for the time stamp, `.debug$S`
and the `.file` record (and so the symbol indexes in relocations and weak externals), and a compile error stops the
build with cl's message, as one job did. `tools\build.py` itself took 78 s there.
### vs2005: VCBuild runs the same steps as custom build steps (sa_modern#4821)

VS2005's projects are VCBuild's `.vcproj`, which can't import MSBuild targets, and VS2005 has no cl 13 of its own, so
its Matching (Win32) is `matching.targets`' steps written as **custom build steps**: every command is the one the
targets run (`tools/gen-ide.py`'s `matching_steps`, `vs2005_matching`), run from the repository's root with `deps\`'s
`INCLUDE` (and `LIB` for LIB and LINK) set in the step, the tools by their path in `deps\`. No build.py, no link7.py.
Each project that has files of the build has a Matching configuration of type Utility (`ConfigurationType="10"`), and
the solution's Matching builds five of them (`libogg` and `libvorbis` aren't in it), `gtasa` after the other four:

| Project | Its files' custom build steps in Matching |
|---|---|
| `renderware` | VC6 (`/O2 /Gy /GX /MT /G5 /Ob2`) of each `.c` of `src\RenderWare\` the archives have, into `build\src\`; ML (`/c /coff /Cp`) of its three `.asm` files, into `build\link7\asm\` |
| `libpng` | VC6 of the 14 members of `thirdparty\prepared\libpng-1.0.12\` (Matching's own files, added to the project and left out of Normal) with its project's Matching flags, into `build\link7\libpng\` |
| `zlib` | VC6 of its 11 members, into `build\link7\zlib\` |
| `libjpeg` | cl 13 (`/O2 /Gy /GX /MT /J /TP`) of the 36 members of `thirdparty\prepared\jpeg-6b\`, into `build\link7\libjpeg\` |
| `gtasa` | cl 13 of the precompiled headers' units (`src\Game\win\event.cpp` and `ide\pch\precompiled_*.cpp`, `/Yc`, into `build\pch\`) and of every game unit with its header (`/FI` and `/Yu`, or none where vs2025's project says `NotUsing`), into `build\src\`; ML of asm/'s two files into `build\obj\`; RC of `gta_sa.rc` into `build\rsrc\`; cl 13 and LINK 7.0 of `tools\postlink\postlink.c`, the patcher, into `build\postlink\`; cl 13, LIB and LINK 7.0 of capstone's library and `tools\securom\securom.c`, the SecuROM pass, into `build\securom\` (a step on `securom.c` with capstone's files as its dependencies); **LIB** of each `link\lib\*.rsp` (a step on the response file, in `build\link7`, the archive deleted first); **LINK 7.0** of `link\gta_sa.rsp` (a step on it, in `build\link7`). Then the **post-build event**: LINK's exe copied as `build\gta_sa_normal.exe`, the patcher over it, the SecuROM pass (`build\securom\securom.exe`) over that, the result copied as `build\gta_sa.exe`, the compact exe |

Each project's pre-build event makes the folders its steps write to. Every unit's step has the `.pch` it uses as an
additional dependency, LIB's steps their response file's inputs and LINK's step all of `link\gta_sa.rsp`'s inputs.

How VCBuild 8 runs them (tried, below):
- **Order.** A project's file steps run in the order of their outputs and dependencies, not the files' order: each
  `/Yc` unit ran just before the first unit using its `.pch`, LIB after the objects it reads, LINK after the archives.
  Projects run in the solution's dependency order.
- **Not the project's custom build step.** VCBuild 8 doesn't run a Utility configuration's project-level custom
  build step at all (tried with three one-line projects: the post-build event runs, the project step never does), so
  LIB and LINK are file steps on the response files. vs2002's renderware and gtasa are the same shape for the same
  reason (sa_modern#4821, lk14).
- **Parallel.** A project's file steps run one at a time; `vcbuild /M<n>` (and the IDE's parallel project builds)
  runs projects at once, here the four libraries, while `gtasa` waits for them. The commands have no `/FD` or `/Zi`,
  so no `vc70.idb` or `.pdb` is shared between them. From nothing: 2 min 58 s one project at a time, 1 min 55 s to
  2 min 9 s with `/M4` (three runs). One earlier `/M4` run left out one RenderWare step (`babinfrm.c`, reported as
  built) and LIB stopped at its missing object (`LNK1181`); it didn't happen again in three runs, nor ever without
  `/M`.
- **Out of date.** A step reruns when its file, one of its additional dependencies or its command changes: with
  nothing changed a build takes 4 s (the post-build event), after touching `Timer.cpp` 6 s (its unit, LINK, the
  passes), after touching RenderWare's `babinfrm.c` 7 s (its unit, LIB of `rwcore.rsp` and `rwcore-again.rsp`, LINK,
  the passes). A header
  isn't a dependency (VCBuild would need each of the 469 units' steps to list the 481 headers of `src\`): after changing a header, use
  **Rebuild**. The post-build event runs at every build of `gtasa` (the SecuROM pass, about 4 s).
- **Clean** removes the steps' outputs (objects, precompiled headers, archives, LINK's exe and map, the patcher),
  not the post-build event's (`build\gta_sa.exe`, `build\gta_sa_normal.exe`, `build\link7\gta_sa_compact.exe`) nor
  LINK's `.pdb`.

The debugger's command and working directory are in the `.user` file in VS2005: set `build\gta_sa.exe` and `deps\game`
in the project's Debugging properties.

### What builds where (2026-12-03, sa_modern#4839)

Every solution builds both of its configurations from its own build engine, with no `build.py` or
`link7.py`. All on the user's Windows 11 laptop (i7, GTX 1050 and HD 630); "plays" is the scene hook's Grove Street
at noon (a patch applied to a scratch copy only, since removed from the repository), reached and held for its 200
frames. The Normal rows are Normal as it was on that date, with defines and libraries it no longer has; the current
Normal ([above](#ide-projects)) hasn't been built since.

| Solution, configuration | Built with | Result |
|---|---|---|
| vs2025, Normal Win32 | Visual Studio 2026 (18.12, MSVC 14.52, Windows SDK 10.0.26100) | **builds and plays** 0 errors, about 550 warnings (C4838 narrowing in braces, C5287 enums compared across types, ...); the exe, with the scene hook, reached the world (Grove Street at noon, 106 fps on the HD 630) |
| vs2010, Normal Win32 | VS2010's engine and compiler: .NET Framework 4's MSBuild with VC10 SP1 (16.00.40219) and Windows SDK 7.1, both from Microsoft's downloads, [extracted, not installed](#vc10-and-windows-sdk-71-extracted-4839) (ide7) | **builds and plays**: 0 errors, 26 warnings, 56 s from nothing; the exe reached Grove Street (100 fps on the GTX 1050). VC10 **RTM** (16.00.30319, the SDK's own compiler) miscompiles `resmem.c`'s `_rwResHeapAlloc` (the `firstFreeBlock` walk reads the first block's `next` forever) and the game hangs on the first frame of the world: use SP1, as VS2010 SP1 and `deps\vc10` are |
| vs2005, Normal Win32 | VCBuild 8.00.50727 with VC++ 2005 Express's VC8 (cl 14.00.50727) and VS.NET 2002's Platform SDK from `deps\vc7` (Express has no Platform SDK), the Express's files [admin-extracted](#vc8-from-visual-c-2005-express-extracted-4839) (ide7): `vcbuild /useenv ide\vs2005\gtasa.sln "Normal\|Win32"` | **builds and plays**: 0 errors, 26 warnings, 2 min 30 s from nothing with `/M4`; the exe reached Grove Street (97 fps on the GTX 1050). What VC8 needed is [below](#vc8-from-visual-c-2005-express-extracted-4839) |
| vs2025, Matching | `devenv ide\vs2025\gtasa.sln /build "Matching\|Win32"` (Visual Studio 2026 18.12, the IDE's own build, after sa_modern#4888 made the vs2025 projects the source, ide7) | **matches**: from an empty `build\` in 43 s, `build\gta_sa.exe` `23343eaa...`; before it MSBuild on the project and on `matching.targets` (lk7, lk9, sa_modern#4821), [above](#vs2025-and-vs2010-msbuild-runs-the-original-tools-4821) |
| vs2010, Matching | `devenv ide\vs2010\gtasa.sln /build` (Visual Studio 2026) and .NET Framework 4's MSBuild on `ide\matching.targets` (lk9, sa_modern#4821) | **matches**, [above](#vs2025-and-vs2010-msbuild-runs-the-original-tools-4821); VS2010's IDE itself: the user built Normal and Matching there, and both work (2026-12-03) |
| vs2005, Matching | VCBuild 8.00.50727 (lk13, sa_modern#4821): `vcbuild ide\vs2005\gtasa.sln "Matching\|Win32"` | **matches**, [above](#vs2005-vcbuild-runs-the-same-steps-as-custom-build-steps-4821); VS2005's IDE itself: the user built Normal and Matching there, and both work (2026-12-03) |
| vs2002, Matching | VS.NET 2002 on Windows XP (the user, 2026-12-03), before sa_modern#4839's change | compiled and linked, but the patcher stopped at the import table: VS.NET 2002's compiler tool had compiled the game with options of its own, so the game and libjpeg are now custom build steps running deps' cl 13 (ide8). **Re-tested by the user in VS.NET 2002 on Windows XP after that change: it builds and works**, [below](#vsnet-2002-vs2002-3739) |

#### VC8 from Visual C++ 2005 Express, extracted (sa_modern#4839)

The Express's files are an administrative install (`msiexec /a vcsetup.msi`, as for lk13's VCBuild), so nothing is
registered and `$(VCInstallDir)` is unknown to VCBuild: the build ran `vcbuild /useenv` with `VCInstallDir` and
`VSInstallDir` set to the extracted `Microsoft Visual Studio 8\Vc7\` and `\` (the admin install's folder names), `PATH`
to its `bin`, `Common7\IDE` and `vcpackages`, and `LIB` to its `lib` and `deps\vc7\PLATFORMSDK\Lib` (the Express has
only `kernel32.lib` of the SDK's). The headers are the project's own list (`/X`, `IgnoreStandardIncludePath`). An
installed VS2005 Standard or later has its Platform SDK under `$(VCInstallDir)PlatformSDK`, which the project names too.
What VC8 needed of the projects, all for vs2005's Normal only (`tools/gen-ide.py`'s `vcproj`), no source changed:

- **The solution's libraries in the link**: VCBuild 8 doesn't link a solution dependency's library as the IDE does (the
  link missed every RenderWare and Vorbis name), so gtasa's link names them (`renderware.lib zlib.lib ...`) from
  `$(OutDir)`. LINK takes a library given twice once, so the IDE's own linking of them changes nothing.
- **No manifest** (`GenerateManifest="false"`): the C runtime is static (`/MT`), so there is no side-by-side assembly to
  name, and the extracted Express's `mt.exe` crashed (0xC0000005).
- **`_CRT_SECURE_NO_DEPRECATE` and `_CRT_NONSTDC_NO_DEPRECATE`**, VC8's spellings of the `_CRT_*_NO_WARNINGS` the
  other IDEs' Normal defines (only VS2005 SP1's headers and later read those): without them VC8 warned C4996 1,667
  times. The 26 warnings left are the code's own (C4805, C4291, C4355, C4005), the same as VC10's.

VC8 has no `<stdint.h>` and no `static_assert`; nothing of `src/` that Normal compiles needs either, so vs2005's Normal
has no shims for them.

#### VC10 and Windows SDK 7.1, extracted (sa_modern#4839)

VS2010 isn't available, so vs2010's Normal was built by its engine and toolset from Microsoft's own downloads,
extracted into a test folder, nothing installed: the Windows SDK 7.1 ISO (`GRMSDK_EN_DVD.iso`), whose
`Setup\vc_stdx86` and `vc_stdamd64` are VS2010's compilers and MSBuild's `Microsoft.Cpp\v4.0` targets (the v100
toolset) and `WinSDKBuild`, `WinSDKWin32Tools` and `WinSDKTools` the SDK's headers, libraries, RC and MT; and the
SP1 compiler update for it (`VC-Compiler-KB2519277.exe`), overlaid, with `ammintrin.h` (which the update's
`intrin.h` includes and leaves out, a known gap) from `deps\vc10`. Built with .NET Framework 4's MSBuild:

```bat
MSBuild ide\vs2010\gtasa.sln /m /p:Configuration=Normal /p:Platform=Win32 /p:TrackFileAccess=false ^
  /p:VCTargetsPath=<x>\MSBuild\Microsoft.Cpp\v4.0\ /p:VCInstallDir=<x>\vs10\VC\ /p:VSInstallDir=<x>\vs10\ ^
  /p:WindowsSdkDir=<x>\sdk\ /p:FrameworkSdkDir=<x>\sdk\
```

The properties stand for the registry entries VS2010's setup writes, and the targets' `UsingTask`s were pointed at
their assemblies' files (`Microsoft.Build.CPPTasks.*.dll`), which setup puts in the GAC; `TrackFileAccess=false`, as
the file tracker wasn't found without the SDK's registry entries, only turns off incremental builds. With VS2010 SP1
installed none of that is needed. The SDK 7.1 is what VS2010's 7.0A is plus Windows 7 SP1's additions; its
`kernel32.lib` has the `EncodePointer` and `DecodePointer` that VC10's LIBCMT imports.

## VS.NET 2002: `vs2002/` (sa_modern#3739)

The native solution: VS.NET 2002 builds the matching exe itself, as the original's IDE did (sa_modern#4821): custom build
steps run `deps\vc7`'s cl 13.00.9466 (VS.NET 2002's own version) on the game and libjpeg and VC6 on RenderWare, LINK
7.0 links `link\gta_sa.rsp` and LIB makes RenderWare's archives from `link\lib\*.rsp`; VS.NET 2002's own compiler
tool builds only the patcher and the SecuROM pass. No Python: nothing runs
`build.py`, `link7.py` or `securom.py`. It assumes VS.NET 2002 is installed. Open `vs2002\gtasa.sln`. It has
**Matching** only, in seven projects:

| Project | Type | Matching |
|---|---|---|
| `game` | Utility (`ConfigurationType="10"`) | Every game file of `src\Game\`, a custom build step per file running `deps\vc7\BIN\CL.EXE` from the root with build.py's command line (sa_modern#4839): the canonical project's flags and include folders (`/nologo /c /O2 /Gy /GX /MT /J /Isrc ...`), the unit's precompiled header as vs2025's project says (`/FI` and `/Yc` of its header for a creator, `/FI` and `/Yu` for a user, nothing for the no-PCH exception's units, sa_modern#3750), `/Fo` where `link\gta_sa.rsp` names the object (`build\src\<build.py's stem>.obj`), with `INCLUDE` set in the step to `deps\`'s system headers. The precompiled headers go to `build\pch\`, made by their creators: `src\Game\win\event.cpp` (C++'s `gtasa.pch`), `..\pch\precompiled_c.c` (C's) and `..\pch\precompiled_*.cpp` (the other headers'). The creators come first in the project's files (the `Precompiled header` filter, which holds `event.cpp` too), each a step whose outputs are its `.pch` and object, and every user has its `.pch` as an additional dependency, so either order VS.NET 2002 might take (the files' or the outputs'), makes them first. A pre-build event makes `build\src` and `build\pch` |
| `libjpeg` | Utility (`"10"`) | The game's libjpeg (`link\gta_sa.rsp` has its objects among the game's): the members of `thirdparty\prepared\jpeg-6b\` the game links, a custom build step each running `deps\vc7\BIN\CL.EXE` with its vs2025 project's flags (`/O2 /Gy /GX /MT /J /TP`) into `build\link7\libjpeg\` |
| `renderware` | Utility (`"10"`) | What VS.NET 2002 can't take as its own compiler, a custom build step per file: every `.c` of `src\RenderWare\` that the archives have, by VC6 SP5's cl from `deps\vc6` with build.py's flags (`/O2 /Gy /GX /MT /G5 /Ob2`) into `build\src\`; its three `.asm` files by ML (`/c /coff /Cp`) into `build\link7\asm\`; libpng's and zlib's members (`rtpng.lib`'s) by VC6 with their vs2025 projects' flags into `build\link7\libpng\` and `zlib\`. Then **LIB**, a custom build step on each of the 14 `link\lib\*.rsp` (in the project's `link\lib` filter, last): `LIB.EXE @link\lib\<archive>.rsp` in `build\link7`, its objects the step's dependencies and its archive the output (`build\link7\archives\`, `rwcore.lib` a second time in `again\`), redone when the response file or an object is newer |
| `postlink` | Application (`"1"`) | `tools\postlink\postlink.c`, the compact exe's patcher (sa_modern#4822), compiled by VS.NET 2002's cl 13 (`/O2 /W4 /ML`, deps' headers) and linked as a console program into `build\ide\vs2002\Matching\postlink.exe` |
| `capstone` | Static library (`"4"`) | capstone's C library, its x86 disassembler's 13 files of `thirdparty\prepared\capstone-5.0.9\`, compiled by VS.NET 2002's cl 13 with capstone's configuration (`CAPSTONE_HAS_X86`, `CAPSTONE_USE_SYS_DYN_MEM`, `CAPSTONE_X86_ATT_DISABLE`, and `inline=__inline`, `vsnprintf=_vsnprintf` for cl 13's C; `/O2 /W1 /wd4616 /ML`) into `build\ide\vs2002\Matching\capstone.lib` |
| `securom` | Application (`"1"`) | `tools\securom\securom.c`, the SecuROM pass, compiled by VS.NET 2002's cl 13 (`/O2 /W4 /ML`) and linked with `capstone.lib` as a console program into `build\ide\vs2002\Matching\securom.exe` (the solution builds it after `capstone`) |
| `gtasa` | Utility (`"10"`) | The exe. Its files' custom build steps: asm/'s two files (HASP4's code and the data at c9e000) by ML into `build\obj\`, and `src\Game\win\gta_sa.rc` by RC into `build\rsrc\gta_sa.res`. **The link**, a custom build step on `link\gta_sa.rsp` (in the `link` filter, last): `LINK.EXE @link\gta_sa.rsp` in `build\link7`, with deps' `LIB` folders, its inputs (the objects and archives) the step's dependencies, `build\link7\gta_sa.exe`, its map and its PDB the outputs, redone when the response file or any input is newer. **The post-build event**: LINK's exe copied as `build\gta_sa_normal.exe` (the normal exe, unchecked), the `postlink` project's patcher over it into `build\link7\gta_sa_compact.exe`, then the `securom` project's SecuROM pass over that, copied as `build\gta_sa.exe`, the compact exe ([below](#the-post-build-step)) |

The solution builds `gtasa` after the other six. Every command a step runs is the one `ide\matching.targets` runs for
vs2010 and vs2025, from the same `matching_steps` of `tools/gen-ide.py`, so the two write the same files to the same
places (vs2005's file steps are the same commands too). The tools the steps run are `deps\`'s (`deps\vc6\BIN\CL.EXE`,
and `deps\vc7\BIN`'s CL, ML, RC, LIB and LINK, VS.NET 2002's own versions), by their path, so the installed Visual
Studio's directories and compiler tool settings don't decide anything; LINK's `LIB` and cl's and RC's `INCLUDE` are
set in the step to `deps\`'s folders.

**Why the game isn't VS.NET 2002's compiler tool any more** (sa_modern#4839). Until then `game` and `libjpeg` were static
libraries VS.NET 2002 compiled itself, each file's settings build.py's. The user's VS.NET 2002 on Windows XP built
the whole solution and LINK linked, but the patcher stopped: "the IAT's +2c is 0x4a41c8, not the dump's
VirtualProtect ... the link's IAT isn't the dump's imports in its order: 43 slots". The compiler tool runs the
installed cl with the command line it makes from the settings (`/FD`, `/Fd`, `/EHsc` for `/GX`, the order of its
property pages, anything the IDE adds), which a replay could only guess, and some objects differed, which moved the
order of the imports. A custom build step is a command line the project spells out, so the game and libjpeg now run
build.py's own command, as the renderware project runs VC6.

**The tool projects keep VS.NET 2002's compiler tool.** `postlink`, `capstone` and `securom` are built by the
installed VS.NET 2002's own cl and linker with the settings above: their bytes never reach the exe (they're programs
the post-build event runs), so the IDE's own choices there don't matter.

**Why the link isn't VS.NET 2002's own linker tool (a `VCLinkerTool`).** VS.NET 2002 gives LINK its options in a
response file it writes (`link.exe @RSP...`), and LINK 7.0 doesn't read a response file named inside another
(`@gta_sa.rsp` there is `LNK1181: cannot open input file '@...'`, tried under wine); and `link\gta_sa.rsp`'s paths are
from `build\link7`, not the project's folder. A custom build step that runs `LINK.EXE @link\gta_sa.rsp` from
`build\link7` is the response file as it's checked in, with nothing derived from it. LIB's archives are the same.

**Tried in VS.NET 2002 by the user, and replayed under wine.** The user built the solution in VS.NET 2002 on Windows
XP (2026-12-03): every project built and LINK linked, and the patcher stopped at the import table because the
compiler tool's objects weren't build.py's (above). With the game and libjpeg as custom build steps (sa_modern#4839, journal
2026-12-03, ide8) a scratch script replayed what devenv runs, from an empty `build\`: each project's pre-build event,
every custom build step and build event as a batch file run by wine's `cmd` from the project's folder (the file
steps in the order of their outputs and dependencies), and the compiler, librarian and linker tools of `postlink`,
`capstone` and `securom` as VS.NET 2002's cl, LIB and LINK command lines. The patcher and the SecuROM pass passed and
`build\gta_sa.exe` came out as the compact exe (sha256 `23343eaae1b8ec10...`). In the files' order as well, every
step's dependencies are made by a step before it. The game's cl command lines are build.py's: the same switches and
values for a `/Yc` creator (`event.cpp`), a `/Yu` user (`AnimManager.cpp`, of `precompiled_anim.h`) and a no-PCH unit
(`AnimBlendAssocGroup.cpp`); only the paths are spelled otherwise (build.py compiles in a folder of its own, from
`build\pch\`'s byte-identical copy of the header, into a `.pch` named by its flags' digest), and build.py puts the
precompiled header's switches before the `/I` folders. **The user's re-test in VS.NET 2002 on Windows XP (2026-12-03, after sa_modern#4911) works.**
(The earlier replay, lk12's, ran the compiler tool's settings as guessed command lines; it matched, VS.NET 2002 didn't.)

What's left for the maintainer on Windows with VS.NET 2002, with what the installer's 442 sample and wizard
`.vcproj` files (7-Zip reads them from `deps\vsnet2002`) say about each:
- **Loading the solution and the seven projects**: done (the user's run): the Utility projects (`"10"`), the static
  library (`"4"`) and the applications load and build.
- **No project-level custom build step.** LIB and LINK are custom build steps on the response files themselves
  (renderware's 14 `link\lib\*.rsp`, gtasa's `link\gta_sa.rsp`), not the projects' own step, since VCBuild 8, VS.NET
  2002's engine's successor, never runs a Utility configuration's project-level custom build step (lk13, three
  one-line projects, [vs2005](#vs2005-vcbuild-runs-the-same-steps-as-custom-build-steps-4821)). The samples hint that
  VS.NET 2002 is the same: the two Utility samples with a project-level step (`RUNCREATEWORDASSEMBLY.VCPROJ`,
  `REGISTERCSHARPSERVERANDEXPORTTLB.VCPROJ`, both in Debug) repeat its commands in a build event, while the latter's
  Release, an exe, has the project step alone.
  File steps in a Utility configuration, a file of any kind with `Outputs` (and `AdditionalDependencies`, as
  `PRIMESSTEP4.VCPROJ`'s ML steps have), are the samples' own pattern (`RESOURCES.VCPROJ`'s resgen and
  `SATELLITEASSEMBLIES.VCPROJ`'s al steps).
- **Step order.** LIB's steps need the project's VC6, ML and libpng/zlib steps first, LINK's the ML and RC steps,
  and the game's `/Yu` units their header's creator. VCBuild 8 orders file steps by their outputs and dependencies
  (lk13, lk14); VS.NET 2002's order isn't confirmed, so the steps are in the right order in the files too: the
  response files last in their project (a `link` filter after the others), the precompiled headers' creators first
  in `game`. The user's run built renderware's archives after its compiles, so one of the two holds there.
- **Multi-line steps.** The samples write a step's lines with raw line breaks in the attribute; gen-ide.py writes
  `&#x0D;&#x0A;`, XML's character references for the same characters (as VS2005 writes them). The user's run read
  them (renderware's and gtasa's steps ran).
- **Out-of-date checks**: a custom build step on a file reruns when the file or its dependencies change, not when a
  header it includes does: Rebuild after changing a header of RenderWare's.

**No Normal in VS.NET 2002.** Normal needs no tool but the IDE's compiler, linker and MASM rule, and VS.NET 2002 has
no MASM rule of its own: RenderWare's three `.asm` files would need ML as a custom build step. The
command-line non-matching build with VS.NET 2002's tools is `tools/link7.py --nonmatching`.

## The post-build step

What no linker gives the game's exe is two C programs that cl 13 and LINK 7.0 build from `deps\` (sa_modern#4822), so the
compact exe's post-build steps run no Python: **the patcher**, `tools/postlink/postlink.c` (`build\postlink\postlink.exe`,
which `tools/postlink.py` builds when it's missing or its source changed; VS.NET 2002's `postlink` project builds it with
its own cl 13, matching.targets with deps' cl 13), and **the SecuROM pass**, `tools/securom/securom.c`
(`build\securom\securom.exe`, the user's option 2 of 2026-12-03), linked with capstone's C library built from
capstone 5.0.9's source (`thirdparty\capstone-5.0.9`, its prepared copy with `thirdparty\patches\capstone-5.0.9\`'s
C89 changes; VS.NET 2002's `capstone` and `securom` projects). The SecuROM pass is `tools/securom.py`'s in C, byte for
byte: `securom.py --check-tool` runs both on the last build's link and compares the exes and the text they give ML.
`tools/postlink.py` runs the two in turn on LINK 7.0's linked exe and its map: `build.py` on each of its links,
`link7.py --matching` on LINK's. The IDEs' Matching runs the two programs without postlink.py: matching.targets'
`GtasaCompact` target and VS2005's and VS.NET 2002's gtasa post-build event, with the programs their own build made.
By hand, from the root, that's:

```bat
build\postlink\postlink.exe build\link7\gta_sa.exe build\link7\gta_sa_compact.exe tools\postlink
build\securom\securom.exe build\link7\gta_sa_compact.exe build\link7\gta_sa.map . --objects build\src
copy build\link7\gta_sa.exe build\gta_sa_normal.exe
```

The SecuROM pass reads `tools\securom\securom.csv` (each function's slot size, kind and patched ranges with what
securom.py found; `rewritten.csv` and `config\functions.csv` had the first until sa_modern#4886), `asm\securom\` and `link\gta_sa.sha256` from the root it's given, runs `deps\vc7\BIN\ML.EXE` (`--ml` names another)
on its batch in the exe's folder (`--work` another), and `--compact <the compact exe>` names a slot that differs.

One link gives both exes. The first is the compact exe, held to `link/gta_sa.sha256`, and exits 1 if it isn't
that, so the IDE reports a failed build; the second is the normal one, LINK's link as it is, with no pass and no check
(the user's ruling of 2026-12-02, sa_modern#4822). In order:

| Pass | Program | What it does | From |
|---|---|---|---|
| iat | patcher | writes the dump's IAT over the linker's, after checking that each slot that isn't the dump's value is what the linker writes for the import the dump has there | `tools/postlink/iat.txt` |
| delay names | patcher | writes the delay-load hint/name table's two padding bytes the dump has over the linker's, the table found once in the link | `tools/postlink/delay-names.txt` |
| debug records | patcher | zeroes LINK 7.0's /DEBUG records, the debug directory and the CodeView record, as the original's are | the link's debug directory |
| header | patcher | the game's headers; it warns if the link's section layout is different | `tools/postlink/pe-header.bin` |
| truncate | patcher | ends the file where those headers say it ends | the game's headers |
| securom | `tools/securom/securom.c` | SecuROM's re-encoding of the dual and equivalent functions, for the compact exe only | each function's address from LINK's map, and the size of its code from its object, which is why it takes `--objects` |

`tools/postlink/`'s files are hand-kept, each saying how it was made: they were written once (sa_modern#4822) from the dump's
IAT and delay-load names and the import libraries, and the generator (`postlink.py --regenerate`, imports.py,
`config/import-tables.csv`) and the patcher's Python twin (`postlink.py --check`, iat.py, fix-pe-header.py) went in
sa_modern#4886: the compact exe's sha256 is the check. The patcher's `/noheader` (a fourth argument) leaves the link's own
headers, for a link with another layout compared by address (check-relocation.py's moved link).

A library member's object is found by its member name (`game:File.obj` is `File.obj` in the folder). Both of
build.py's naming (`src_Game_..._File.obj`) and an IDE's (`File.obj`) work.

## Modding: the symbols file

The command-line builds' links write a symbols file next to their exe, from that link's own output
(`tools/linksymbols.py`, sa_modern#4750): Matching's `build/gta_sa.symbols.txt` and `build/gta_sa_normal.symbols.txt` (the IDEs' Matching builds, which run no linksymbols.py, write none: their exes
are the same, so build.py's files are theirs too),
and `link7.py --nonmatching`'s `build/link7/gta_sa_nonmatching.symbols.txt` from LINK 7.0's map. Each is `address name` lines (a readable name after a tab where the
name is decorated) under a first comment line naming the exe, its base, whether it can move and its sha256:

```
# gta_sa_nonmatching.exe i386 PE, base 0x400000, fixed, sha256 33b67e5b...
0053bc80 ?Initialise@CGame@@SA_NPBD@Z	public: static bool __cdecl CGame::Initialise(char const *)
```

A mod made with a non-matching build reads its own exe's file, as the addresses move whenever code does: the matching
exes' and `link7.py --nonmatching`'s are `fixed` (loaded at 0x400000). [README.md](../README.md#modding-the-symbols-file) has the
format, what's left out and an example of a mod resolving a name from it. If a link can't write its file, the build
says why and fails. Normal runs no tool after its link, so it has no symbols file: its PDB has every name, for the
debugger and for tools that read PDBs (`dumpbin`, DIA, `llvm-pdbutil`), and the linker writes a map with `/MAP` if one
is wanted (Linker, Debugging, Generate Map File).

## What it needs

- **Normal**: Visual Studio (the C++ workload with its MSVC build tools, and a Windows 10 or 11 SDK for vs2025) and
  **`deps\`** for the SDKs' headers and Win32's libraries (RenderWare's SDK headers, DirectX 9.0b, VS.NET 2002's
  Platform SDK headers, EAX, Ogg Vorbis, QuickTime 6, the Windows Media Format 9 SDK's headers). Nothing else: no
  Python, no game files. MASM is the C++ workload's own (Microsoft Macro Assembler). VS2010 wants SP1 (VC10 RTM
  miscompiles RenderWare's resource heap, above) and its Windows SDK 7.0A (or 7.1). VS2005 wants a
  Platform SDK's libraries: Standard and later have one; with the Express, give LINK `deps\vc7\PLATFORMSDK\Lib`
  (Tools > Options > VC++ Directories, Library files).
- **Matching**: Visual Studio 2010 (vs2010) or 2017 or later (vs2025) with the C++ workload **with its MSVC build
  tools** (the workload's default): Matching compiles nothing with them, but a C++ project still loads the toolset's props,
  and with the workload's required components alone (no MSVC) it stops at `MSB4019: ...
  Microsoft.VCToolsVersion.VC.14.52.props` not found (win4, sa_modern#4838); no Windows SDK is needed for it. **`deps\`**, one of the three ways in the README's [Getting started](../README.md#getting-started): the
  prepared zip unzipped in the repository's root, `tools\fetch-deps.py` and `tools/extract-deps.sh`, or your own
  copies (a piece that's missing is a `GTASA0006` error naming it). **No Python**: the post-link patcher and the
  SecuROM pass are C programs the build itself compiles with deps' cl 13 (capstone's C library from
  `thirdparty\capstone-5.0.9`, in the repository). No GNU ld, no MSYS2: LINK 7.0 is `deps\vc7\BIN`'s. No game files
  are needed to build.

Of `tools/`, Matching runs only the build's tools, the first group of [tools/README.md](../tools/README.md). Nothing
else: no compiler is installed, and the project files have no paths of anyone's machine in them.

## Keeping them current

**`vs2025\`'s projects are kept by hand and are the source** (sa_modern#4817): `gtasa.vcxproj` (the game), `renderware.vcxproj`,
`zlib.vcxproj`, `libpng.vcxproj` and `libjpeg.vcxproj` (and Normal's `libogg` and `libvorbis`), with their `.filters`.
Their Matching configuration says, in Visual Studio's own settings, what every build compiles and how:

- a project's compiler is its `MatchingToolchain` property (`vc7`, VS.NET 2002's cl 13; `vc6`, VC6 SP5), and its
  switches and include folders are the Matching `ItemDefinitionGroup`'s `AdditionalOptions`,
  `PreprocessorDefinitions` and `AdditionalIncludeDirectories`;
- a game unit uses `Game/precompiled.h`'s precompiled header unless its own metadata says otherwise:
  `PrecompiledHeader` `NotUsing` (the no-PCH exception, sa_modern#3750), or `PrecompiledHeaderFile` and `ForcedIncludeFiles`
  naming another header of `src\Game\` (sa_modern#3751, sa_modern#4475). Each such setting has its evidence in an XML comment next
  to it. `src\Game\win\event.cpp` and `ide\pch\`'s units are `Create` (`/Yc` through their `#pragma hdrstop`);
- `ExcludedFromBuild` leaves a file out of a configuration: asm's two `.asm` files (`MASM` items) and the
  precompiled headers' `ide\pch\` units out of Normal, libpng's upstream files out of Matching and its prepared copy
  out of Normal. RenderWare's three `.asm` files are `MASM` items of both: Normal's MASM assembles them.

`tools/project.py` reads them without MSBuild, so tools/build.py, libsource.py and gen-ide.py read the same settings
on Linux and Windows. **To add a file**, add it to its project in Visual Studio 2022 or 2026 (Add > Existing Item, in
the folder's filter) or write its item into the `.vcxproj` and `.filters` by hand: it gets the project's definitions
(for a game `.cpp`, cl 13 with the game's switches and `/Yu` of `Game/precompiled.h`). Then run

```sh
python3 tools/gen-ide.py          # writes vs2010\, vs2005\, vs2002\ and matching.targets from vs2025\
python3 tools/gen-ide.py --check  # exits 1 if they're stale, or if vs2025\'s projects and src/ disagree
```

and commit what changed. `--check` fails when a file of `src/` isn't an item of gtasa's or renderware's project, or an
item names a file that isn't there. A file the matching link should have also needs its place in `link\gta_sa.rsp`
(by hand: `link7.py --write-response` went with config/matched/ in sa_modern#4886), and a RenderWare, zlib or libpng unit its
archive's response file in `link\lib\` (`gen-ide.py --check` holds those to the projects). Changing a unit's precompiled
header changes the build: it needs the evidence the precompiled-header rulings ask for (the no-PCH exception, the
standing approval (2) of 2026-11-29), measured as those lists' entries were.

gen-ide.py also writes `thirdparty\prepared\jpeg-6b\` and `thirdparty\prepared\libpng-1.0.12\` (libsource.py's
copies, which every build compiles), from `thirdparty/` and `thirdparty/patches/`, so a change there is followed by
`gen-ide.py` too. Its output only depends on vs2025's projects, `link/`'s response files and `thirdparty/` (the GUIDs
come from fixed names), and it's CRLF, as Visual Studio writes it (`.gitattributes` keeps it as it is). Don't edit
`vs2010\`, `vs2005\`, `vs2002\` or `matching.targets` by hand: change vs2025's projects (or `tools/gen-ide.py`,
for what's those formats' own) instead.

## Tried, and not tried yet

Everything below ran on the user's Windows 11 laptop, with no MSYS2 and no wine; the results per solution are in
[What builds where](#what-builds-where-2026-12-03-4839).

- **Normal**, as it was then (with defines and libraries it no longer has), all three solutions with Normal: vs2025
  in Visual Studio 2026 (`msbuild gtasa.sln /p:Configuration=Normal`, ide1, sa_modern#4839), vs2010 with VC10 SP1 and
  vs2005 with VC8, each by its own era's build engine (ide7). Each exe reached Grove Street with the scene hook.
  vs2010's projects also built in Visual Studio 2026 with `/p:PlatformToolset=v145` up to the link's
  `legacy_stdio_definitions.lib`, which VC10's C runtime doesn't need. The current Normal hasn't been built since.
- **Matching**, all four solutions, none through `build.py`: vs2025 by `devenv /build "Matching|Win32"` and MSBuild,
  vs2010 by `devenv /build` and .NET Framework 4's MSBuild (`ide\matching.targets`), vs2005 by VCBuild 8, vs2002 by its
  steps replayed under wine on Linux; each `build\gta_sa.exe` is `link/gta_sa.sha256`'s.
- **The error list**: cl's `file(line): error C2065` (a deliberate error in a scratch copy) is an MSBuild error on the
  file and line in Visual Studio 2026 (win4, sa_modern#4838), and so are matching.targets' `GTASA0006` errors for missing
  prerequisites.
- **Debugging**: Normal's exe needs the game's folder as its working directory, which the projects set for Visual Studio 2010 and
  later (in VS2005 it's the `.user` file's: set it in the project's Debugging properties).

Tried in the IDEs themselves by the user (2026-12-03, sa_modern#4900): VS.NET 2002 on Windows XP (Matching), VS2005 (Normal and
Matching) and VS2010 (Normal and Matching) all build and work (Normal as it was then). Not tried: Visual Studio
2026's Build menu (its `devenv /build` is the same build).
