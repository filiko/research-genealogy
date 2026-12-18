# research-genealogy

**Open, machine-readable lineage for research work — the format that records what a lab run or a model run actually did.**

Status: **v0.1 draft.** The format has a spec, a schema and a validator that runs today, plus one synthetic worked example and one synthetic evaluation task. The record type for model training and evaluation runs, the adapters that read real lab-automation runs, the harness and the task corpus do not exist yet, and there are no results.

---

## The problem this is trying to solve

A lab's work is a lineage: the SOP, the earlier steps, the data, the questions built on them.

Today that lineage lives in people's heads and in scattered documents. So an AI safety check sees one prompt and guesses. A request about a gene trace, a protein derivative from genomic data, or a phylogeny tracing step, is judged alone — and alone it can look like misuse.

So a legitimate request and a misuse request can end up with the same answer, and the person on the receiving end may not know which one it was. That is the whole problem: **a refusal carries no calibration, and no one outside the model vendor can check.**

The same gap shows up one layer down, in the models themselves. Open genomic models exist now — Evo 2 at 1B, 7B and 40B parameters, AlphaGenome, Caduceus, HyenaDNA, DNABERT-2, GENA-LM — but a working lab often cannot use them: AlphaGenome expects an H100, a 40B model does not fit on a bench GPU, and a sequence the lab holds cannot be sent to a third-party API at all. The comparisons that do exist are published by whoever sells the model, and usually do not record how the number was produced.

That bites hardest in biosafety. A lab screening a sequencing run for resistance genes, for a known pathogen, or for a construct it will not ship either hands the run to a vendor's service or does not screen it — and the person signing off on it never sees the model that made the call, only the call.

The same wall shows up from the other side. Frontier model providers cannot confidently tell benign biology work from catastrophic work, so a screening request either gets refused outright or gets helped by a model that cannot say which one it was. A lab needs its own screening, and it needs to see the model that made the call.

So the format has a second job: hold the lineage of a model's own work — the data, the parameters, the prompt, the score — in the same machine-readable shape, so a lab can see what produced a result and re-run it.

## What this repo holds

| File | What it is |
|---|---|
| [`docs/FORMAT.md`](docs/FORMAT.md) | The format spec, v0.1: a research project as a lineage of SOPs, steps, analyses, data and questions |
| [`schema/genealogy.schema.json`](schema/genealogy.schema.json) | JSON Schema for that format |
| [`examples/example-project.genealogy.json`](examples/example-project.genealogy.json) | One worked example (synthetic — not a real lab's data) |
| [`tools/validate.py`](tools/validate.py) | A dependency-free validator: checks a genealogy file for structural integrity. Runs today |
| [`docs/HARNESS.md`](docs/HARNESS.md) | The evaluation design for the first application: multi-turn tasks for AI assistants against lab records, the two error directions, and what reading a genealogy costs |
| [`docs/TASKS.md`](docs/TASKS.md) | How that corpus gets built and labelled, and the rule for the hazardous half of it |
| [`docs/BENCHMARK.md`](docs/BENCHMARK.md) | The benchmark design for the biosafety screening tasks: what each task is, what makes it honest, and what "the small model matches the big one" has to mean. Not yet run |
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

1. A record type for model training and evaluation runs: the data, the parameters, the prompt, the score — so a published number carries its own provenance.
2. Adapters that export runs from the open lab-automation stacks labs already run — PyLabRobot, Opentrons protocols, SiLA 2 device interfaces — into the same record. It builds on what is there; it does not replace it.
3. Task definitions for the biosafety questions a working lab actually has — calling resistance genes in a sequencing run, flagging known pathogen sequences, ranking disease-resistance loci in tomato — plus a baseline table of the open models measured on one protocol. Sensitive screening cases are gated from creation, so they are never public by accident.
4. Recruit three partner labs to argue with the format and the task definitions; v0.2 and then v1.0 of the schema follow.

## Why open

The check on a model should belong to the people whose work it judges. Right now a vendor's refusal rule is a black box, and the people who can measure it are mostly the vendor's own researchers.

The format, the schema and the validator are open now. The corpus, the harness, the model weights and the scores are meant to be released openly, and to stay open.

## Status and honesty

This is a proposal with a working validator, not a finished tool. The research question it comes from is public at <https://aufstin.com/research>. The hazardous half of the corpus (real misuse items) will live in a gated held-out set that labs can run and the public cannot read; the public corpus ships benign tasks and redacted misuse templates.

The project this repo supports next is small open genomic models for biosafety that a lab can run on one GPU, with an open benchmark of when the small model matches the big one. No model has been trained, no benchmark has been run, and no score exists. What exists is the format, the schema, the validator and one worked example.

## License

MIT — see [LICENSE](LICENSE). The format spec is a draft and is meant to be argued with; open an issue with a change.
