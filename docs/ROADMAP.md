# Roadmap

The fellowship year runs June 2027 to May 2028. This is what each quarter is for, and what exists today.

The project: **small open genomic models for biosafety that a lab can run on one GPU**, and an open benchmark of when the small model matches the big one, with this record format holding the provenance of every training and evaluation run.

## Today (December 2026)

- The format spec, v0.1: `docs/FORMAT.md`
- A JSON Schema for it: `schema/genealogy.schema.json`
- One worked example: `examples/example-project.genealogy.json`
- A validator that runs: `tools/validate.py`
- The evaluation design for the first application — AI assistants judged against lab records: `docs/HARNESS.md`
- The corpus plan for that application: `docs/TASKS.md`

Nothing else exists. There is no trained model, no benchmark run, no score, no corpus and no harness yet.

## Q1 — June to August 2027

Three lab questions on public data — calling resistance genes in a sequencing run, flagging known pathogen sequences, ranking disease-resistance loci in tomato — written as task definitions, with the data each one uses pinned down. Sensitive screening cases are gated from creation. A baseline table of the open models on one protocol: Evo 2 1B and 7B, Caduceus, HyenaDNA, DNABERT-2, GENA-LM. The first record type for model training and evaluation runs, so a score carries its own lineage. Recruit three labs to argue with the format and the task definitions.

## Q2 — September to November 2027

The first task-specific small models: weights and the training pipeline published, small enough to run on one GPU. The first evaluation report with its failure cases, including the tasks where the small model loses to the large one.

## Q3 — December 2027 to February 2028

A second task family, built with the partner labs. The run records released so every published number carries its provenance. Preliminary results submitted to MozFest, subject to timing and acceptance.

## Q4 — March to May 2028

Independent labs reproduce the benchmark on their own data. Weights and harness published for reuse by anyone, with a public write-up of the method and the numbers.

## After the fellowship

The benchmark keeps running, somewhere that outlives one grant: a public institution, an open standard body, or a consortium of the labs that use it. The point of an open format and an open benchmark is that the labs running them do not need to ask anyone's permission to check a model.

## What would make this fail, and what is planned against it

| Risk | What is planned |
|---|---|
| The small model does not match the large one on the tasks that matter | That is the finding, and it is publishable. The benchmark is the deliverable, not a win for the distillation |
| A lab cannot get the compute | Public data and open checkpoints; models small enough for one GPU; the compute cost of every run published |
| Checkpoint licences or terms block redistribution | Q1 checks the terms of each model before it is benchmarked; the pipeline is written so a model can be swapped for another |
| Labs will not adopt a format written by someone else | Three labs argue with the format and the task definitions before anything is built on top of it, and the definitions carry their vocabulary, not ours |
| Nobody runs the benchmark | The Q4 milestone is other labs running it on their own data, not us running it on ours |
| The provenance records are paperwork nobody reads | The record type is written from the score backwards: what a reader needs to trust a number, and nothing else |
