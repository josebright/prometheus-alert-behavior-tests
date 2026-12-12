# Reproducibility review

**The clean ARM64 replay reproduced Tables 1 and 2.** On 12 December 2026 the frozen engine scored the 17 saved outputs and 42 controls from an isolated checkout built entirely from the pre-licensing ZIP. A later review verified the archive bytes, individual evidence records and GitHub comparison without rerunning the engine. The proposed tag is `camera-ready-v1.0.0-rc1`. The author approved MIT and CC BY 4.0 in commit `b99cd183de9193fdf8853b1ffcc25bb50f68dbdb`. Publication awaits final package review.

| Evidence | Result | Review file |
|---|---|---|
| Six reference rules | 47 traces, 278 firing-set checkpoints, all passed | Per-task counts in [REPLAY_SUMMARY.json](REPLAY_SUMMARY.json) |
| 15 designated mutations | All accepted by syntax and rejected by behaviour or required identity. Fourteen failed behaviour. R05 dropping the environment label passed behaviour and failed identity. Some mutations affected both dimensions. | Per-mutation outcomes in [REPLAY_SUMMARY.json](REPLAY_SUMMARY.json) |
| 42 predeclared controls | All matched their expectations, including the references and designated mutations. Eight scorer exits were 0 and 34 expected rejections were 1. The control runner exited 0. | [Successful replay records](verification/arm64-replay.zip) |
| Saved output cohort | Each of 17 new score records matched the historical candidate SHA-256, frozen input hashes, exit code and six dimensions. All passed response format, syntax, structural contract, metadata, required identity and behaviour. Additional behavioural or identity rejections after syntax were 0/17. | Slot-indexed historical and replay record paths in [REPLAY_SUMMARY.json](REPLAY_SUMMARY.json) |
| Interrupted slot | R03-G02 has an attempt and request, no saved response ID or body, and no score. Both runs exclude it from the denominator. | Archive `slots.json`, `history/slots/R03-G02/` and the continuation recovery assessment |
| Paper tables | The tables rebuilt from the historical records and the tables rebuilt from fresh promtool results match byte for byte. SHA-256 `2e4693c033e2e72d587957a044240a801077d11f1ccb5d1b8baa0e51d505ef08`. | [Historical reconstruction](verification/paper-tables.txt) · [Fresh reconstruction](verification/arm64-paper-tables.txt) |

## Historical evidence and Git comparison

The private source was `collection-review-20261105T195634.925879Z.zip`, SHA-256 `696094c5cef234736a7b1a9f70c4ae00c924609334050b5d7af8db68dbc1ca64`. The source audit checked its 2,076 members, member checksums, matching backup and the original, audit and continuation preservation inventories. The eight original candidates and nine continuation candidates are mapped to six tasks and 18 preassigned slots. Exact duplicate responses retain separate slot records. The continuation amendment followed observation of the first eight results. [Source audit](verification/source-audit.json)

| Revision | Role |
|---|---|
| `28de8721c5e1c32135c29761fa148d038d57fb18` | Original generation base. The freeze in `history/20261105T145211.528182Z/freeze-manifest.json` lists 35 uncommitted paths, including adapter code, fixtures, tests, collection scripts, settings and a report. Its 117 input hashes identify captured bytes. A commit alone cannot recover this working tree. |
| `90749447d2c17cb0300fa520a3939376efe15f5f` | Continuation code revision. Its freeze records an empty uncommitted list and eight file hashes for `history/continuation-code/`. The interrupted original's summary still reports collecting. The separate audit supplied its eight completed scores. |
| `6c5c48da60a4c929ca24681fbbd03a780d8a3bc6` | Tracked study/report revision used alongside frozen sources for package assembly. The ZIP preserves both the earlier source-archive report and its later tracked editorial revision. |
| `dc33f6338396d27fb7805ca0e4b900139061bee3` | Packaging documentation and replay-script commit. This was the GitHub main tip inspected before preparing the public review. |

All 156 paths tracked at that GitHub tip exist in the ZIP. Of those, 153 are byte-identical. The ZIP uses the historical collection versions of `scripts/package_collection.py`, `scripts/run_collection.py` and `tests/test_collection_adapter.py`. The replayed ZIP contained another 537 archive-only files. The licence revision adds three more. Each archive member's size, SHA-256, comparison status and applicable source hashes are listed in [FILE_INVENTORY.tsv](FILE_INVENTORY.tsv). The December review commit `2d572b3987ca7fc99e0e29e28c7c306574f8cb8c` added public review records and revised README.md and REPRODUCING.md to explain access. The frozen archive retains its reviewed documentation. The replay scripts already on GitHub match those used in the successful test.

## Clean-checkout commands and environment

The rehearsal used an Apple Silicon ARM64 host, Python 3.14.6, PyYAML 6.0.3, promql-parser 0.11.0, Docker Desktop 4.95.0 (242831), client and engine 29.8.2, and Linux ARM64 promtool 3.15.1 at revision `bae3eced0a5369e050e83ea73bc381d7c4b1a719`. The image was `prom/prometheus@sha256:fa3302279710be2f21a8301ec17a8b4f2301fd829bd113839b3b6b02b6f191a2`. Wheels and container image are external prerequisites. Candidate containers used `--network none` and read-only mounts. Replay requires no provider account or API key.

The following commands show the successful rehearsal against the pre-licensing ZIP. Set `review` to the directory containing the two draft assets. Directory variables replace local machine paths. On the test host `git` and `python3.14` resolved to Homebrew executables.

