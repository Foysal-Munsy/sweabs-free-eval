# Manuscript literature claim and citation audit — 4 December 2026, v1
**Version scope clarification:** This audit concerns the historical public IEEEtran draft and a literature-only candidate trial, not a replacement for a different journal manuscript. The trial main.tex and references.bib are archived by the exact commit below; the historical public main.tex and references.bib were restored byte-for-byte. The [standalone literature candidate](related_work_2026-12-04_candidate.tex) and [supplemental references](references_related_work_2026-12-04_v2.bib) retain the proposed additions for adaptation. Counts below refer to the trial commit, not current active files. The Baltes 2027 year and Sahoo v3 pin are proposed metadata corrections to apply when adapting the candidate.

Audited baseline: main.tex and its four included sections at bfb1812ef2230d0fe0334d74ae9becb7bf23baa7. Revised literature-only manuscript: c10f191bf2b177425e6687777f13766f7d4f0c59. All five TeX sources were retrieved and inspected. Baseline has eight distinct cited keys, sixteen key occurrences (including included files); this corrects the earlier main-file-only count. Revised sources have 22 distinct cited keys, 30 occurrences, 22 active bibliography entries, zero duplicate, missing or unused keys. Exact text outside Related Work in main.tex and all four included sections is unchanged.

## External claim coverage

The following enumerates every external citation-bearing sentence or sentence group, with line references to the revised commit. Source evidence is in the [v1 matrix](../docs/RELATED_WORK_EVIDENCE_AUDIT_2026-12-04_v1.md) and [v2 extension](../docs/RELATED_WORK_EVIDENCE_AUDIT_2026-12-04_v2.md); links there lead to primary records. Abstract-level claims are bounded to what those abstracts support.

| Location | Claim and source key(s) | Verification / limitation |
|---|---|---|
| main:17 sentence 1 | Original SWE-bench patch evaluation (jimenez2024swebench) | ICLR proceedings support benchmark design, not prevalence across all SE agents. |
| main:17 sentence 2 | Binary success hides process | Interpretive observation, supported by following cited process studies, not a quantitative universal claim. |
| main:17 sentence 3 | Nominally successful trajectories differ in process quality (sahoo2026agentlens); action structure and task dependence (shu2026traceprobe) | Pinned v3 and v1 abstracts directly support; not semantic defect labels. |
| main:17 sentence 4 | Strengthened tests reject previously passing solutions (yu2026sweabs) | ICML proceedings support. |
| main:26 sentences 1–2 | SWE-bench tasks/tests and human-filtered 500-task Verified subset (jimenez2024swebench, openai2024verified) | Direct sources; historical subset audit is distinct from new SWE-ABS assertions. |
| main:26 sentence 3 | Coverage-guided and mutation-driven test strengthening (yu2026sweabs) | ICML source supports. |
| main:26 sentence 4 | Additional/differential tests alter plausible-patch assessment (yu2025utboost, wang2026patchdiff) | ACL abstract, ICSE official record support; no claim of identical local task labels. |
| main:26 sentence 5 | Live addresses freshness and breadth (zhang2025swebenchlive) | Official NeurIPS 2025 proceedings; no contamination-proof claim. |
| main:26 final sentence | Stronger-test rejection not automatically a semantic defect | Methodological interpretation, not authors' universal theorem. |
| main:28 sentence 1 | Successful/failed process studies (bouzenia2025trajectories, majgaonkar2025behaviour, ceka2025traceability, chen2026beyondfinal) | ASE, ICSE and preprint records support distinct structural, localization, error analyses. |
| main:28 sentences 2–3 | Sahoo process references and different target (sahoo2026agentlens) | Pinned v3; local distinction based on methodology. |
| main:28 sentence 4 | Podivilov formal checks and reviews (podivilov2026agentlens) | v2 primary abstract; distinct authors/title. |
| main:28 sentence 5 | TraceProbe structure/difficulty (shu2026traceprobe) | v1 abstract; aggregate diagnostic evidence. |
| main:28 sentence 6 | SWE-Cycle full-cycle assessment (guan2026swecycle) | Primary abstract supports. |
| main:28 sentence 7 | Course correction/restart (gandhi2025sweprm, wang2026failfast); competing issue/model explanation (shi2026hardissue) | IBM workshop record, FailFast full text checked in v1; Shi abstract-level only. Avoid equivalent-target comparison. |
| main:28 last sentence | Different outcome/protocol | Comparative interpretation from preceding records and local design. |
| main:30 sentences 1–2 | Invocation distinct from detection and repair (luo2026scvd) | Abstract-level support, direct full-text check unverified. |
| main:30 sentence 3 | Test volume and execution restrictions not necessarily beneficial (chen2026agenttests, lin2026execution) | v2/v1 primary abstracts, restricted to reported settings. |
| main:30 last sentence | Observable local proxy, not semantic quality | Local frozen definitions. |
| main:32 | Conditional exploratory gap; reporting and validation guidance (baltes2026guidelines) | Local design plus publisher guidance; not absolute novelty. |
| main:172 | LLM role/disclosure and independent evaluation (baltes2026guidelines) | Guidance supports accountability, not specific venue policies. Exact historical author/AI roles must follow updated provenance record. |
| interpretation_and_validation:5 | Human-filtered Verified; exposure and test-design concerns; SWE-Cycle hybrid judge (openai2024verified, openai2026benchmark, guan2026swecycle) | Official releases and primary abstract; no sample-specific contamination conclusion. |
| reproducibility_and_ethics:9 | LLM role, configuration, limits and human reference guidance (baltes2026guidelines) | Publisher record supports general guidance, not final author disclosure. |

No other citation commands were present in the retrieved five sources. All original bibliography identities are retained. The Baltes entry follows the publisher's 2027 citation year, volume 32 and article 64, with online date 3 Nov 2026; its stable key remains unchanged. Sahoo citation is explicitly pinned to accessible v3. Later versions and unverified optional venue details are not silently inferred. This audit does not certify every external link will remain reachable.

## Internal empirical claim boundary

The [existing claim/evidence matrix](CLAIM_EVIDENCE_MATRIX.md) traces the draft's local numerical claims to frozen source records. Later [adjudication scope](../results/2026-12-04/ADJUDICATION_SCOPE_v1.md) and [statistical enhancement report](../results/2026-12-04/PHASE3_STATISTICAL_ENHANCEMENT_REPORT_v1.md) supersede older narrative descriptions: current study uses author-confirmed single-author dispositions rather than independently adjudicated labels; descriptive AP and within-task feasibility analyses now exist; near-degenerate verification bootstrap and median convention checks are versioned. The November manuscript outside Related Work is still a historical draft: author/AI-role wording, proposed independent annotation, PR-AUC/deployment phrasing, updated sensitivity diagnostics and current results need alignment before submission. This literature audit is not a full manuscript revision, final human sign-off, systematic review, or new experiment. No original data, feature, outcome policy or analysis changed.
