---
id: DIS-080
title: Epic 2 Qwen check on the GPU box, and the scraping deployment
status: concluded
created: 2026-12-02
outcomes: [DEC-145]
related: [DEC-132, DEC-082, DEC-081, DEC-096, DIS-075]
---
# DIS-080: Epic 2 Qwen check on the GPU box, and the scraping deployment

## Question

On 2026-12-02 the user started [TASK-211](../../backlog/tasks/task-211%20-%20Epic-2-first-index-run-discover-image-index-and-ultrasound-check-over-Universe-aggregate-report-with-the-histogram-of-the-ultrasound-sample-encounter-rate-for-the-user-DEC-081-outcome-D1.md)
(the first index run) on machine01, and asked to run the Qwen check on the GPU box instead of the
pay-per-call API of [DEC-132](../decisions/DEC-132-epic2-ultrasound-check-qwen3-vl-8b-pay-per-call-api-url-only.md)
(ultrasound check by OpenRouter). The Qwen check asks Qwen3-VL-8B whether a sampled scraped image
is ultrasound. The user said the whole scraping deployment is not fixed yet.

## Options considered

- **Keep OpenRouter (DEC-132).** Ready once the user makes a key. It costs about 5 to 17 USD for
  the first run (the run agent's estimate of 2026-12-02, from the price read that day: 0.25 USD per
  million input tokens and 0.75 per million output tokens, one provider, Parasail, which is on
  OpenRouter's zero-data-retention list). A third party sees the public image URLs.
- **The GPU box, through machine01 (chosen for drafting, [DEC-145](../decisions/DEC-145-epic2-qwen-check-on-gpu-box-local-server.md)).**
  No API cost, and no third party sees the images. It needs a rule change (DEC-132 point 10 and
  [DEC-082](../decisions/DEC-082-scraped-universe-images-plain-in-a-private-s3-bucket.md) point 2),
  a local server, and a small code change. It uses a 4-bit model and adds image bytes to machine01's
  daily cap. Claude said once that OpenRouter is the cheaper path in work. The user chose the GPU
  box for drafting.

## Deployment requirement stated by the user

Storing the kept images later should not pass through machine01. The EC2 scraper instance should
download each image from Roboflow by its URL and upload it to the scrape bucket. Claude checked the
code on 2026-12-02. The image index table keeps each image's R7 `image_url`. The store step fetches
each image from that URL with no key (`store.py`, [DEC-096](../decisions/DEC-096-epic2-retrieval-path-official-routes-terms-reading-fetch-budget.md) point 3). [DEC-081](../decisions/DEC-081-epic2-mission-roboflow-universe-ultrasound-scraper.md) Table 3 already allows
the store step on the EC2 instance. The index tables and the dedup keep list hold Universe data
only, so they may go to the scrape bucket. The Roboflow study found the R7 URL unsigned
(`docs/scraping/roboflow/image-metadata.md`, point 3). So nothing new is needed for this. Moving
the tables to the bucket and running store on EC2 is the job of [TASK-213](../../backlog/tasks/task-213%20-%20Epic-2-dedup-and-store-run-fingerprint-the-project-dataset-images-on-machine01-dedup-the-eligible-Universe-datasources-store-what-is-kept-dataset-style-record-with-counts-licences-and-attribution-DEC-081-outcomes-D3-to-D5.md) (dedup and store run).

## Conclusion

The user accepted DEC-145 (Qwen check on a GPU-box local server) on 2026-12-02 and gave the lead
the go-ahead to build it: [TASK-351](../../backlog/tasks/task-351%20-%20Epic-2-GPU-box-Qwen-server-Qwen3-VL-8B-quantised-behind-an-OpenAI-compatible-server-on-the-GPU-box-localhost-SSH-tunnel-script-on-machine01-VRAM-and-seconds-per-image-on-synthetic-images-DEC-145.md) (server), [TASK-352](../../backlog/tasks/task-352%20-%20Epic-2-Qwen-check-a-local-backend-api_base-on-localhost-always-image-bytes-no-OpenRouter-privacy-block-backend-recorded-in-the-run-record-synthetic-tests-with-a-fake-server-DEC-145.md) (check code) and [TASK-353](../../backlog/tasks/task-353%20-%20Rule-and-guard-texts-for-DEC-145-the-GPU-box-as-an-inference-only-place-for-scraped-Universe-images-CLAUDE.md-DEC-082-paragraph-command-policy-D1-services.md.md) (rule and guard
texts). TASK-211 goes on with discover, the thumbnail check and the image listing, which need no
Qwen. OpenRouter stays a config choice.

## Open questions

- Should a later run show DEC-081 outcome D5 (one logged run on machine01 and one on EC2) by
  running discover and store on EC2?
