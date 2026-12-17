---
name: patsnap-lifescience-structure-report
description: Analyze chemical structures supplied as SMILES, known InChIKeys or existing search results using Patsnap tools. Find exact or similar compounds, retrieve structures associated with a patent, compare common fragments, predict ADMET properties, and review linked drugs, patents and literature. Produce focused answers or broader structure landscape reports as requested. Use for structure-based evidence, patent-to-compound and molecular-property prediction questions; sequence analysis belongs to patsnap-lifescience-sequence-report.
license: MIT
metadata:
  author: patsnap
  version: '1.1.0'
  domain: lifescience
---

# Structure Report

This skill supports small-molecule pharmaceutical research and patent evidence review. Use structure searches, fragment comparisons, and property predictions within the established pharmaceutical research scope.

Use Patsnap MCP evidence for retrieved facts. Separate returned observations, model predictions, calculations and interpretation. Structural similarity or database association alone does not establish chemical identity, activity, novelty, patent coverage or freedom to operate.

## Scope and input

This report uses Patsnap Life Sciences MCP to retrieve compound structures, ADMET predictions, and linked patent evidence. Follow the tool and parameter definitions exposed by the client. If a tool or field is unavailable, complete the sections supported by available evidence and record the gap.

Follow the user's filters, review limits and exclusions. Select only needed routes: structure retrieval, patent-associated structures, compound comparison, common fragments, ADMET predictions, drugs, patents or literature. A full landscape covers relevant routes and requested distributions, with gaps stated rather than unsupported statistics. A focused question remains focused even when called a report.

Retain the supplied SMILES and labels, including stereochemistry, isotopes, formal charge, radicals and disconnected components. Do not silently neutralize, strip counterions, select tautomers or invent stereochemistry. Request usable structural input when it is missing or materially ambiguous; a drug name alone does not supply SMILES. Existing full InChIKeys can be fetched without repeating a structure search; retain the supplied scope and note missing configuration only when it affects interpretation.

A supplied patent number or patent ID is sufficient to start patent-associated structure retrieval without requesting SMILES. For prediction requests, use supplied SMILES or structure text retrieved for the specified identifiers; do not require a similarity search first.

## Plan retrieval once

Use `ls_structure_search(smiles, type, ...)` under its current schema. `EXT` is exact matching under selected options, not extended/substructure search. `SIM` requires an explicit threshold from 0 to 1. Honor a specified threshold; otherwise choose and disclose one appropriate to the requested breadth.

- Set known criteria up front. Consider `include_stereo`, `include_charge`, `include_isotope` and `include_radical` for strict chemical-form matching. Set `include_multi_component` for EXT when relevant. Inspect returned components and chemical forms. Establish tautomer equivalence from the available records.
- Set `offset=0` and an explicit page `limit`, normally 20 or the user's smaller review limit. This is a page size, not a sequence-search hit ceiling. Record hit counts only after a structure search returns results. If it reports progress only or times out, mark the search as incomplete.
- Reuse rows and selected full identifiers across routes. Search can return names, formulas and SMILES. Use `ls_structure_fetch(inchi_keys=[...])`, up to 100 keys per call, only for missing evidence that can affect the requested conclusion or comparison. A decisive mismatch already visible in a returned structure needs no fetch merely to confirm rejection. Batch records that still need details; honor explicit detail-review requests.
- Page only for the requested scope or a necessary calculation, keeping SMILES, type, threshold and options fixed. Advance `offset`, deduplicate by full InChIKey, and stop at the review limit, an empty page or no new records. Separate reported total from retrieved/reviewed counts; neither a limited page nor a below-limit total proves database completeness.

Keep empty results within scope. Do not automatically switch EXT to SIM, lower thresholds or replace compound-linked evidence with name/target searches. Broader alternatives require user permission or an explicit request. For transient errors, one unchanged-scope retry may be appropriate; after another failure, stop that route and complete unaffected sections. Correct invalid arguments rather than repeating them. Preserve successful zero results, failures and missing fields as distinct outcomes.

## Structures associated with a patent

Use `ls_patent_structure_fetch(pn=..., ...)` for a supplied publication number, or `patent_id=...` for a known patent ID. The tool resolves publication numbers directly; do not run a patent search merely to obtain an ID. Start at `offset=0` with an explicit `limit` of 1-100, normally 20 or the user's smaller review limit. Page only as needed, advancing the offset by returned row count while keeping the patent fixed; stop at the review limit, reported total, empty page or no new records.

