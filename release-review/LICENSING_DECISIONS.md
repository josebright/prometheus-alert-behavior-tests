# Licence and redistribution decisions

## Author decision — 12 December 2026

Uchenna Bright Ugwumadu approved MIT for his original study code and CC BY 4.0 for his authored research documentation and data. This approval applies to material he owns; it does not relicense third-party components or establish exclusive copyright in model-generated content.

Implementation remains pending: add the licence texts and an explicit scope map to the repository and sharing package, preserve historical evidence bytes, and regenerate package inventories and checksums. The approval recorded here concerns licence choices; the release remains a draft.

## Provider terms checked

OpenAI's published Services Agreement, effective 1 January 2026, section 4.1 assigns OpenAI's rights, if any, in Output to the customer to the extent permitted by law. Section 4.4 notes that outputs may not be unique. This supports sharing generated outputs under the standard agreement; it does not establish the collection account's particular contractual arrangements, third-party rights, or blanket ownership of provider metadata.

Source: https://openai.com/policies/services-agreement/ (checked 12 December 2026).

## Earlier inventory review

The following inventory records the checks and unresolved scope questions made before the author's licence selection. References below to selecting code/text/data licences are superseded by the decision above.

| Material | Where to review | Existing evidence and decision |
|---|---|---|
| Study code | `scripts/`, Python tests, historical source snapshots, replay scripts | Confirm contributors and institutional or co-author rights. Select the software licence and copyright notices. Preserve the historical snapshots and record licence scope separately. |
| Study text and authored test data | Requirements, prompt texts, exact request bodies, reference and mutated rules, fixtures, control manifests, documentation and tables | Confirm ownership and attribution, including any adapted examples. Choose terms for text and data and decide whether they differ from software terms. |
| Model-generated rules | 17 files in `candidates/`, matching text in analysis and response records | Confirm the agreement applicable to the collection account and collection date, rights to share outputs and how to label duplicates and model authorship. The records include no author-approved output licence or signed service agreement. |
| Provider metadata and experiment records | `history/slots/`, freezes, analysis, usage, model and request identifiers, timestamps, diagnostics | Decide which identifiers and response fields may be released under the applicable agreement. Review the four redacted envelopes and attribution for tool-produced diagnostics. Approve any licence for the author's compilation separately. |
| Verification materials | Public replay summaries, stdout/stderr, hashes and file inventory | Decide which study data terms apply to these derived records. Preserve the history of failed runs and path replacements. |
| External dependencies and third-party material | `prometheus-image.txt`, `requirements-stage3a.txt`, tool-version logs, cited documentation | The inventory contains no vendored wheel, Docker image, manuscript, publisher template or identified standalone upstream source distribution. Confirm any excerpt or adapted rule independently. Dependencies are fetched separately for replay. |

PyYAML 6.0.3 declares MIT in its installed wheel metadata. The installed promql-parser 0.11.0 wheel includes an MIT licence for its Python bindings. The Prometheus project publishes an Apache-2.0 licence. Those upstream notices concern their respective components. They cannot settle rights in study files, the entire container image, or every transitive dependency. Any future redistribution of binaries requires its own component and notice review. [PyYAML 6.0.3](https://pypi.org/project/PyYAML/6.0.3/) · [promql-parser 0.11.0](https://pypi.org/project/promql-parser/0.11.0/) · [Prometheus licence](https://github.com/prometheus/prometheus/blob/main/LICENSE)

Python and Docker Desktop are external runtime prerequisites. Confirm citation, author attribution and venue requirements, approve the public file inventory and record the chosen terms before authorizing publication. No licence has been added by this review.
