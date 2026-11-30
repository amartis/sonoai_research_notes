---
id: DEC-132
title: Epic 2 ultrasound check - Qwen3-VL-8B through a pay-per-call model API that gets only the public Roboflow image URL (image bytes as a fallback); amends DEC-082 point 2
status: accepted
area: [datasets, data-security]
created: 2026-11-30
from: [DIS-075]
related: [DEC-081, DEC-082, DEC-096, DEC-131, DEC-035, DEC-032]
superseded_by:
---
# DEC-132: Epic 2 ultrasound check by a pay-per-call Qwen3-VL-8B API, URL only

## Context

[DEC-081](DEC-081-epic2-mission-roboflow-universe-ultrasound-scraper.md) point 5 (epic 2,
Roboflow Universe scraping) has a Qwen model look at sampled images of each datasource; the share
it calls ultrasound is the ultrasound sample encounter rate. [TASK-204](../../backlog/tasks/task-204%20-%20Decide-epic-2-ultrasound-check-Qwen-model-where-it-runs-GPU-box-through-machine01-an-EC2-GPU-instance-or-CPU-and-images-checked-per-datasource-a-new-DEC-if-it-adds-a-place-for-plain-scraped-images-DEC-081-point-5-DEC-082-rule-2.md) left the model and place
open. The GPU box (Qwen3-VL-8B in 4-bit, [DEC-035](DEC-035-qwen3-vl-second-annotator-on-gpu-box.md))
is not a place for plain scraped data under
[DEC-082](DEC-082-scraped-universe-images-plain-in-a-private-s3-bucket.md) point 2. Facts on the
models and APIs are in [DIS-075](../discussions/DIS-075-epic2-image-index-ultrasound-check-licences.md) Q2.

## Decision

The user accepted this on 2026-11-30 (consult session, DIS-075).

1. **Model: Qwen3-VL-8B-Instruct, through a pay-per-call model API.** First choice OpenRouter
   (one key, many providers), restricted to providers that do not keep or train on request data;
   Alibaba Cloud Model Studio is the alternative. The provider and its data terms are checked and
   recorded in [TASK-207](../../backlog/tasks/task-207%20-%20Epic-2-ultrasound-check-step-Qwen-on-sampled-images-per-datasource-ultrasound-sample-encounter-rate-aggregate-histogram-report-synthetic-tests-with-a-fake-model-DEC-081-point-5.md) before any real run.
2. **The API gets the public image URL only.** Each request carries the Roboflow source image URL
   from R7 (`source.roboflow.com`, no key, [DEC-096](DEC-096-epic2-retrieval-path-official-routes-terms-reading-fetch-budget.md) point 3) and the prompt; the API fetches the
   image itself. No Roboflow key, no project data, no index tables go to the API.
3. **Fallback: image bytes.** For an image whose URL the provider cannot fetch, the step sends the
   bytes it fetched itself, and counts these images in the report.
4. **Fetch budget.** Each URL the API fetches counts as one Roboflow request in the fetch budget
   of DEC-096 point 10, as if the scraper had fetched it.
5. **Images checked: the 50-image shortlist** of [DEC-131](DEC-131-epic2-partial-image-index-50-then-all.md)
   point 1.
6. **What counts as ultrasound: any ultrasound image** (B-mode, Doppler, M-mode, with or without
   overlays). The prompt also returns the mode; the report counts modes.
7. **Volume plan with cost.** The step's volume plan (DEC-096 point 10.5) adds the expected API
   cost in US dollars; for a real run the agent shows it to the user and waits for an ok.
8. **Model version recorded** per run: provider, model id, prompt hash, code version (as DEC-035).
9. **The API key** comes from the environment (`.env` on machine01, a secret store on the scraper
   EC2 instance); never in code, logs or committed text.
10. **DEC-082 point 2 amended.** Besides the three storage places, scraped Universe images may
    reach the model API of point 1 for inference only: as a URL, or as bytes under point 3. It is
    not a storage place. The GPU box and RunPod stay off the list.

## Consequences

- [TASK-320](../../backlog/tasks/task-320%20-%20Rule-and-guard-texts-for-DEC-132-the-epic-2-model-API-as-a-place-that-sees-scraped-Universe-images-CLAUDE.md-DEC-082-paragraph-command-policy-D1-services.md-scraping-README.md) (rule and guard texts for DEC-132, infra) changes the rule and guard texts (guards wait for the user, [DEC-032](DEC-032-agent-roster-consult-and-lead-skills.md)):
  the CLAUDE.md paragraph on DEC-082, `docs/command-policy.md` rule D1, `docs/services.md` (a
  row for the model API), `src/sonoai/scraping/roboflow/README.md`. [TASK-211](../../backlog/tasks/task-211%20-%20Epic-2-first-index-run-discover-image-index-and-ultrasound-check-over-Universe-aggregate-report-with-the-histogram-of-the-ultrasound-sample-encounter-rate-for-the-user-DEC-081-outcome-D1.md) (first index run)
  waits for it.
- TASK-207 (ultrasound check step) builds an API client with a fake API in tests; TASK-204 goes to
  Review.
- The user makes the API account and key before TASK-211.
- Alternatives not taken: Qwen3-VL-2B on CPU where the scraper runs (Claude's recommendation; no
  rule change; would win if the provider terms are not acceptable or the API cannot fetch the
  URLs); the GPU box through machine01; an EC2 GPU instance; always sending image bytes.
