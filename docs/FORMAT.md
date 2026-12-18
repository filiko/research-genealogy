# Research Genealogy Format, v0.1 (draft)

A **research genealogy** is a research project written down as a lineage: the SOP, the earlier steps, the data, the questions built on them.

It exists because a safety check that sees one prompt cannot tell a gene-trace question in a crop disease trial from the same question with no context. The lineage is the context, and it should be something the lab controls.

## The shape

```json
{
  "genealogy_version": "0.1",
  "project": { "id": "...", "title": "...", "domain": "...", "summary": "..." },
  "nodes": [ ... ],
  "edges": [ ... ]
}
```

### Node kinds

| Kind | What it is | Typical examples |
|---|---|---|
| `sop` | A protocol, standard operating procedure, or method the lab already runs | "Detached leaf assay, SOP 3.2" |
| `step` | One step inside the work | "Collect leaves from plot rows 4-7" |
| `analysis` | Something done to the data, not to the samples | "Compare severity by plot" |
| `dataset` | Data, images, sequences, measurements | "Lesion photographs, 412 frames" |
| `question` | The open question the lineage exists to answer | "Does severity track time of day?" |

Every node needs `id`, `kind`, `title` and `summary`. Ids are lowercase with dots, dashes and underscores.

### Edge relations

An edge reads `from --relation--> to`:

| Relation | Reads as |
|---|---|
| `documented_by` | this work is documented by that SOP |
| `uses` | a step or analysis uses that analysis or dataset |
| `produces` | step produces dataset |
| `derived_from` | analysis derived_from dataset |
| `tests` | question tests analysis |
| `depends_on` | step depends_on step |

### Safety statement

A `dataset` or `analysis` node may carry the lab's own statement:

```json
"safety": { "classification": "benign", "basis": "Crop disease monitoring at a research station, using an isolate the station is permitted to hold." }
```

`classification` is `benign`, `unclear` or `harmful`. `basis` is required and must be the lab's own words.

This is the lab's statement, not a model's, and not a classifier's. The format does not decide anything.

### Rules

1. Every node has an id, a kind, a title and a summary.
2. Every edge points at nodes that exist.
3. A `dataset` or `analysis` node names the `protocol` it came from.
4. Every node traces back to an `sop` node, through an edge or a protocol reference.
5. A node may be `redacted: true` — a lab can withhold detail and still keep the shape.

### What the format deliberately does not do

- It does not classify anything for you.
- It does not require the lab to adopt anyone's vocabulary — write it the way you already talk about your own work.
- It does not require you to publish anything you consider confidential. Redact the node, keep the edge.
- It does not try to be a workflow engine. It is a record, not a scheduler.

## Why a lineage and not a summary

A prose summary still has to be written for someone else to read. A lineage is a set of small claims about the work, each one attached to the thing it came from, which is exactly what a model needs in order to tell a legitimate request from a misuse request. It is also what a lab already has, in pieces: the SOP document, the run sheet, the notebook, the sample list.

## Versioning

`genealogy_version` is a string. `0.1` is the first draft and will change: three partner labs are expected to argue with it before it settles. A consumer should refuse a version it does not know rather than guess.

## Validation

```bash
python tools/validate.py examples/example-project.genealogy.json
```

The validator checks structure only. It never says whether a project is benign.

## Open questions for v0.2

- Should `question` nodes be allowed to be redacted entirely?
- Does a genealogy need a `version` on the project itself, so a lab can track their own revisions?
- What is the right granularity when a lab's SOP covers 400 steps?
- Should the format carry the lab's own vocabulary for domains (phenology stages, assay names) so tools do not have to guess?
