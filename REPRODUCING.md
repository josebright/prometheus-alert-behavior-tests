# Reproducing the Prometheus alert-rule pilot

The commands below use the **camera-ready-v1.0.0** release asset `alert-study.zip`, which contains the saved responses, frozen inputs, replay scripts and historical scores. GitHub’s automatically generated source archives contain the repository checkout only. Run the commands in a new directory. [Public release](https://github.com/josebright/prometheus-alert-behavior-tests/releases/tag/camera-ready-v1.0.0) · [Download alert-study.zip](https://github.com/josebright/prometheus-alert-behavior-tests/releases/download/camera-ready-v1.0.0/alert-study.zip) · [Download checksum](https://github.com/josebright/prometheus-alert-behavior-tests/releases/download/camera-ready-v1.0.0/alert-study.zip.sha256)

## Setup

The supported setup is Apple Silicon with Python 3.14.6 and Docker Desktop 4.95.0 (client and engine 29.8.2), running Linux ARM64 containers. Allow Docker to mount the checkout. The scorer verifies promtool 3.15.1, the image digest/platform, both Python dependency versions and the hashes inside the container. The image and wheels are external dependencies. Fetch them during setup. Scoring uses network-disabled containers and needs no provider account or API key.

```sh
asset_base=https://github.com/josebright/prometheus-alert-behavior-tests/releases/download/camera-ready-v1.0.0
curl -fL --output alert-study.zip "$asset_base/alert-study.zip"
curl -fL --output alert-study.zip.sha256 "$asset_base/alert-study.zip.sha256"
shasum -a 256 -c alert-study.zip.sha256
unzip alert-study.zip -d alert-study
cd alert-study
shasum -a 256 -c SHA256SUMS
python3.14 -m venv .venv
.venv/bin/python -m pip install -r requirements-stage3a.txt
docker pull --platform linux/arm64 "$(cat prometheus-image.txt)"
```

## Rebuild from historical evidence

```sh
.venv/bin/python -B scripts/paper_tables.py
```

This verifies candidate and scorer input hashes, checks the 42 predeclared control expectations and re-parses the archived behaviour diagnostics against the frozen tests. It prints Tables 1 and 2 and the generated-rule rejection count. It can run without Docker.

## Re-execute promtool and rebuild the tables

In the new extraction, run the following block from its root. Use a fresh extraction for each complete run so the shell globs each select one run. The frozen control runner writes its records under `results/stage3a/`. Historical evidence in the package lives under `history/`.

```sh
(
  set -e
  .venv/bin/python -B scripts/validate_stage3a.py --jobs 3
  .venv/bin/python -B scripts/replay_saved.py --output verification/candidates
  .venv/bin/python -B scripts/paper_tables.py \
    --controls results/stage3a/* --replay verification/candidates/* \
    > verification/paper-tables.txt
  cat verification/paper-tables.txt
)
```

The control runner returns 0 when its unit tests and all control classifications match. Individual mutation rejections are expected. The candidate command compares each new six-dimension result, exit code and input inventory to its historical score. Its summary includes scores by slot and task, totals, recorded usage, and the historical unknown-cost reserve. A discrepancy returns exit 2. Consult each run's summary, commands, stdout and stderr for errors.

| Table 1 task | Traces | Checkpoints | Passed/saved | Table 2 designated mutations rejected |
|---|---:|---:|---:|---:|
| R01 | 7 | 37 | 3/3 | 2/2 |
| R02 | 6 | 37 | 3/3 | 2/2 |
| R03 | 8 | 42 | 2/2 | 3/3 |
| R04 | 9 | 47 | 3/3 | 3/3 |
| R05 | 8 | 42 | 3/3 | 2/2 |
| R06 | 9 | 73 | 3/3 | 3/3 |
| Total | 47 | 278 | 17/17 | 15/15 |

The six references and 15 designated mutations are subsets of the 42 controls in the Stage 3A manifest. Earlier Stage 1/2 catalogs have a different scope. Fourteen designated mutations fail behaviour. The R05 missing-environment mutation fails required identity with matching timing. Expected saved-output results are 17 passes on each dimension and 0/17 additional rejections after syntax.

## Claim-to-evidence map

| Paper location or claim | Files in this archive |
|---|---|
| Table 1, task meaning and checkpoint coverage | `requirements/`, `tests/R01.test.yml`, `tests/stage2/R*.test.yml`, `history/controls/candidates/*_reference/*/scenarios.json` |
| Table 2, rejection and the R05 identity distinction | `controls/stage3a/manifest.json`, `history/controls/candidates/mutation_*/*/summary.json` and sibling diagnostics |
| R01 persistence example, ten mismatches | `history/controls/candidates/mutation_R01_no_for/*/scenarios.json` |
| All 42 controls and earlier fixture validation | `history/controls/summary.json`, `history/baseline1/summary.json`, `history/baseline2/summary.json`, `STAGE3A_VALIDATION.md` |
| Three ordered rounds, prompts and settings | `collection/slots.json` (plan), `slots.json` (observed mapping), `prompts/collection-draft/`, `requests/`, `collection/settings.selected.json` |
| Original attempt and original freeze | `history/20261105T145211.528182Z/`, `history/slots/*/attempt.json`, `PROVENANCE.json` |
| Audit of eight outcomes, amendment after inspection | `history/20261105T145726.219088Z-audit/`, `history/pre-continuation/`, `collection/CONTINUATION_AMENDMENT.md` |
| Continuation of nine slots, unknown R03-G02 | `history/20261105T195634.925879Z/`, including recovery assessment, freeze and summary |
| Six scoring dimensions, repeated outputs, 0/17 | `candidates/`, `slots.json`, `history/slots/*/score/`, `history/slots/*/analysis.json` and saved response bodies |
| Engine, dependencies and implementation | `prometheus-image.txt`, `requirements-stage3a.txt`, `scripts/score_candidate.py`, `scripts/stage3a/`, historical score summaries, `history/continuation-code/` |

The local PDF and paper source were used to identify claims. The public proposal contains the evaluation materials. The reported tasks, fixtures and reference rules were developed together. They share assumptions about complete, finite input and stable labels. Repeats are grouped by task and checkpoint mismatches within a trace can be correlated. These synthetic tests do not establish production safety or general model reliability.

Fresh model generation is a separate experiment and may produce different outputs. The generation model was an alias without a verified immutable snapshot. The continuation amendment was made after the first eight results were known. Keep exact duplicates and exclude R03-G02 from every pass/fail denominator. No saved response body or response ID exists for that request. The billing amount is unknown.
