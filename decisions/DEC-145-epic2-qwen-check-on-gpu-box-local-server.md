---
id: DEC-145
title: Epic 2 Qwen check on a GPU-box local server, image bytes from machine01 in memory only; amends DEC-132 point 10 and DEC-082 point 2
status: proposed
area: [datasets, data-security, infra]
created: 2026-12-02
from: [DIS-080]
related: [DEC-132, DEC-082, DEC-081, DEC-096, DEC-035, DEC-024, DEC-032]
superseded_by:
---
# DEC-145: Epic 2 Qwen check on a GPU-box local server

## Context

[DEC-132](DEC-132-epic2-ultrasound-check-qwen3-vl-8b-pay-per-call-api-url-only.md) (epic 2
ultrasound check) runs the Qwen check, which asks Qwen3-VL-8B whether a sampled scraped Roboflow
Universe image is ultrasound, through a pay-per-call model API (OpenRouter). Its point 10 keeps the
GPU box off the places that may see scraped images, as does
[DEC-082](DEC-082-scraped-universe-images-plain-in-a-private-s3-bucket.md) point 2 (places for
scraped Universe data). DEC-132 listed "the GPU box through machine01" as an alternative not taken.

On 2026-12-02, while [TASK-211](../../backlog/tasks/task-211%20-%20Epic-2-first-index-run-discover-image-index-and-ultrasound-check-over-Universe-aggregate-report-with-the-histogram-of-the-ultrasound-sample-encounter-rate-for-the-user-DEC-081-outcome-D1.md)
(first index run) was starting on machine01, the user asked to run Qwen on the GPU box instead.
They agreed to have this drafted, and said the whole scraping deployment is not fixed yet
([DIS-080](../discussions/DIS-080-epic2-qwen-check-on-gpu-box.md), Qwen check on the GPU box).
So this record stays proposed until the user accepts it.

## Decision (proposed)

1. **Local backend.** The Qwen check may run on the GPU box (the Windows box with one 12 GB card,
   reached from machine01 over SSH). It uses Qwen3-VL-8B-Instruct in a quantised form that fits the
   card, served by an OpenAI-compatible local server. The server software and the quantisation are
   chosen in the server task, which states the VRAM used and the seconds per image.
2. **Reached from machine01 only.** The server listens on the GPU box's localhost only. machine01
   reaches it through an SSH tunnel. No LAN or internet port is opened.
3. **Image bytes from machine01, in memory only.** The GPU box has no internet, so machine01
   fetches each sampled source image (the R7 `url`, under the fetch budget of
   [DEC-096](DEC-096-epic2-retrieval-path-official-routes-terms-reading-fetch-budget.md) point 10).
   It sends the bytes in the request as a `data:` URL. On the GPU box the bytes live only in the
   server's memory for that request. They are not written to disk, and request bodies are not
   logged. Only the model weights are cached on disk.
4. **Scraped Universe images only.** The request holds the prompt and one scraped image. It holds
   nothing from a project dataset, no Roboflow key and no index tables.
5. **Amends DEC-132 point 10 and DEC-082 point 2.** Besides the three storage places and the model
   API, the GPU box may see scraped Universe images for inference only, under points 2 to 4. It is
   not a storage place. RunPod stays off the list.
6. **The OpenRouter backend stays** as a config choice under DEC-132 points 1 to 3. One run uses
   one backend. Its record names the backend, the model id, the quantisation, the prompt hash and
   the code version, as in DEC-132 point 8.
7. **The GPU box run lock.** The check takes the GPU box run lock (one 12 GB card;
   `deploy/local_gpu/README.md`) like a training run. It does not start while another run holds
   the lock.

## Consequences

- Board tasks, all waiting for the user to accept this record:
  - [TASK-350](../../backlog/tasks/task-350%20-%20Decide-accept-change-or-drop-DEC-145-epic-2-Qwen-check-on-a-GPU-box-local-server-instead-of-OpenRouter.md), the decision task (accept, change or drop this record);
  - [TASK-351](../../backlog/tasks/task-351%20-%20Epic-2-GPU-box-Qwen-server-Qwen3-VL-8B-quantised-behind-an-OpenAI-compatible-server-on-the-GPU-box-localhost-SSH-tunnel-script-on-machine01-VRAM-and-seconds-per-image-on-synthetic-images-DEC-145.md), the server task (`infra`): the local server, the tunnel script, VRAM and speed on synthetic
    images;
  - [TASK-352](../../backlog/tasks/task-352%20-%20Epic-2-Qwen-check-a-local-backend-api_base-on-localhost-always-image-bytes-no-OpenRouter-privacy-block-backend-recorded-in-the-run-record-synthetic-tests-with-a-fake-server-DEC-145.md), the code task (`method`): the check accepts a local backend that always sends bytes and
    needs no OpenRouter privacy settings; synthetic tests with a fake server;
  - [TASK-353](../../backlog/tasks/task-353%20-%20Rule-and-guard-texts-for-DEC-145-the-GPU-box-as-an-inference-only-place-for-scraped-Universe-images-CLAUDE.md-DEC-082-paragraph-command-policy-D1-services.md.md), the rule and guard text task (`infra`, label `guards`): the CLAUDE.md paragraph on DEC-082,
    `docs/command-policy.md` rule D1 and `docs/services.md`. The user merges it
    ([DEC-032](DEC-032-agent-roster-consult-and-lead-skills.md)).
- TASK-211 runs discover, the thumbnail check and the image listing now. Its Qwen check waits for
  this record, or for the user's OpenRouter key under DEC-132.
- Fetching the bytes on machine01 counts against the 2,000 MB daily image cap of DEC-096 point 10.
  This may add days to the run (unverified until the server task measures it).
- The 4-bit model may answer differently from the bf16 model behind OpenRouter. The user's
  spot-check ([TASK-324](../../backlog/tasks/task-324%20-%20Epic-2-spot-check-of-the-ultrasound-check-about-100-scraped-images-half-called-ultrasound-half-not-in-a-Label-Studio-project-on-machine01-for-the-user-agreement-counts-in-a-record-DEC-135-point-6b.md), about 100 scraped images in Label Studio) measures the agreement of the
  backend used.
- Alternatives not taken: keep OpenRouter only (ready now, about 5 to 17 USD for the first run,
  estimate of 2026-12-02); an EC2 GPU instance; Qwen3-VL-2B on CPU.
