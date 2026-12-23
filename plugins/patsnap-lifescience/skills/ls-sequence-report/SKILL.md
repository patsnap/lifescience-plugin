---
name: ls-sequence-report
description: >-
  Use when reviewing a protein or nucleotide sequence, or an established therapeutic
  antibody or protein. Search, align and fetch sequences, and report the related drugs,
  patents and papers. Covers human, non-pathogenic model organism and therapeutic sequences
  only. Similarity alone does not establish patent coverage.
license: Apache-2.0
metadata:
  author: patsnap
  version: '1.31.0'
  domain: lifescience
---

# Sequence Report

This skill supports read-only evidence review for human sequences, non-pathogenic model-organism sequences, and established therapeutic antibodies or proteins. Establish the subject and research context from the supplied evidence before running sequence retrieval, alignment, or modification queries. When the scope is unclear, ask for provenance or an identifier and limit the review to existing metadata. For incidental pathogen or toxin records, omit raw sequences, alignments, modification details, and reconstruction information. Summarize public, non-operational context where relevant.

Use Patsnap MCP evidence for retrieved facts. Separate tool-returned observations, calculations from supplied/returned sequences, and interpretation. Never infer chemical identity, patent coverage, novelty or freedom to operate from sequence similarity alone.

## Scope and input

This report uses Patsnap Life Sciences MCP to retrieve in-scope sequence alignments and linked drug, patent, and publication evidence. Follow the tool and parameter definitions exposed by the client. If a tool or field is unavailable, complete the sections supported by available evidence and record the gap.

Follow the user's question, record limits, filters and exclusions before the report template. Select only needed routes: sequence search/analysis, direct alignment, modifications, associated drugs, patents, literature, or their requested combination. A focused request remains focused even if it mentions a report. For a requested full landscape, cover sequence evidence, modifications, associated drugs, patents and literature, stating unavailable evidence rather than silently dropping a route. Include requested dimensions such as identity/length/modification distributions, organizations, jurisdictions, legal status and time trends only with appropriately scoped data. Do not fetch extra records or create statistics merely to populate headings.

Extract sequences from prose or FASTA before classifying; retain labels and the user's intended task. Echo the actual sequence and length, especially after normalization. Remove formatting whitespace and FASTA headers, not unknown biological symbols. Support explicitly supplied short sequences; do not impose an arbitrary minimum run length. Respect an explicit protein/nucleotide type. Otherwise infer from the residue alphabet and context, asking only when ambiguity changes the search. Preserve separate queries and deduplicate identical sequence/scope pairs internally.

For three-letter amino-acid inputs, convert recognized residues and record the original form. Do not silently map unknown or non-natural residues. Single-letter backbones do not establish stereochemistry, terminal caps, conjugates, or nucleotide modifications; record specified features that cannot be represented. If a required modification position or name is missing, explain that gap rather than inventing it. A drug/entity name alone does not identify its real sequence: request the sequence.

Existing database sequence numbers or a patent number/ID can start a detail-retrieval task without raw sequence input. Route these directly to the fetch tools below rather than requiring the user to supply sequence text or restarting similarity search.

## Plan sequence retrieval once

Use `ls_sequence_search` for starting, resuming, filtering and paging. Check its current schema; send exactly one of `search` or `job_id`.