Present returned InChIKeys, compound names, formulas and SMILES as available, retaining the source publication. Keep total, retrieved and unique reviewed counts distinct; deduplicate compounds by full InChIKey without losing patent associations. Reuse these rows for requested comparisons, fragment analysis or predictions. Batch `ls_structure_fetch` only for missing details needed to answer the question.

These records establish indexed patent-to-structure associations, not that every compound is exemplified, claimed or covered by a Markush formula. The tool does not promise claim numbers, compound example numbers or disclosure locations; do not invent them. For disclosure mapping or claim interpretation, review patent text available through the sources below and state which mappings remain unresolved.

## Verify chemical evidence

Trace input → search configuration → selected InChIKey → compound detail → related records. Preserve service order for first/top-hit requests without implying a unique biological best match. Subset associations describe only the selected compounds.

Compare relevant features using returned structures and identifiers before asserting identity. Search or canonical SMILES and formulas may omit isotope/stereochemical detail: fetch selected records when that detail is material and inspect isomeric SMILES and InChI as available. Do not let a less detailed representation erase explicit features in another field; preserve unresolved conflicts. Different SMILES strings can encode the same structure, and `@`/`@@` depends on neighbor order, so compare stereochemical configuration rather than symbols alone. Unspecified stereochemistry does not establish a particular enantiomer or measured racemate.

Check charge, radical state, isotopes, tautomers and component composition as relevant. If evidence conflicts with requested conditions, state the mismatch and retain the hit as an unverified candidate; do not use its associations as confirmed exact-match evidence. Names or high similarity scores alone do not verify chemical-form equivalence.

Report similarity only when returned, preserving its scale and threshold context; call it Tanimoto only if the service identifies that metric. Missing scores are not zero. Similarity does not establish potency, selectivity or clinical equivalence.

Use supported facets or consistently scoped counts for population distributions; label sample calculations with their denominator. Report only available properties, not invented molecular weight, logP or activity. Compound, patent-family, publication and drug counts are different and potentially overlapping units, not automatically a mutually exclusive distribution. A first-publication annotation is not a complete patent history or novelty determination.

## Common fragments

Use `ls_chemical_mcs_analyze(structures=[...])` when fragment/scaffold comparison answers the question, with at least two valid SMILES from the user or fetched records. Do not pass InChIKeys as structures or trigger MCS solely because a hit-count threshold was reached.

Identify the analyzed subset and any deduplication; do not collapse distinct forms by name or partial key. Returned `fragments` provide fragment SMILES and occurrence `count`. Relate counts to the actual input set; a frequent fragment is not necessarily common to all molecules. Empty output means no fragments were returned, not no chemical commonality. A clearly labelled reading of supplied structures may still be useful. Do not invent atom mappings, drawings, scores, pharmacophores or structure–activity relationships from fragment counts.

## ADMET and molecular-property predictions

Use `ls_admet_predict(smiles=[...])` when the user requests molecular-property or ADMET predictions or a comparison that needs them. Submit 1-100 valid SMILES per call, batching the selected molecules rather than calling per property or molecule. Preserve input labels and chemical forms; do not silently remove salts or alter stereochemistry to make a prediction succeed. Reuse identical inputs within the task, and avoid automatic predictions for every search hit.

Read `predictions`, matching each entry's returned `smiles` and `properties` to its input. Do not assume response order if records are missing or changed; resolve representation differences before assigning values to a candidate. Present requested endpoints side by side, keeping their returned names, scales and units. A missing entry, absent property or `null` is unavailable, not zero or a favorable prediction; retain successful values when only some predictions fail.

Interpret endpoint scales according to the current tool definition:

- `molecular_weight` uses Da; `tpsa` uses square angstroms; hydrogen-bond acceptors/donors are counts, and `logP` is a logarithmic partition measure.
- AMES, `BBB_Martins`, `Bioavailability_Ma`, `hERG`, and CYP inhibition/substrate outputs are probabilities from 0 to 1. Preserve the endpoint's meaning; do not convert them into measured activity, percent bioavailability, or a clinical event rate. Do not invent a pass/fail threshold or assume that a higher value is favorable for every endpoint.
- `Caco2_Wang` is log-scale permeability (cm/s), and `Solubility_AqSolDB` uses log mol/L; do not label either as an untransformed concentration or permeability. `Clearance_Hepatocyte_AZ` uses mL/min/10^6 cells, `Clearance_Microsome_AZ` uses mL/min/g, and `VDss_Lombardo` uses L/kg. Keep these distinct rather than comparing unlike units as one score.

