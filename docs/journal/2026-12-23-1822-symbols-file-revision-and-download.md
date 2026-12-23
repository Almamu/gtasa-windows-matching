# 2026-12-23: the symbols file's revision, and a download for retail 1.0 (#46)

gtasamf (gtasa-multiplatform-modding, spec 003) will load the game's symbols file from next to the exe, and needs
every address file to say which source and revision it came from.

## Done

- **The revision field.** `tools/linksymbols.py` appends `, revision <commit>` to every symbols file's first line:
  `git rev-parse HEAD`, `-dirty` when a tracked file differs from it (git describe --dirty's check: the index refreshed,
  then diff-index against HEAD; untracked files don't count), `unknown` with no repository or no git. It's last, so a
  reader splitting the earlier fields (README.md's C example reads `, base `) still works. All three cases were run by
  hand: clean, dirty, outside a repository.
- **The download.** report.yml's run on main uploads `build/gta_sa.symbols.txt` as an artifact, and a second job, the only one
  with `contents: write`, checks its first line (the compact exe's sha256 from link/gta_sa.sha256, revision exactly
  this commit with no `-dirty`), then replaces the `symbols` release's asset and moves the `symbols` tag to the commit.
  The address stays the same:
  `https://github.com/Almamu/gtasa-windows-matching/releases/download/symbols/gta_sa.symbols.txt`. verify.yml uploads
  the pull request's file as an artifact for 7 days, so a change to its format can be seen before it lands.

## Decided

- A release asset rather than a CI artifact: artifacts expire and need a GitHub login to download.
- The build job stays read-only; the write token is only in the job that publishes.

## Next

- The first push to main after this creates the release. Check that the run's `symbols` job worked and the address
  downloads.