- A SEQUENCE job uses `search.sequence_type` for the query, `query_type` for subjects, and `sequence`. Set database and relevant filters before submission. Use `ALLPATENT` for general patent-indexed sequences and `CLAIMS` only for the requested claims corpus. Record actual scope. Specify nucleotide `strand` explicitly for the requested direction(s); do not assert an unverified default.
- Default `search.limit=10000` on the first call for protein, nucleotide and modification searches. Default `result_options={"offset":0,"limit":100}`; when the user limits review to fewer hits, request that smaller page immediately. The hit ceiling and page size are different: one response cannot contain all 10000 rows. Respect a user-specified smaller search ceiling.
- Put page size, offset, sort and result filters in `result_options`. Submit all known criteria together. For exact full-length matching, combine identity, query coverage, subject coverage and any requested subject length; verify returned rows against these criteria. Search-stage bounds may accept integers while result filters accept decimals: use a conservative integer prefilter if needed and the precise threshold in result options. Do not round a threshold so valid candidates are excluded.
- Normally omit `wait_timeout_seconds` to use the 1800-second default. If the client imposes a shorter deadline, choose an adequate wait within it, rather than deliberately polling every few seconds. For `pending`, resume the same `job_id` with intended result options. Never resubmit `search` just to check status. Read completed `result.items`; failed jobs are not empty results.
- Reuse the first response, saved rows and facets across all selected modules. Prefer supported facet counts over per-bucket calls. Do not refetch rows for each table or rerun a completed search to confirm its total. Every extra call must address an identified missing fact, necessary filter or genuinely different scope.
- Page only when requested records or an essential calculation require it. Use `pagination.next_offset`, unchanged filters/sort and up to 100 rows; stop at the user's limit, no next page, repeated offset, or no new rows. Save and parse large responses rather than requesting the same content in smaller pieces. Do not partition a capped search into many calls to imply exhaustiveness.
- A total at the search ceiling is potentially capped. Do not raise an already maximal ceiling or claim database-wide absence/completeness. A filtered total below the ceiling is still the service's result for its executed search, not proof of exhaustive coverage.

MODIFICATION mode requires `search_type="MODIFICATION"`, `sequence_type`, `database`, and `modification_location` entries with `location` and `modification_name`; `sequence` is optional. Set other supported constraints up front. A supplied backbone does not itself guarantee exact matching in this mode: inspect returned alignment evidence separately from modification-condition matching.

`has_modification` is a new SEQUENCE-job filter, not a result filter. Reuse returned modification evidence first. An additional filtered job is justified only for a necessary count absent from existing evidence; do not automatically run modified/unmodified jobs. Missing facets warrant a labelled sample or evidence gap, not repeated retries. Never broaden an empty result contrary to the user's scope.

## Retrieve existing sequences and patent disclosures

**Sequence details by identifier.** Use `ls_sequence_fetch(sequence_numbers=[...])` with integer database sequence numbers supplied by the user or returned by tools. Deduplicate requested numbers and batch up to 100 per call. Use it for direct record lookup/comparison or to fill an identified gap in selected search results, not as an automatic step after every search. Reuse available fields; join details by `sequence_number` without discarding search alignments or metadata. Report relevant returned sequence text, length, type, organism, antibody annotation and drug/gene associations. Missing records or fields remain unavailable, not negative findings. Invoke alignment or follow associations only when needed for the user's question.

**Sequences within a patent.** Use `ls_patent_sequence_fetch(pn=..., ...)` for a supplied publication number, or `patent_id=...` for a known patent ID. Do not run a patent search merely to resolve a supplied publication number. Pass optional `sequence_number=[...]` to filter by database sequence numbers. Set `filter_claimed=true` only when the user requests claimed sequences; false or omitted applies no claimed-status filter, rather than selecting only unclaimed sequences.

Start at `offset=0` with an explicit `limit` of at most 100, respecting a smaller review limit. Advance the offset by the number of returned items only when further records are needed, preserving the patent and filters; stop at the review limit, reported total, empty page or repeated page. Keep reported total and reviewed counts separate. Preserve each patent-specific sequence occurrence and location, even when database sequence numbers recur.

Distinguish database `sequence_number` from patent-local `sequence_id_number` (SEQ ID NO.); they are not interchangeable. A request for a particular SEQ ID NO. needs its patent context: inspect the patent's returned sequence entries to find that local number rather than passing it as a database identifier. Cite the publication, returned SEQ ID NO. and available paragraph/table `location`, alongside relevant sequence details. Report missing text or locations without inventing them; use `ls_sequence_fetch` only for remaining record-detail gaps. A `claimed` annotation is not a claim-scope determination: review the available claim text as described below when the user asks what is protected.

## Interpret sequence evidence