Label the output as computational predictions, separate from experimental or clinical evidence. Describe endpoint-specific differences and missing evidence rather than inventing an overall drug-likeness score or declaring a molecule safe, effective or suitable for development. An invalid-input or tool failure is not an adverse ADMET result; correct input only when the intended structure is unambiguous, otherwise report the gap.

## Follow explicit associations

**Drugs and organizations.** Inspect details for explicit links such as `related_drug`; fetch selected drug IDs using `ls_entity_fetch(entity_type="drug", drug_ids=[...])`. Fetch requested organizations by returned IDs with `entity_type="organization"`, preserving originator/developer/rights-holder roles. If only a name is available and resolution is in scope, use `ls_entity_search(entity_type="drug", drug=[...])`, verify the candidate, then fetch it. Name resolution is not proof of structure association; an absent link remains unestablished. A linked combination product is not the single input molecule, and its development status, targets or clinical findings must not be attributed to an individual component without evidence. Document-level drug mentions are separate from explicit compound-to-drug links.

**Patents.** Use `ls_patent_search(inchi_keys=[...])` with selected full keys, country codes and requested legal-status/date filters; organization filters take names. Use `ls_patent_fetch(patent_ids=[...])` or `ls_patent_fetch(pn=[...])` for selected records. Review claims or descriptions from the full text actually returned or supplied by the user for the relevant version. When the full text is unavailable, report the bibliographic facts and structure associations supported by the records and mark the claims or disclosure location as unverified.

Read actual claims before describing scope. Distinguish indexed association, exemplified structures, specific-compound claims, generic/Markush language, and composition/process/use claims. When a conclusion depends on mapping a supplied identifier to a chemical name in claims, establish that mapping from compound evidence or keep the conclusion conditional. Unavailable formula images or structure mappings limit interpretation; do not reconstruct them from variable-group text. Cite publication and claim number. Similarity/MCS cannot establish Markush coverage, and absence of literal SMILES cannot establish absence of coverage.

Inspect executed query and count scope. Family-collapsed representatives are not individual grants, and Active on an A1 record does not establish operative granted claims. Check family data or selected grants only when necessary and within review limits; otherwise qualify the gap. Preserve current assignee versus original applicant and application versus publication dates. Do not relabel a publication trend as a grant trend or extrapolate family-wide jurisdictions/status from representatives. Distributions require supported counts over the same compound set or complete deduplicated data, with overlapping buckets and sample limits disclosed.

**Literature.** Use `ls_paper_search(inchi_keys=[...])` and `ls_paper_fetch(paper_ids=[...])` for selected records. Merge by ID without erasing search metadata when details omit it; deduplicate by paper ID, with DOI as a secondary check. Include title, date, journal and DOI/source when available.

Distinguish indexed compound association from chemical-form disclosure verified in available text. Abstract review is not full-text or supplementary-material review. Separate compound-specific synthesis/assay findings from drug-level clinical evidence. Retain relevant units, tested form, comparator and study-design limitations; do not infer causality or activity for untested analogues.

`year_from`/`year_to` use YYYY-MM-DD. Inspect executed filters and returned dates: year-level filtering does not verify an exact-day-bounded total. Keep undated candidates separate from date-verified records; never infer dates from DOIs. Journal, institution and time trends require scoped counts or complete data, not representative abstracts or truncated affiliation lists. Explicitly requested drug/target background research remains separate from compound-linked results.

## Report quality

Lead with the answer and any uncertainty that materially qualifies it; do not state an unconditional headline and defer its essential caveat to the end. For a narrow task, use the decisive evidence table/comparison and one compact scope/source note. For a broad report, organize only relevant sections around configuration, compound evidence, fragments, drugs, patents, literature and supported implications. No mandatory section count or statistical summary; table lengths follow review limits. Use short per-study paragraphs instead of dense paragraph-length table cells when comparison would be harder to read.

Keep routine option lists, timeout settings and inventories of omitted actions in the trace. In the report, retain constraints needed to interpret the finding, selected IDs, date, reviewed/total counts and material gaps once. Do not enumerate unrelated missing fields or repeat chemical-form caveats for every section. Include supplementary annotations only when they answer the question or alter the conclusion.

Save raw requests/responses when filesystem access is available and cite source references or saved evidence. Label observations, calculations and interpretations at point of use; do not invent file paths when persistence is unavailable. Before finalizing, reconcile chemical forms, IDs, score scales, units, counts, roles, dates and limits against evidence. Frame risks/opportunities within reviewed evidence: sparse hits, expired records or common fragments do not establish white space, validity, infringement or FTO.
