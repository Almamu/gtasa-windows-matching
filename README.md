# gtasa-pc-matching

> **This is the matching decompilation only:** the code that builds GTA San Andreas PC 1.0's exe byte for byte. The bug fixes (`GTA_FIXES`), the Linux, macOS and 64-bit Windows ports (`GTA_PORT`), the fixed scripts and the releases are in [Almamu/sa_modern](https://github.com/Almamu/sa_modern), which merges this repository as its upstream: nothing here builds anything but the original.


[![Decompiled](https://decompilati.onl/badge/grand-theft-auto-san-andreas-compact-exe.svg)](https://decompilati.onl/projects/grand-theft-auto-san-andreas-compact-exe)
[![Matching](https://decompilati.onl/badge/grand-theft-auto-san-andreas-compact-exe/matching.svg)](https://decompilati.onl/projects/grand-theft-auto-san-andreas-compact-exe)
[![Functions](https://decompilati.onl/badge/grand-theft-auto-san-andreas-compact-exe/functions.svg)](https://decompilati.onl/projects/grand-theft-auto-san-andreas-compact-exe)

A byte-matching decompilation of *Grand Theft Auto: San Andreas* 1.0 for PC, using the compact executable as its base.

This repository doesn't contain the game: you need your own copy to play what it builds. The executable's disassembly
is tracked in `asm/`, split by function, and rebuilds it byte for byte. Functions leave `asm/` one at a time as they're
translated to C++ in `src/`, and a linker script puts them in their place. Only the game's code and RenderWare get
decompiled: libraries are imported where they can be found.

## Getting started

A matching build needs no game files: only this repository, a toolchain of 2002-2003 compilers and SDKs in `deps/`, and
a few modern tools to run them. VS.NET 2002's LINK 7.0 links it, as the original was, and it makes two exes: the
compact exe (`build/gta_sa.exe`), the original's byte for byte, and the normal exe (`build/gta_sa_normal.exe`), LINK's
own link with no SecuROM pass and no other pass after it, which isn't checked. It ends in `matches` when the compact exe
is the original's.

### 1. Clone, and the tools that run the build

```sh
git clone https://github.com/Almamu/gtasa-pc-matching
cd gtasa-pc-matching
```

- **Linux, with Nix** (what the project is built with every day): install [Nix](https://nixos.org/download/) and
  [devenv](https://devenv.sh/getting-started/), then `direnv allow` (with direnv) or `devenv shell`. That shell has
  everything below: wine, Python with `pefile` and `capstone`, and what `tools/extract-deps.sh` unpacks with.
- **Linux, without Nix**: Python 3.8 or later with `pip install pefile capstone`; wine that runs 32-bit Windows programs
  (a WoW64 build, or `wine32` alongside `wine64`); and for way (b) below
  `unzip`, `7zz` (the `7zip` package, 7-Zip 21 or later), `msitools` and `unar`. Only the Nix shell is tried here.
  The compilers run in a wine prefix of the build's own, `deps/wine`, made at the first build.
- **Windows**: Python 3.8 or later from python.org (not the Microsoft Store's stub), with `py -3 -m pip install pefile
  capstone`. The compilers and LINK 7.0 run natively, with no wine, and nothing of MSYS2 is needed to build (GNU ld
  was, until sa_modern#4478). Building from Visual Studio needs no Python at all (below).

What needs Python: `tools/build.py` (Python 3 alone) and the checking and decompiling tools (`pefile` and `capstone`
for try-func.py, report.py, check-relocation.py, securom.py). The compact exe's own post-build steps don't: the
post-link patcher and the SecuROM pass are C programs the build compiles with the toolchain's cl 13, the SecuROM
pass with capstone's C library from `thirdparty/capstone-5.0.9` (sa_modern#4822).
  Clone with `git clone -c core.longpaths=true ...`: some of `docs/`'s file names are over 200 characters, which Git
  for Windows can't check out under a folder of more than 28 characters without it ("Filename too long"). The
  build reads none of them.

### 2. The toolchain in `deps/`, one of three ways

`deps/` is gitignored: nothing of it is ever committed. Whichever way you take, the build checks each piece before it
starts and names what's missing.

**(a) The prepared zip.** [gtasa-buildtools.zip](https://gtasa.alma.mu/gtasa-buildtools.zip?v=b0b471995898c6ea75ee4750be2c8bfc3e3439a063eb51770ea87e9ca369638d) (136,589,353 bytes)
holds everything the build needs, already unpacked, as `tools/package-deps.py` makes it, with VC10 for
`tools/dual.py` as well. It's the third-party compilers and SDKs, for building only, and no game files. Its sha256 is
in [tools/deps-zip.sha256](tools/deps-zip.sha256), which changes whenever the zip is updated, so check against the
one in your checkout. The download names the zip by the start of that sha256 (`?v=`), as the server's cache keeps the
plain URL's old copy for a long time:

```sh
curl -fL -o gtasa-buildtools.zip "https://gtasa.alma.mu/gtasa-buildtools.zip?v=$(cut -c1-64 tools/deps-zip.sha256)"
echo "$(cat tools/deps-zip.sha256)  gtasa-buildtools.zip" | sha256sum -c
unzip gtasa-buildtools.zip        # in the repository's root: its paths start with deps/
```

On Windows, download it into the repository's root (the link above, or the URL with `?v=` and the first 16
characters of `tools\deps-zip.sha256`), then in PowerShell compare `(Get-FileHash
gtasa-buildtools.zip).Hash` with `tools\deps-zip.sha256` (case aside) and `Expand-Archive gtasa-buildtools.zip
-DestinationPath .`.

**(b) From the original downloads.** `tools/fetch-deps.py` downloads each piece from a public copy of its original
release (about 2.5 GB, mostly VS.NET 2002's disc image from the Internet Archive) and checks each file's sha256;
`tools/extract-deps.sh` then unpacks only what the build uses. Microsoft's, Apple's and vorbis.com's are copies of their
releases (discs or downloads) kept by the Internet Archive or a mirror; RenderWare 3.6's SDK and Creative's EAX files have
no publisher's download left, and come from the copies `tools/fetch-deps.py` names with each.

```sh
python3 tools/fetch-deps.py       # or tools/fetch-deps.sh; py -3 tools\fetch-deps.py on Windows
bash tools/extract-deps.sh        # bash: on Windows, from an MSYS2 shell (below)
```

A download that's cut off goes on from where it stopped when you run it again. No game file is downloaded (step 3).
On Windows, `extract-deps.sh` runs from an MSYS2
shell with `pacman -S unzip mingw-w64-x86_64-7zip mingw-w64-x86_64-msitools` (its `7z.exe` copied as `7zz.exe`, with
`7z.dll`); it says what it can't find.

**(c) Your own copies.** If you own these products, put their files where the table says (names as written: Linux is
case-sensitive). The library files the build takes code from (LIBCMT, D3DX, `qtmlClient.lib` and the rest) are held to
`tools/libraries/libraries.csv`'s sha256s, so a different version of those is caught rather than built with; VC6's five files
should have the sha256s at the end of `tools/extract-deps.sh`'s VC6 step. Then run `python3 tools/crt-library.py` once:
it writes `deps/vc7/LIB/crt/LIBCMT.LIB`, the LIBCMT LINK 7.0 links with (the zip and `extract-deps.sh` have it made). Any other difference shows as a build that
doesn't match.

| Piece | Where it goes in `deps/` | From an install of it |
|---|---|---|
| VS.NET 2002 (7.0, not 2003's 7.1): cl 13.00.9466, LINK 7.00, ML 7, RC, CVTRES, LIB | `vc7/BIN`, `vc7/INCLUDE`, `vc7/LIB`, `vc7/PLATFORMSDK/Include`, `vc7/PLATFORMSDK/lib` | `Vc7\bin`, `include`, `lib`, `PlatformSDK\Include`, `PlatformSDK\Lib`, with `Common7\IDE\MSPDB70.DLL`, `MSOBJ10.DLL` and the system's `MSVCR70.DLL`, `MSVCP70.DLL` copied into `vc7/BIN` |
| Visual C++ 6.0 SP5 with the Processor Pack (RenderWare's compiler) | `vc6/BIN/CL.EXE`, `C1.DLL`, `C1XX.DLL`, `C2.DLL`, `MSPDB60.DLL` | `VC98\Bin` (SP5's cl, the Processor Pack's `C2.DLL`) and `Common\MSDev98\Bin\MSPDB60.DLL` |
| DirectX 9.0b SDK (2003) | `dx90bsdk/sdk/Include`, `dx90bsdk/sdk/Lib` | its `Include` and `Lib` |
| RenderWare 3.6 SDK (Criterion) | `rw36/RW36/Graphics/rwsdk/include/d3d9` | the SDK's `Graphics\rwsdk\include\d3d9` |
| QuickTime 6 SDK for Windows | `qt6sdk/QT6 SDK (Win)/Interfaces & Libraries/QTDevWin/Libraries/qtmlClient.lib` | the SDK's folder as it unzips |
| Windows Media Format 9 Series SDK | `wmfsdk9/sdk/include`, `wmfsdk9/sdk/lib` | `WMSDK\WMFSDK9\include`, `lib` |
| Ogg Vorbis SDK 1.0.1 for Windows (Nov 2003) | `oggvorbis-win32sdk-1.0.1/include`, `oggvorbis-win32sdk-1.0.1/lib` | its `include` and `lib` |
| Creative's EAX 4.0 SDK: `eax.h` | `eax40/include/eax.h` | the SDK's `eax.h` (rev 1.6.3) |
| Creative's EAX Unified: `eax.lib` | `eax-unified/lib/eax.lib` | the EAX 2.0 or Unified SDK's `eax.lib` |
| Visual C++ 2010 SP1, optional: only for `tools/dual.py` | `vc10/bin`, `vc10/include`, `vc10/lib` | [docs/steam.md](docs/steam.md) |

zlib, libpng, libjpeg, libogg and libvorbis aren't in `deps/`: their releases' files are committed in `thirdparty/`
([docs/third-party.md](docs/third-party.md)).

### 3. Game files: yours, optional, never committed

The build reads no game file. These are for the tools that check or play it, and each is yours to supply (`*.exe` and
`deps/` are gitignored, so none of them can be committed):

| File | What needs it |
|---|---|
| `deps/compact/gta_sa_compact.exe`, the compact exe (sha256 `23343eaae1b8ec10...`, [link/gta_sa.sha256](link/gta_sa.sha256)) | `tools/check-relocation.py`; with it, a build that doesn't match says where it differs. Not needed to build, and not downloaded by any of the ways above |
| `deps/game/`, an installed copy of the game (1.0) | `tools/playtest.py` and `tools/model-ids.py`; its `gta_sa.exe` for `tools/find-rewritten.py` |
| `deps/steam/gta-sa.exe`, the Steam release | `tools/dual.py` ([docs/steam.md](docs/steam.md)) |

### 4. Build

```sh
python3 tools/build.py                          # must end with "matches"
python3 tools/build.py --nonmatching            # everything in src/, drafts included: must print "built"
```

On Windows that's `py -3 tools\build.py`, or open `ide/vs2025/gtasa.sln` (Visual Studio 2012 to 2026; `ide/vs2010/` and
`ide/vs2005/` for those): its **Matching** configuration runs the original's tools from `deps/` (cl 13, VC6, ML, LIB
and LINK 7.0) itself, with no Python (the patcher and the SecuROM pass are C programs it builds too), with anything
that differs in the error list, and its **Normal** configuration (Win32) is the game built by Visual Studio's own compiler, as an
ordinary project, with no Python ([ide/README.md](ide/README.md)). The first build compiles and assembles
everything: about 4 minutes on 24 cores under wine, from a fresh clone; after that, a cache in `build/compiled`
keeps it to what changed. Of `tools/`, the build runs only the tools in [tools/README.md](tools/README.md)'s first group;
the rest are for decompiling and checking. What every build compiles, and how, is `ide/vs2025/`'s projects'
(sa_modern#4817): a new file is added to its project there ([CONTRIBUTING.md](CONTRIBUTING.md#adding-moving-or-removing-a-file)).

**A PDB for the original exe, to step through this source on it** (opt-in, never part of the matching build or the
gates): `tools/build.py --pdb` (after a matching build) compiles every unit again with `/Z7` (the game's, RenderWare's and
the libraries'), each precompiled header made with it too, into `build/pdb/`, with its own cache, and links them from the
same response file. It writes `build/pdb/gta_sa.pdb`, with types, line numbers, parameters and stack locals, and
`build/pdb/gta_sa.exe`, which has to be the compact exe byte for byte (its sha256 is checked), so the PDB describes the
original compact exe at its own addresses. The compact exe's debug directory is zeroed, as the original's is, so nothing
names the PDB: load it by hand.
- **IDA**: File > Load file > PDB file..., pick `gta_sa.pdb`, address 0x400000.
- **x32dbg**: `symload gta_sa, C:\path\to\gta_sa.pdb, 1` in its command bar (the last argument skips the check
  against the exe's missing record).
- **WinDbg**: put it next to the exe as `gta_sa.pdb` (or in a folder on the symbol path), then `.reload /f /i gta_sa.exe`
  (`/i` takes a PDB that nothing names or that doesn't match), and `lm v m gta_sa` to check what was loaded.

What was checked here, under wine: VS.NET 2002's DIA (`msdia20.dll`) and its debug helper library (`dbghelp.dll`) load it
at 0x400000 and give each function's lines, parameters and locals at the compact exe's addresses, and Wine's
`dbghelp` finds it next to the compact exe by name. The three debuggers' steps above are their usual ones, not tried here.

Its source paths are where `build.py` compiled them (`Z:\...` under wine): point the debugger's source path at your
checkout. Locals that `cl` keeps in registers at `/O2` aren't described; parameters and stack locals are. More on what it
holds and why some objects are reordered: [docs/decompiling.md](docs/decompiling.md#a-pdb-for-the-compact-exe-buildpy---pdb).

`tools/check-relocation.py` proves the game can move, and `tools/playtest.py` plays a build with scripted keys. Check what
it shows: a byte match can't tell whether moved code still works, and a build can look fine with no faults.

## Modding: the symbols file

Every build writes a symbols file next to its exe, from that link's own output, so each build (and each later
version of one) says where its own functions and data are: for a modding framework, a debugger or a disassembler
(sa_modern#4750). `tools/linksymbols.py` writes it; nothing needs running by hand.

| Build | Exe | Symbols file | Read from |
|---|---|---|---|
| matching, compact and normal (`build.py`, the IDE's Matching) | `build/gta_sa.exe`, `build/gta_sa_normal.exe` | `build/gta_sa.symbols.txt`, `build/gta_sa_normal.symbols.txt` | what the build places by (`config/`), checked against ld's map, and every other name the map has |
| non-matching, LINK 7.0 (`link7.py --nonmatching`) | `build/link7/gta_sa_nonmatching.exe` | `build/link7/gta_sa_nonmatching.symbols.txt` | LINK 7.0's map |

The format is one `address name` line a symbol, sorted by address, then, after a tab, the readable name where the
linker's is decorated, and last, after another tab, `key:` and the symbol's **key** (both when llvm-undname and
llvm-cxxfilt are on the PATH or in the devenv; CI's shell has them). The first line is a comment naming the build and
the source it was built from:

```
# gta_sa.exe i386 PE, base 0x400000, fixed, sha256 23343eaae1b8ec1091477333cd21c0f59ffcb25fc0e617403c89406379362419, revision e5558b3f02d0e18f45559801adb2b0c247f61d76
00401000 MD5Init
0053bc80 ?Initialise@CGame@@SA_NPBD@Z	public: static bool __cdecl CGame::Initialise(char const *)	key:CGame::Initialise(char const*)
008cd800 ?ms_lodDistScale@CRenderer@@1MA	protected: static float CRenderer::ms_lodDistScale	key:CRenderer::ms_lodDistScale
```

Addresses are where the link put each symbol at the base on that line. `fixed` (the matching exes and `link7.py --nonmatching`'s: no
relocations) means the exe is always loaded there, so the address is the address. Names are the linker's: cl's
decorated names (`?Initialise@CGame@@SA_NPBD@Z`, a C name without its underscore), and the asm's Android names where a
function is still asm in the matching build. The matching build's file is also exactly the compact exe 1.0's. A symbol one build hasn't got just
isn't in its file. Left out, as they aren't names: IDA's placeholders (`sub_`, `unk_`...), names with a `$`, cl's
string and float constants, and the linker's own (import tables, absolute symbols). Several names at one address
(a constructor's C1 and C2, a folded function) each get a line. If a build can't write its file, it says so and fails.

**Keys.** A decorated name changes with things that don't change the symbol: cl encodes a member's access (a public
static datum is `@@2`, a private one `@@0`), so making a member public renames it. The key doesn't: it's the qualified
name and, for a function, its parameter types and a method's `const` (`CStreaming::LoadCdDirectory(char const*,int)`,
`CStreaming::ms_files`), with access, `static`, `virtual`, the return type and the calling convention left out, so a
framework that finds symbols by name (gtasamf) keeps finding them when headers are tidied. The rule is
`tools/symbolkey.py`'s (gtasamf's symbols-file contract, "Keys"), and gtasa-android-matching follows it too, so a key
names the same function in every build's file. A C name is its own key; cl's special members (`` `vftable' ``,
deleting destructors) and a key two addresses would share have none.

`revision` is the commit the build was made from (`git rev-parse HEAD`), with `-dirty` when tracked files had
uncommitted changes (as `git describe --dirty` marks them), or `unknown` when there was no git (a source tarball). It
comes last, so a reader that splits the fields before it still reads them. The `symbols` release publishes the SDK
game manifest instead of this file (below).

**Using it from a mod.** A mod reads the file of the build it's loaded into and adds the difference of bases. On
Windows (an ASI or a DLL injected into gta_sa.exe):

```c
#include <windows.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

/* resolves a name from the symbols file next to the exe: GetModuleHandle(NULL) is where the exe really is */
void *GameSymbol(const char *path, const char *want)
{
    char line[4096], name[2048];
    unsigned long address, base = 0x400000;
    void *found = NULL;
    FILE *f = fopen(path, "r");
    while (f && !found && fgets(line, sizeof line, f)) {
        char *at = strstr(line, ", base ");
        if (line[0] == '#') { if (at) base = strtoul(at + 7, NULL, 16); continue; }
        if (sscanf(line, "%lx %2047[^\t\n]", &address, name) == 2 && !strcmp(name, want))
            found = (char *)GetModuleHandleA(NULL) + (address - base);
    }
    if (f) fclose(f);
    return found;
}

void ModInit(void)   /* from DllMain's DLL_PROCESS_ATTACH, or an ASI loader's entry */
{
    float (*limitRadianAngle)(float) =
        (float (*)(float))GameSymbol("gta_sa.symbols.txt", "?LimitRadianAngle@CGeneral@@SAMM@Z");
    float *lodDistScale = GameSymbol("gta_sa.symbols.txt", "?ms_lodDistScale@CRenderer@@1MA");
    /* limitRadianAngle(7.0f) is 0.716815, *lodDistScale 1.2 */
}
```

**Other tools.** The same file loads into:

- **IDA**: in the Python bar (`File > Script command`),
  `import ida_name; [ida_name.set_name(int(a, 16), n, ida_name.SN_NOCHECK | ida_name.SN_NOWARN | ida_name.SN_FORCE) for a, n in (l.split()[:2] for l in open(r"build/gta_sa.symbols.txt") if not l.startswith("#"))]`
  (give the file's full path; SN_FORCE adds a suffix to the few statics that share a name).
- **Ghidra**: its `ImportSymbolsScript.py` (Script Manager) reads `name address [f|l]`, the other column order:
  `tools/export-symbols.py --format ghidra` writes that for the matching build, to `build/gta_sa.symbols.ghidra.txt`,
  `f` for functions.
- **x64dbg**: `tools/export-symbols.py --format x64dbg` writes a script of `lbl` commands,
  `build/gta_sa.symbols.x64dbg.txt`, for its Script tab (load, then run) with gta_sa.exe loaded.

`tools/export-symbols.py` writes the matching build's names from its link, after `tools/build.py` (to `build/gta_sa.symbols.config.txt`;
`--demangle` adds the readable column, `--literals` the string and float constants).

### The SDK game manifest

The SDK's proposed v1 manifest is written next to each exe as `gta_sa.modding.txt` (`build/gta_sa.modding.txt`,
`build/gta_sa_normal.modding.txt`, `build/link7/gta_sa_nonmatching.modding.txt`), by the same builds that write the
symbols file above, which is unchanged: the manifest is a separate file, not a replacement. `tools/game_manifest.py`
collects the exe's identity (its sha256 as `build_id`, no runtime load base) and ABI, and its unfiltered linker
symbols from LINK's map as RVAs, and reads a PDB next to the exe for layouts when there is one it can read:

```
python3 tools/game_manifest.py build/gta_sa.exe --map build/link7/gta_sa.map
```

The manifest has `[manifest]`, `[abi]` and `[symbols]` sections and, when the debug information gives them, `[type]`,
`[function]`, `[vtable]` and `[global]` sections. Its records are deterministic and its strings escaped.
`symbols_complete` and `layout_complete` describe coverage independently: the matching exes have no PDB next to
them, so their manifests carry the ABI and every symbol with `layout_complete=false` rather than invented layouts.
`--pdb`, `-o`, `--source-revision` and `--require-complete` (which fails after writing an incomplete file, for CI)
adjust the run; `tools/test_game_manifest.py` tests the writer and its readers.

**Download for retail 1.0.** A player with the retail compact 1.0 exe doesn't have to build anything: every build of
`main` that matches publishes its `build/gta_sa.modding.txt` to the `symbols` release, always at the same address:

    https://github.com/Almamu/gtasa-windows-matching/releases/download/symbols/gta_sa.modding.txt

It holds the exe's identity (its sha256 as `build_id`), its ABI and every linker symbol as an RVA — names and
addresses only, no game code or data. Its `source_revision` is the commit it was built from; put it next to
`gta_sa.exe`.

## Contributing

The code is split into chunks, each a
[GitHub issue](https://github.com/Almamu/gtasa-pc-matching/issues?q=is%3Aopen%20is%3Aissue%20label%3Adecomp-chunk)
listing its functions, which you claim by commenting. See [CONTRIBUTING.md](CONTRIBUTING.md),
[docs/workflow.md](docs/workflow.md) and [docs/decompiling.md](docs/decompiling.md). If you're working with an agent, start
with [docs/contributing-with-agents.md](docs/contributing-with-agents.md) and the `match-chunk` skill.

Code and data may only be copied from the Android decompilation (`../gtasa-android`) and its migrated IDA database, and
that's a different compiler and build, so check it against this binary. Everything else comes from reversing it. Don't
look at other GTA decompilations or reimplementations.

## AI-assisted decompilation

A large part of this project's work (the tools, the decompilation setup and the decompiled code) has been done with AI
coding agents (Claude Code), under human supervision and review. That's the main way the project makes progress and it's
expected to stay that way. What follows from it:

- **Nothing is trusted on the AI's say-so.** A function counts as decompiled only when a clean build rebuilds the
  executable byte-identical with it, whoever (or whatever) wrote it.
- **Contributions from AI-assisted work are welcome**, including with your own AI tooling, as long as they meet the same
  standard: the executable stays byte-identical, and nothing is presented as more certain than it is. [CONTRIBUTING.md](CONTRIBUTING.md) and
  [docs/decompiling.md](docs/decompiling.md) are written so that a fresh agent session (or a person) has the context it needs.
- **Names stay honest.** A placeholder (`sub_7A71CB`, `unk_8D6410`, `m_04`) is a valid name. Replace it only when the
  meaning is clear; an invented name is worse than a placeholder.
- **People make the calls that matter:** what gets merged, how the project is organised, and any judgement that isn't
  mechanical verification.

If that makes this a project you'd rather not contribute to, that's a reasonable position; just know it going in.

## Licence

This project's own work (the decompiled source in `src/`, the tools, the build files and the documentation) is free
software under the [GNU General Public License, version 3](LICENSE) or (at your option) any later version.

It doesn't cover, and nothing here grants any right to:

- **The game.** *Grand Theft Auto: San Andreas* and its executables, data and assets belong to Rockstar Games and
  Take-Two Interactive. None of the game's files are in this repository; you need your own copy to play what you build.
- **Third-party libraries in `thirdparty/`.** zlib, libpng and libjpeg are their original releases under their own
  licences, kept with them.
- **The toolchain.** What goes in `deps/` (VS.NET 2002's and VC6's compilers, the DirectX, RenderWare, QuickTime, Windows
  Media, Ogg Vorbis and EAX SDKs) belongs to its publishers and is under their terms; it's used only to build.

This is an unofficial fan project, not affiliated with or endorsed by Rockstar Games, Take-Two Interactive or any of
those publishers.
