# Camera-ready reproducibility candidate

Proposed tag `camera-ready-v1.0.0-rc1`. **Unpublished draft pending final package review.**

The proposed evidence asset is `alert-study.zip`, 817,029 bytes, SHA-256 `9ab42d93feac3e8ce5c7e875b4b92cc6a95deeb4785f66735ae988d35fc80dba`. The companion `alert-study.zip.sha256` can be verified with `shasum -a 256 -c alert-study.zip.sha256` from the directory containing both files. Extract into a new directory and follow the enclosed REPRODUCING.md. GitHub-generated source archives contain the repository checkout. The custom ZIP adds the 17 unchanged saved responses, exact requests and prompts, frozen inputs, source snapshots and historical records.

The saved ARM64 replay reproduced both paper tables and matched all 42 control expectations. Six references passed 278 checkpoints. Fifteen syntax-valid designated mutations were rejected, including one identity-only rejection. All 17 saved outputs passed all six dimensions. The interrupted slot R03-G02 has no observed output. No generation or retrieval was attempted during replay.

The original freeze was based on `28de8721c5e1c32135c29761fa148d038d57fb18` with uncommitted files. The continuation recorded `90749447d2c17cb0300fa520a3939376efe15f5f`. Package assembly used the source tree at `6c5c48da60a4c929ca24681fbbd03a780d8a3bc6` and historical snapshots. The replay programs and package documentation were committed at `dc33f6338396d27fb7805ca0e4b900139061bee3`. The author recorded his licence choices in commit `b99cd183de9193fdf8853b1ffcc25bb50f68dbdb`. The draft targets the subsequent packaging commit that implements that decision.

Original study code is MIT. Authored research documentation and data are CC BY 4.0. The enclosed LICENSE_SCOPE.md gives attribution instructions and the boundaries for generated candidate text, provider-owned content and third-party notices. The new ZIP adds the scope map and both full licence texts. Only packaging notes and the internal checksum list changed among the 693 prior entries. All candidates, prompts, tests, scores, scorer sources and historical records match their replayed bytes. No execution rerun was needed.

The remaining author action is final package review before publication. The repository's `release-review/` directory contains the full inventory, validation report, prior execution logs and documented redactions.
