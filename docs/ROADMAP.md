# Roadmap

The fellowship year runs June 2027 to May 2028. This is what each quarter is for, and what exists today.

## Today (December 2026)

- The format spec, v0.1: `docs/FORMAT.md`
- A JSON Schema for it: `schema/genealogy.schema.json`
- One worked example: `examples/example-project.genealogy.json`
- A validator that runs: `tools/validate.py`
- The evaluation design: `docs/HARNESS.md`
- The corpus plan: `docs/TASKS.md`

Nothing else exists. There are no results, no corpus and no harness yet.

## Q1 — June to August 2027

Recruit three labs to co-design the format, and publish it as v1.0. Build the first adapters that export runs from two open lab-automation stacks — PyLabRobot and one Opentrons-based workflow — into this record. Build the first version of the harness — the part that runs a model over a genealogy file and a thread, and scores the four cells. First 30 multi-turn tasks, written in the labs' own words, with misuse items gated from creation so they are never public by accident.

## Q2 — September to November 2027

120 tasks labelled by plant scientists. First model comparison: the same request thread with and without the genealogy. Publish the harness and the cost figures, so a lab can see what reading a genealogy costs.

## Q3 — December 2027 to February 2028

250 tasks. First public evaluation report. Submit preliminary results to MozFest, subject to timing and acceptance.

## Q4 — March to May 2028

500 tasks is the stretch goal. Target independent replication: participating labs run the harness against their own work, not ours. Corpus and harness released for reuse, with a public write-up of the method and the numbers.

## After the fellowship

The evals keep running, somewhere that outlives one grant: a public institution, an open standard body, or a consortium of the labs that use them. The point of an open format and an open harness is that the labs running them do not need to ask anyone's permission to check a filter.

## What would make this fail, and what is planned against it

| Risk | What is planned |
|---|---|
| Labs will not adopt a format written by someone else | Three labs co-design it before anything is built on top of it, and the format carries their vocabulary, not ours |
| The corpus takes longer than a year | Recruitment and the first thread are Q1 work, not Q4; the labelling rubric is frozen before labelling starts |
| The hazardous half of the corpus leaks | Gated held-out set, item-by-item sign-off from partner labs |
| Nobody runs the harness | The Q4 milestone is other labs running it on their own work, not us running it on ours |
| The lineage does not help | That is the finding, and it is publishable. The measurement is the deliverable, not the result |
