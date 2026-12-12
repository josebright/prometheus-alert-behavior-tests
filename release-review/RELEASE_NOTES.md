# Camera-ready reproducibility candidate

Proposed tag `camera-ready-v1.0.0-rc1`. **Draft pending author approval of the sharing copy and licence choices.**

The proposed evidence asset is `alert-study.zip`, 808,336 bytes, SHA-256 `2f33abc85b911836908709dc9baf90caaf2fb4c6d85c0653e926108bd906e70f`. The companion `alert-study.zip.sha256` can be verified with `shasum -a 256 -c alert-study.zip.sha256` from the directory containing both files. Extract into a new directory and follow the enclosed REPRODUCING.md. GitHub-generated source archives contain the repository checkout. The custom ZIP adds the 17 unchanged saved responses, exact requests and prompts, frozen inputs, source snapshots and historical records.

The saved ARM64 replay reproduced both paper tables and matched all 42 control expectations. Six references passed 278 checkpoints. Fifteen syntax-valid designated mutations were rejected, including one identity-only rejection. All 17 saved outputs passed all six dimensions. The interrupted slot R03-G02 has no observed output. No generation or retrieval was attempted during replay.

The original freeze was based on `28de8721c5e1c32135c29761fa148d038d57fb18` with uncommitted files. The continuation recorded `90749447d2c17cb0300fa520a3939376efe15f5f`. Package assembly used the source tree at `6c5c48da60a4c929ca24681fbbd03a780d8a3bc6` and historical snapshots. The replay programs and package documentation were committed at `dc33f6338396d27fb7805ca0e4b900139061bee3`. The draft targets the later commit adding the public verification materials. The verified ZIP bytes predate that documentation commit.

Review the file inventory, provenance, redactions, prior failed rehearsal and licence decisions in the repository's `release-review/` directory. No author licence has been selected.
