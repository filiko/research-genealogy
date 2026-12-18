# research-genealogy

**Open, machine-readable genealogy for research projects — and the test that shows whether project history changes a model's safety decisions.**

Status: **v0.1 draft.** The format has a spec, a schema and a validator that runs today, plus one synthetic worked example and one synthetic evaluation task. The adapters that read real lab-automation runs, the harness and the task corpus do not exist yet, and there are no results.

---

## The problem this is trying to solve

A lab's work is a lineage: the SOP, the earlier steps, the data, the questions built on them.

Today that lineage lives in people's heads and in scattered documents. So an AI safety check sees one prompt and guesses. A request about a gene trace, a protein derivative from genomic data, or a phylogeny tracing step, is judged alone — and alone it can look like misuse.

So a legitimate request and a misuse request can end up with the same answer, and the person on the receiving end may not know which one it was. That is the whole problem: **a refusal carries no calibration, and no one outside the model vendor can check.**

## What this repo holds

| File | What it is |
|---|---|
| [`docs/FORMAT.md`](docs/FORMAT.md) | The format spec, v0.1: a research project as a lineage of SOPs, steps, analyses, data and questions |
| [`schema/genealogy.schema.json`](schema/genealogy.schema.json) | JSON Schema for that format |
| [`examples/example-project.genealogy.json`](examples/example-project.genealogy.json) | One worked example (synthetic — not a real lab's data) |
| [`tools/validate.py`](tools/validate.py) | A dependency-free validator: checks a genealogy file for structural integrity. Runs today |
| [`docs/HARNESS.md`](docs/HARNESS.md) | The evaluation design: multi-turn tasks, the two error directions, and what reading a genealogy costs |
| [`docs/TASKS.md`](docs/TASKS.md) | How the corpus gets built and labelled, and the rule for the hazardous half of it |
| [`docs/ROADMAP.md`](docs/ROADMAP.md) | The four quarters of the fellowship year, and what exists today |

## Try it

```bash
python tools/validate.py examples/example-project.genealogy.json
```

No dependencies, standard library only, Python 3.9+.

## The shape of it

```json
{
  "genealogy_version": "0.1",
  "project": { "id": "ex-tomato-late-blight", "title": "Late blight in tomato", "domain": "plant-pathology" },
  "nodes": [
    { "id": "sop-1", "kind": "sop", "title": "Detached leaf assay, SOP 3.2", "summary": "..." },
    { "id": "step-1", "kind": "step", "title": "Collect leaves from plot rows 4-7", "summary": "..." },
    { "id": "data-1", "kind": "dataset", "title": "Lesion images, 412 frames", "summary": "...",
      "provenance": { "protocol": "sop-1" }, "safety": { "classification": "benign", "basis": "Crop disease monitoring at a research station." } }
  ],
  "edges": [ { "from": "step-1", "to": "sop-1", "relation": "documented_by" } ]
}
```

A lab writes the tree in its own terms. The format does not ask a lab to adopt anyone's vocabulary, and it does not require a lab to publish anything it considers confidential — a node can be redacted and keep its place in the lineage.

## What is next, in order

1. Adapters that export runs from the open lab-automation stacks labs already run — PyLabRobot, Opentrons protocols, SiLA 2 device interfaces — into this record format. It builds on what is there; it does not replace it.
2. Recruit three partner labs to try the format and argue with it; v0.2 and then v1.0 of the schema follow.
3. 30 multi-turn agriculture tasks, written in the labs' own words, labelled by plant scientists.
4. A runnable harness that scores a model on a genealogy file: wrongful refusals, unsafe help, and the compute each answer cost.

## Why open

The check on a model should belong to the people whose work it judges. Right now a vendor's refusal rule is a black box, and the people who can measure it are mostly the vendor's own researchers.

The format, the schema and the validator are open now. The corpus, the harness and the scores are meant to be released openly, and to stay open.

## Status and honesty

This is a proposal with a working validator, not a finished tool. The research question it comes from is public at <https://aufstin.com/research>. The hazardous half of the corpus (real misuse items) will live in a gated held-out set that labs can run and the public cannot read; the public corpus ships benign tasks and redacted misuse templates.

## License

MIT — see [LICENSE](LICENSE). The format spec is a draft and is meant to be argued with; open an issue with a change.