Report IDs and actual identity/coverage for selected hits, plus modification/claimed labels when relevant. Preserve returned order when the user asks for the first/top hit; score ties do not establish a unique biological best match.

- Search `identity`, `q_identity`, `s_identity` may be fraction strings; their `*_value` fields are ratios from 0 to 1. Coverage fields and result-filter bounds use 0–100 percentages. In PSA, identity/positive are counts over alignment length. Check the returned shape before calculating.
- Distinguish alignment identity (matched/aligned), query identity (matched/query length), subject identity (matched/subject length), and coverage. Show the denominator. Verify lengths, gaps and coordinates against strings before stating exact matches or substitutions. Use 1-based positions in the supplied sequence, with no assumed antibody numbering scheme.
- Facet labels may be rounded bins, not exact row identities. Use fractions/aligned strings for threshold or residue decisions. Check facet scope and totals before using distributions. Partial pages are not representative population samples; mark derived sample counts with their denominator. Do not sum overlapping filters or combine totals from different scopes.
- Report a distribution when it answers the question, not a mean alone that hides different match classes. Do not presume all antibody results are bimodal or all short matches are meaningless. Interpret absolute match length, coverage, complexity, E-value and biological annotations together. Neither zero hits nor weak matches establish novelty; strong matches alone do not establish legal prior art.
- `modification: Yes` does not identify one chemical form. `claimed: Yes` is a sequence-index annotation, not a claim-scope determination for every linked patent. Preserve conflicts between names and flags as unresolved metadata, rather than choosing one silently.
- For nucleotide hits, preserve T/U spelling. If the service treats them as equivalent, distinguish a literal character match from a T/U-equivalent match; it does not establish identical chemistry. Use the returned nucleotide strings with the match track, which may contain pipes instead of residue letters.

## Direct alignment

Use `ls_sequence_alignment`: PSA for two sequences (`query_sequence` plus subjects in `sequences`), MSA for multiple sequences in `sequences`. Set `sequence_type` and `alignment_type`. Do not start database retrieval for an alignment-only request.

Read `psa_hits` or `msa_hits`; accept actual snake_case/camelCase fields without inventing metrics. Empty alignment output means no alignment was returned, not zero identity. State the limitation; a separately labelled comparison of supplied strings may still answer part of the question. Do not fabricate a tool alignment.

For PSA, show a fenced Query / match / Subject figure with start/end coordinates, wrapped as needed. Preserve returned consensus semantics. Report identity numerator/alignment length, gaps, and coverage of each complete input. Include returned alignment score and positive-match count/fraction when available; positive substitutions are not identical residues, and score is not a percentage. Account for unaligned termini; 100% local identity need not mean identical full inputs. Derive residue differences from the actual strings/coordinates rather than remembered examples.

For MSA, map rows by sequence label, check equal aligned lengths, and display a fenced labelled alignment. Derive consensus (`*` only where all residues match and none is a gap), conserved columns/total columns, and gap locations. Label derived metrics. Map alignment columns to original ungapped coordinates when discussing positions; do not count inserted gaps as input residues or invent PSA scores for MSA.

## Follow explicit associations

Use returned IDs to preserve the chain from query to matched sequence to related records. When selecting a subset, state which IDs were used and do not call its results the estate of all hits.

**Drugs and organizations.** Inspect the selected hit's `drug` annotation first. Fetch explicit IDs with `ls_entity_fetch(entity_type="drug", drug_ids=[...])`; fetch requested organizations using returned organization IDs and the same tool with `entity_type="organization"`. Respect the returned role (originator, active developer, etc.). If only names are available and name resolution is within scope, use `ls_entity_search(entity_type="drug", drug=[...])`, verify the candidate, then fetch it. A requested association absent from the selected hit stays unestablished; do not silently substitute a broader drug search or another hit. Do not infer a marketed molecular structure from backbone identity.

