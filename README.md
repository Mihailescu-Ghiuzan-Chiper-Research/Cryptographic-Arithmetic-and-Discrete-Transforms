# Efficient Building Blocks for Cryptography and Data Security

Computational research artifacts for *Efficient Building Blocks for Cryptography and Data Security: A Comprehensive Review of Arithmetic Operators and Discrete Transforms*, by Eduard Mihăilescu, Mihai Ghiuzan and Doru-Florin Chiper.

## Analytical scope

The repository provides the bibliographic evidence register, source-level classifications, relation coding, numerical inputs, executable analysis and reference outputs supporting the review. The analytical corpus comprises 84 distinct records, including 82 technical or normative sources and two reporting guides. The manuscript cites 70 of these records and three additional review-design references. The coverage assessment of 26 additional publications constitutes a separate evidence set.

The seven classification dimensions are mathematical (M), functional (F), algorithmic (A), numerical (N), architectural (H), performance (P) and security (S). Relation codes R1–R7 represent functional admissibility, cost redistribution, dependency conservation, resource-limited concurrency, cost composition, application-specific security and security-conditioned implementation. D denotes a source-documented mechanism or requirement; C denotes contextual evidence. The coding basis and scope of each record are specified in the data tables.

## Reproduction

Requirements: Python 3.9 or later; standard library only. Run the following commands from the repository root:

```sh
python reproduce.py
python verify_search_snapshot.py
python verify_coverage_assessment.py
python verify_evidence_traceability.py
```

`reproduce.py` reconstructs the SQLite corpus and relation tables in memory, checks the citation crosswalk, reproduces the relation counts and 13 quantitative comparisons, evaluates design scenarios A and C, and invokes `verify_transform_schedule.py` for scenario B. The search and coverage verification scripts reconcile the 49 observed result pages and verify the identity, selection and relation mappings of the 26 coverage publications. `verify_evidence_traceability.py` checks the focal-appraisal source identifiers, manuscript reference numbers, relation assignments and grade distribution. The scripts generate the reference outputs in `results/`. `SHA256SUMS.txt` records the SHA-256 digest of each supplied artifact; the original publications are identified by their persistent locators.

## Data and file organization

| File or group | Scientific content |
| --- | --- |
| `corpus.json`, `S1_bibliography.csv`, `S2_dimensions.csv` | Bibliographic identity, provenance, source basis and seven-dimensional classification. |
| `methodology_references.json` | Three review-design references, separate from the analytical corpus. |
| `S3a_search_themes.csv`–`S3g_identification_routes.csv` | Search themes, eligibility rules, corpus queries, executed search expressions, observed result pages, additional-publication assessments and identification-route documentation. |
| `literature_search_observations.json`, `literature_search_snapshot.json` | Observed search records and reconciled bibliographic dispositions. |
| `coverage_assessment.json`, `coverage_source_manifest.json`, `coverage_relation_summary.csv` | Publication-level coverage assessments, persistent identifiers, verification expressions and relation frequencies. |
| `S4a_representative_mechanisms.csv`–`S4c_relation_distribution.csv` | Representative mechanisms, source-to-relation assignments and relation distribution. |
| `S5_quantitative_inputs.csv`, `quantitative_inputs.json` | Published values, evaluation conditions, calculations and source references for comparisons C01–C13. |
| `S6a_constraints.csv`–`S6c_sensitivity.csv`, `S7_schedule.csv`, `S8a_constraints.csv`, `S8b_feasibility.csv` | Supplementary analytical design scenarios A–C: constraints, scheduling and feasibility. |
| `Table10_lane_bounds.csv`, `Table11_RNS_alternatives.csv` | Machine-readable data for manuscript Tables 10 and 11. |
| `S9a_PRISMA2020.csv`, `S9b_bibliographic_composition.csv`, `S9c_PRISMA_ScR.csv` | Reporting crosswalks and corpus composition. |
| `S10_claim_appraisal.csv`, `S11_synthesis_traceability.csv` | Ten focal propositions with evidence-strength grades and inference boundaries; source-to-contribution traceability. |
| `results/` | Reproduced corpus queries, relation counts, numerical comparisons, scenario outputs and focal-appraisal summary. |

The analytical corpus combines 55 records from thematic literature searches, 20 from an established bibliographic collection, five additional records identified through bibliographic citations, and four from focused thematic searches. The established collection comprised 267 entries before bibliographic reconciliation and 184 distinct records after reconciliation of 83 repeated entries. The source identifiers in S1 and `results/Q6_source_locators.csv` link the analytical classifications to the original publications through persistent publication locators. The authors applied a common eligibility, evidence-extraction and coding framework in their collaborative research. Table S3(g) describes the literature-identification routes, retrieval approaches and corpus composition. The review covers literature through 2026. The retained records and source locators document the analytical corpus. The complementary search records describe relevance-ranked indexed publication pages, including the observed result batches, domain restrictions, and DOI/title reconciliation. The archived search observations and persistent publication locators support reproduction of the complementary coverage analysis.

## Analytical verification and interpretation

The WHT–NTT analysis enumerates 256-point stage schedules and verifies bank assignment, index coverage and equality of conventional and reordered outputs on all 256 coordinate basis vectors for each transform. The computed issue-cycle bounds apply to the stated memory-service and arithmetic-capacity assumptions; physical pipeline and stage-transition latency are separate quantities.

The numerical comparisons use the published configurations and inputs listed in S5. Source-reported measurements and values derived by the review are identified separately. Figures 3, 5 and 6 of the manuscript correspond to Tables S4(c), S5 (C06) and S7, respectively. The review design is described in Section 2.1 of the manuscript; the reporting crosswalks correspond to Supplementary File S1.

Claim-level appraisal distinguishes normative or mathematical propositions, bounded direct empirical or implementation evidence, and provisional or cross-context inferences. Strong, Moderate and Limited describe the support for each scoped proposition; the selected ten propositions cover R1–R7. Table S11 separates source-reported evidence, comparative review calculations and original analytical synthesis.
