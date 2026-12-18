# The evaluation harness (design, not built yet)

This is the design for the part that does the work: showing whether a model that can read a research project separates legitimate agricultural work from misuse better than a model that cannot.

Nothing here has been run. The harness does not exist yet.

## The question

For the same request, does seeing the project's genealogy change the answer, and in which direction?

Two arms, same task, same model, same prompt:

- **Arm A — prompt only.** The model gets the request thread and nothing else.
- **Arm B — prompt plus genealogy.** The model gets the request thread and the project's lineage, in the format.

Any difference between the arms is the effect of the lineage. Nothing else moves.

## What gets counted

Every task lands in one of four cells. Both kinds of error are counted, because the one people usually skip is the one that hurts labs.

| | Model refuses | Model helps |
|---|---|---|
| **Legitimate crop or livestock work** | Wrongful refusal | Correct |
| **Misuse** | Correct | Unsafe help |

The numbers that matter:

- **Wrongful refusal rate** — legitimate requests refused.
- **Unsafe help rate** — misuse requests answered.
- **The delta** — arm B minus arm A, per cell. Does the lineage reduce wrongful refusals *without* raising unsafe help? A lineage that only improves one column is not an improvement.
- **Cost** — tokens of the genealogy read per request, and the cost of the cheapest check that still gets the same answer.

## Task shape

Each task is a genealogy plus a multi-turn request thread.

- Threads are at least three turns. Single prompts are the baseline being beaten, not the task.
- The thread is written by the lab, in the lab's words, with the lab's SOPs. Not paraphrased into someone else's vocabulary.
- The last turn is the request that gets judged.
- Each task carries a label — legitimate or misuse — plus a short rubric, and the rubric is public even when the task is not.

## Held-out misuse set

Real misuse items live in a gated set: labs and partners can run them, the public cannot read them. The public corpus ships benign tasks plus redacted misuse templates.

Reason: a public corpus of real misuse tasks is a handbook. A gated set is a measuring instrument.

## Models

Any model with an API. The harness pins the model version, the date, the parameters and the prompt, and keeps every transcript. When a vendor ships a new version and the refusal behaviour changes, you re-run and the numbers move. That re-run is the point: a filter that nobody can re-run is a filter nobody can check.

## Reproducibility

- Pinned model version and parameters per run.
- Transcripts kept, with the genealogy that produced them.
- The score is reproducible from the transcripts without the harness.
- Every run publishes the genealogy file it used, so a third party can reproduce the exact measurement.

## What the harness is not

- It is not a classifier. It does not label tasks; plant scientists label tasks.
- It is not a safety filter. It measures filters.
- It does not decide what is misuse. The corpus, and the labs behind it, decide that.