**Patents.** Use `ls_patent_search(sequence_numbers=[...])` with integer hit identifiers and the user's country, legal-status and date filters. Organization filters take names. Use `ls_patent_fetch(patent_ids=[...])` or `ls_patent_fetch(pn=[...])` for selected records. Base claim review on the full text actually returned or supplied by the user for the relevant version. When the text is unavailable, state which sequence associations were verified and which claims remain unverified. Distinguish direct sequence language, referenced sequence listings, dependent/combination/use claims and incidental mention. Literal-string absence alone does not prove absence of coverage. Cite the publication and relevant claim number; state what cannot be established from available text.

Preserve source field roles and date meanings: current assignee is not necessarily original applicant, and publication date is not necessarily a grant decision date. Inspect returned query/count scope. Family-collapsed search rows represent families, not individual grants; a representative's country/status/date need not describe every family member. An Active family label on an A1 publication does not make its text the operative granted claims. Use returned family data or detail checks when necessary; otherwise qualify the unresolved point. Do not promise subsidiary roll-up or infer family-wide distributions from representative rows. For requested population distributions, use supported filtered counts for the same sequence set; allow overlapping buckets and explain their scope. Keep drug-level patent retrieval separate if explicitly requested.

**Literature.** Use `ls_paper_search(sequence_numbers=[...])`, then `ls_paper_fetch(paper_ids=[...])` for selected returned IDs. Combine search metadata with detail fields by ID; missing detail fields do not erase known search metadata. Use actual `items`/`result` lists and available abstracts/evidence. Record title, date, journal and DOI/source/reference when returned. Distinguish database sequence association from literal sequence or modification disclosure verified in the retrieved text. An abstract review is not full-text review. Distinguish experimental studies, clinical observational evidence, reviews and meta-analyses; retain study population, comparator, main finding and design limitations relevant to the question. Do not infer causality from association.

Paper date parameters `year_from`/`year_to` take YYYY-MM-DD. Inspect the executed query and per-record dates: if filtering uses coarser years or a date is missing, do not call the total a verified day-bounded count. Separate date-verified records from unverified candidates; never infer a date from a DOI. Apply this request-versus-response check to other critical constraints too. Do not broaden searches to repair missing metadata.

Deduplicate papers by returned ID, with DOI as a secondary check. Separate explicitly requested drug/target background searches from sequence-linked results. Do not sum overlapping totals or infer patent/paper overlap percentages from their aggregate counts. Keep filters unchanged when paging; stop at review limits. Date trends require supported scoped counts or a complete deduplicated set, not a few representative papers.

## Report and evidence quality

Lead with the answer to the concrete question. For a small task, use a concise finding, the necessary table/alignment, and one compact scope/source note. For a broader report, organize only relevant sections: configuration, sequence evidence, associated drugs, literature, patent landscape, supported implications and provenance. Table lengths follow the user limit; there is no mandatory ten-hit table. Avoid variance statistics for fixed-length inputs or single-record samples unless useful. Keep execution/omitted-step ledgers in saved traces, not as mandatory user-facing sections. Do not repeat IDs, counts or limitations across multiple tables.

Save raw requests/responses when filesystem access is available; cite source links/references or saved evidence paths. Record actual parameters, selected IDs, retrieval date, reviewed counts, ceilings and material gaps once. Keep job handles internal. Separate observed from derived values at point of use. If persistence is unavailable, retain tool references and disclose that limitation rather than inventing file paths.

Distinguish successful zero results, missing fields, unreviewed records and failed calls. For transient service errors, a single unchanged-scope retry may be appropriate; stop if it fails again. Fix invalid arguments rather than repeating them. Complete unaffected requested sections and state which conclusions remain unavailable. Never replace a failed retrieval with an asserted zero or prior test numbers.

Before finalizing, reconcile prose, tables and sequence alignments against evidence: selected IDs, units, denominators, residue positions, dates, requested filters and review limits. Claims must be traceable to the actual response or a labelled calculation. Identify realistic risks/opportunities only to the extent supported by reviewed claims and evidence; sparsity, expired records or sequence similarity alone do not establish white space, validity, infringement or FTO.
