# TRACE AI — Research Plan

## Research question
Can an evidence-centred system that explicitly represents provenance and conflict improve the quality and auditability of decisions compared with a simple single-pass baseline?

## Hypotheses to test
- H1: Explicit provenance makes it easier for reviewers to trace a conclusion to its input records.
- H2: Conflict-aware review reduces unsupported conclusions on a controlled benchmark.
- H3: An adaptive review policy can improve accuracy per unit of computation compared with fixed-budget and no-review baselines.

These are hypotheses, not established findings.

## First experiment
Create a small labelled dataset of synthetic claim sets containing:
1. consistent claims,
2. direct value conflicts,
3. time-scoped changes (e.g. status was open, later closed),
4. missing or low-quality sources,
5. misleading source-reliability hints.

Compare:
- Baseline A: no conflict detection.
- Baseline B: exact subject/predicate/value conflict rule.
- TRACE candidate: conflict detection plus provenance-aware human review.

Measure precision, recall, false-positive rate, reviewer agreement, provenance completeness, and runtime. Report dataset size, random seed, and all exclusions.

## Threats to validity
The initial exact-match rule will miss paraphrases and may flag legitimate changes over time. Synthetic data may not represent real operational settings. Source reliability metadata can be wrong or biased. Do not claim general intelligence or truth verification from these experiments.
