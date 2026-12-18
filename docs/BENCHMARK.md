# Benchmark design (v0.1, not yet run)

This is the design for the open benchmark: the part of the project that decides whether a small open genomic model is actually usable for biosafety screening in a working lab. **Nothing here has been run. There are no models trained, no scores, and no results.** This document describes what will be measured and how, so that it can be argued with before any of it exists.

## What a task is here

A task is a question a lab has to answer about a sequence or a genome, with the public data it is answered from, a label source, and a scoring rule that a machine can apply. Three things make a task honest:

1. **The answer is already known from a source that is not the model.** A public genome annotation, a public assembly, a curated gene database. The model is being scored against the reference, not against a human's opinion.
2. **The data is public, or the task is not run on public data.** Nothing a lab holds privately goes into the benchmark.
3. **The case is one a lab would actually run.** Not a toy. If no one would screen for it, it does not belong here.

## The three tasks in the first wave

| Task | The question | Public data | The reference answer | Notes |
|---|---|---|---|---|
| Resistance-gene calling | Which resistance genes does this sequencing run carry? | Public metagenomes from MGnify and SRA | Curated resistance gene sets (AMRFinderPlus / CARD) | Precision and recall per gene family, not a single number |
| Known-pathogen flagging | Does this sequence match a known pathogen or a toxin gene? | Public reference genomes (NCBI, ENA) | Reference genomes plus a curated decoy set from unrelated organisms | Both error directions are scored: a miss and a false alarm |
| Disease-resistance loci in tomato | Which loci in this genome are candidates for resistance to late blight? | Public tomato and *Solanum* genomes (SGN, Ensembl Plants) | Published resistance loci and the wild-species donors they came from | Ranking quality, not a yes/no |

Every task carries a **held-out split** so the same cases are used for tuning and for scoring. Every sensitive case is **gated from creation**: it is written into a restricted set that labs can run and the public cannot read, so a benchmark of biosafety screening does not become a publication of screening targets.

## What "the small model matches the big one" means

A model matches when, on the held-out split, its score is inside the confidence interval of the reference score for that task, and when the two models agree on the cases that matter most (the ones a lab would act on). Anything else is reported as a difference, with the cases listed. A small model that ties the large one on the aggregate but disagrees on the actionable cases is a different result, and it gets published as one.

The comparison table starts with the open models that exist today: Evo 2 at 1B and 7B, Caduceus, HyenaDNA, DNABERT-2, GENA-LM, and the specialist models they are measured against (AlphaMissense for coding variants). Every model is checked for its terms before it is benchmarked, and the pipeline is written so one can be swapped for another.

## What gets logged for every run

This is where the format comes in. A score is not a number without a lineage, so every run records: the dataset and its version, the checkpoint and its hash, the fine-tuning parameters and seed, the exact input, the raw outputs, the per-case scores, and the compute. That record is the format in this repo, applied to model runs instead of lab work. If a lab wants to check a published number, the record is what they check.

## What is not in this benchmark

- No design or engineering of pathogens, no synthesis planning, no construct that increases a pathogen's capability. The tasks are defensive screening and crop-protection ranking.
- No proprietary genome, no employer data, no confidential protocol.
- No misuse corpus that is public by accident.

## Status

Written in December 2026. Not run. The first run is Q1 work (June to August 2027), with three partner labs arguing with the task definitions before anything is built on top of them.