```sh
set -eu
cd "$review"
shasum -a 256 -c alert-study.zip.sha256
bundle="$PWD/alert-study.zip"
work=$(mktemp -d)
cd "$work"
unzip -q "$bundle" -d seed
cd seed
git init -q
git -c core.autocrlf=false add -f .
git -c user.name=Review -c user.email=review@localhost -c commit.gpgsign=false commit -qm 'Exact ZIP contents'
cd ..
git clone -q --no-local seed checkout
cd checkout
shasum -a 256 -c SHA256SUMS > ../checksums.log
python3.14 -m venv .venv
.venv/bin/python -m pip install -r requirements-stage3a.txt
docker pull --platform linux/arm64 "$(cat prometheus-image.txt)"
.venv/bin/python -B scripts/paper_tables.py > ../historical-tables.txt
.venv/bin/python -B scripts/validate_stage3a.py --jobs 3
.venv/bin/python -B scripts/replay_saved.py --output verification/candidates
.venv/bin/python -B scripts/paper_tables.py --controls results/stage3a/* --replay verification/candidates/* > verification/paper-tables.txt
cat verification/paper-tables.txt
```

Setup, historical reconstruction, validation, saved-output replay and fresh table reconstruction each exited 0 in the successful run. The control runner also executed 15 unit tests successfully. Exact subprocess argument arrays, timestamps and exit codes are in the per-item `commands.json` files. In the fresh log ZIP the controls are under `results/stage3a/20261212T132331.821504Z/` and saved scores under `verification/candidates/20261212T132432.269884Z/`. The corresponding November scores live under `history/` in the evidence ZIP.

**Integrity of the replayed ZIP.** The outer ZIP checksum and all 692 internal payload checksums passed before execution. After execution, the original rehearsal compared all 693 tracked checkout files, including SHA256SUMS itself, to the ZIP. This review repeated the byte comparison against the preserved checkout, verified both ZIPs' internal manifests and matched all 643 mapped historical source files against their private-original and sharing-copy hashes. The successful extraction-only run confirms the archive contains every local input needed by the documented replay commands. [Successful run and integrity records](verification/arm64-replay.zip) · [Package and review checksums](SHA256SUMS)

## Final packaging verification

The verified rehearsal used the 808,336-byte ZIP with SHA-256 `2f33abc85b911836908709dc9baf90caaf2fb4c6d85c0653e926108bd906e70f`. Its verification logs remain archived under that digest. The licensed draft ZIP is **817,029 bytes** with SHA-256 `9ab42d93feac3e8ce5c7e875b4b92cc6a95deeb4785f66735ae988d35fc80dba`.

An exhaustive comparison found zero removed paths and 691 byte-identical prior members. The two changed prior members are the packaging notes (`RELEASE-NOTES.md`) and the internal `SHA256SUMS`. The three additions are `LICENSES/MIT.txt`, `LICENSES/CC-BY-4.0.txt` and `LICENSE_SCOPE.md`. The new archive passed ZIP integrity checks and all 695 internal payload checksums. All 643 mapped historical records matched their sharing-copy hashes. All 117 frozen input hashes matched. Checks covered the documented replay entry points, requirements lock, image pin, task fixtures, 42 control paths, 18 slot mappings and 17 candidate/score pairs. R03-G02 still has no candidate or score. The licence revision changed no execution inputs, code or test expectations, so the successful ARM64 run supplies the execution evidence for this release.

## Failed attempts and limits

- The first December rehearsal installed the pinned packages, passed the unit tests and rebuilt the historical tables. Docker Desktop's engine socket was unavailable. The control runner and saved-output runner both exited 2 before promtool execution. All 59 item records reported infrastructure failures. A later fresh checkout succeeded when the engine became available. [Earlier outcomes](verification/engine-rehearsal.json) · [Socket error](verification/docker-version.stderr)
- In November, two Stage 2 runs exited 2. The first exposed a diagnostic parser issue. The second reported an unexplained YAML error for a previously accepted rule. The recorded successful run used distinct mount directories. Stage 3A also preserved the earlier 40-control validation and subsequent additions. [Stage 2 history](../STAGE2_VALIDATION.md) · [Stage 3A history](../STAGE3A_VALIDATION.md)
- The tests exercise complete synthetic samples and finite checkpoints within six researcher-designed tasks. They do not establish independent oracle correctness, production safety or general model reliability. The actual completion and cost of R03-G02, billing totals, and immutable model weights are unverified. A fresh generation would be a separate experiment and may produce different responses.

## Sharing review

The review examined proposed file names and content, including decompressed members of the evidence and replay ZIPs, for credential formats, secret-bearing headers, private keys, local account paths, email addresses and unrelated private information. The credential marker in historical scanner code is a test literal. The local Git seed identity shown above is synthetic. Study timestamps, model identifiers, request and response correlation IDs and known usage are retained as research provenance. No credential value or unrelated personal information was identified by this review. The author still needs to approve disclosure of the retained metadata.

The private source archive documents 123 earlier path-redacted files. For this separate sharing copy, PROVENANCE.json records 81 derived files with local path substitutions and four envelopes whose opaque provider encrypted-content field was replaced with null. Both SHA-256 values are recorded for each change. The other 13 raw bodies and all 17 candidate texts are byte-identical to their sources. The verification log archive masks checkout paths and records hash changes in its verification.json. No historical results or private originals were edited. [Licence and publication decisions](LICENSING_DECISIONS.md)

To verify the review manifest with standard tools, place both draft assets in `release-review/` alongside the tracked materials, then run `shasum -a 256 -c SHA256SUMS` from that directory. In the source-only checkout the evidence ZIP is absent. Its detached checksum is tracked for comparison with the draft asset.
