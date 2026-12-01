---
id: DIS-075
title: Epic 2 image index size, ultrasound check place, licences and labels
status: concluded
created: 2026-11-30
outcomes: [DEC-131, DEC-132, DEC-133, DEC-135]
related: [DIS-041, DIS-054, DEC-081, DEC-082, DEC-096, DEC-035]
---
# DIS-075: Epic 2 image index size, ultrasound check place, licences and labels

## Question

Three Parked decision tasks of epic 2 (Roboflow Universe scraping,
[DEC-081](../decisions/DEC-081-epic2-mission-roboflow-universe-ultrasound-scraper.md)) blocked the
build tasks [TASK-206](../../backlog/tasks/task-206%20-%20Epic-2-datasource-index-keyword-and-similar-project-discovery-partial-image-index-with-np_md5_c3-dHash-embedding-and-image-URL-versioned-index-tables-under-the-scraping-root-synthetic-tests-DEC-081.md) (index step), [TASK-207](../../backlog/tasks/task-207%20-%20Epic-2-ultrasound-check-step-Qwen-on-sampled-images-per-datasource-ultrasound-sample-encounter-rate-aggregate-histogram-report-synthetic-tests-with-a-fake-model-DEC-081-point-5.md) (ultrasound check step) and [TASK-209](../../backlog/tasks/task-209%20-%20Epic-2-store-step-download-the-images-and-labelings-of-what-dedup-kept-to-the-scrape-bucket-or-a-local-folder-under-the-scraping-root-with-a-manifest-resumable-refuses-any-other-destination-synthetic-tests-with-a-fake-S3-DEC-081-DEC-082.md) (store step):

- [TASK-203](../../backlog/tasks/task-203%20-%20Decide-epic-2-partial-image-index-images-per-datasource-all-or-a-shortlist-how-the-shortlist-is-drawn-index-table-names-and-format-DEC-081-points-4-and-6.md) (partial image index): how many images per datasource the index fetches, how they are
  drawn, and the index table names ([DIS-041](DIS-041-epic2-roboflow-universe-scraping.md) open
  question 3).
- [TASK-204](../../backlog/tasks/task-204%20-%20Decide-epic-2-ultrasound-check-Qwen-model-where-it-runs-GPU-box-through-machine01-an-EC2-GPU-instance-or-CPU-and-images-checked-per-datasource-a-new-DEC-if-it-adds-a-place-for-plain-scraped-images-DEC-081-point-5-DEC-082-rule-2.md) (ultrasound check): which Qwen model, where it runs, and how many images per
  datasource it checks (DIS-041 open questions 1 and 2).
- [TASK-205](../../backlog/tasks/task-205%20-%20Decide-epic-2-licences-and-labelings-allowed-Universe-licences-how-attribution-is-kept-which-export-format-is-stored-DIS-041-open-questions-4-and-5.md) (licences and labelings): which Universe licences the store step accepts, how
  attribution is kept, and which label form is stored (DIS-041 open questions 4 and 5; terms
  Q6 and Q7 of `docs/scraping/roboflow/limits-and-terms.md` section 6).

Consult session of 2026-11-30, "on epic 2". The retrieval path
([DEC-096](../decisions/DEC-096-epic2-retrieval-path-official-routes-terms-reading-fetch-budget.md))
was already decided: one request per image, under a fetch budget of about 20,000 requests a day.

## Options considered

**Q1. Image index size (TASK-203).** The 2026-10-23 discover run left 216 candidate datasources
(DIS-041).

- **A (chosen): 50 random images per datasource first, then all images** of the datasources that
  pass the ultrasound threshold, and only when dedup works per image. First pass about
  216 x 50 = 10,800 requests, about half a day under the budget.
- B: all images of every candidate at once. One pass, but most requests go to datasources the
  check later drops (DEC-096: 100,000 image requests take about 5 days).
- C: 20 images first. Faster, but the rate per datasource moves in steps of 5%.

**Q2. Where the ultrasound check runs (TASK-204).** The GPU box runs Qwen3-VL-8B in 4-bit
([DEC-035](../decisions/DEC-035-qwen3-vl-second-annotator-on-gpu-box.md)) but is not a place for
plain scraped data ([DEC-082](../decisions/DEC-082-scraped-universe-images-plain-in-a-private-s3-bucket.md)
point 2).

- Offered: Qwen3-VL-2B on CPU where the scraper runs (Claude's recommendation; no rule change);
  the GPU box through machine01 (new DEC adding the GPU box); an EC2 GPU instance.
- **The user chose a fourth option: a pay-per-call cloud API serving Qwen3-VL-8B**, and asked for
  the facts on Qwen3-VL-2B. Facts found (2026-11-30):
  - Qwen3-VL-2B-Instruct: 2B parameters, BF16 weights about 4.3 GB, Apache-2.0
    (<https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct>); no RAM, VRAM or CPU requirement stated
    on the card or in the README (<https://github.com/QwenLM/Qwen3-VL>). The 8B card states
    9B parameters in BF16 (<https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct>).
  - 2B against 8B, thinking mode, from the text of the Qwen3-VL Technical Report
    (arXiv 2511.21631v2, <https://arxiv.org/abs/2511.21631>, section 5.1): MMBench-EN 79.9
    against 85.3, MMStar 68.1 against 75.3. Non-thinking multimodal numbers sit in image tables
    and were not read.
  - Qwen3-VL-8B-Instruct is sold per call by OpenRouter
    (<https://openrouter.ai/qwen/qwen3-vl-8b-instruct>; listed prices disagree between pages,
    about USD 0.12 to 0.25 per million input tokens, unverified until read on the live page) and
    by Alibaba Cloud Model Studio
    (<https://www.alibabacloud.com/help/en/model-studio/qwen3-vl-8b-instruct>; price not read).
  - Cost for 10,800 images: a few US dollars, Claude's estimate at about 500 input tokens an
    image (unverified).
- Follow-up: how images reach the API. **Chosen: the public Roboflow source URL only** (the API
  fetches the image itself; no bytes leave our machines), with image bytes as a fallback for
  images a provider cannot fetch. Not taken: always sending image bytes; the 2B model on CPU.
- An API is a new place that sees scraped Universe images, so DEC-132 amends DEC-082 point 2.

**Q3. Licences and labels (TASK-205).** A live sample of 32 ultrasound projects (2026-11-24,
limits-and-terms.md 5.1) had CC BY 4.0 (31) and MIT (1), none empty.

- Offered: store any named licence including BY-NC-SA 4.0 and skip an empty licence (Claude's
  recommendation); open licences only; everything, flagged.
- **The user chose: store everything, including an empty licence, and flag it.** Claude's
  concern, said once in the options: an empty licence reads as "all rights reserved" in the
  Roboflow docs (S13), so the bucket may hold data that cannot be used later.

## Conclusion

- [DEC-131](../decisions/DEC-131-epic2-partial-image-index-50-then-all.md): the image index.
- [DEC-132](../decisions/DEC-132-epic2-ultrasound-check-qwen3-vl-8b-pay-per-call-api-url-only.md):
  the ultrasound check by a pay-per-call API, URL only; amends DEC-082 point 2.
- [DEC-133](../decisions/DEC-133-epic2-licences-store-all-flagged-r8-json-labels.md): licences
  and labels.
- Board: TASK-203, TASK-204 and TASK-205 to Review; TASK-206, TASK-207, TASK-209, [TASK-211](../../backlog/tasks/task-211%20-%20Epic-2-first-index-run-discover-image-index-and-ultrasound-check-over-Universe-aggregate-report-with-the-histogram-of-the-ultrasound-sample-encounter-rate-for-the-user-DEC-081-outcome-D1.md) and
  [TASK-213](../../backlog/tasks/task-213%20-%20Epic-2-dedup-and-store-run-fingerprint-the-project-dataset-images-on-machine01-dedup-the-eligible-Universe-datasources-store-what-is-kept-dataset-style-record-with-counts-licences-and-attribution-DEC-081-outcomes-D3-to-D5.md) updated; [TASK-320](../../backlog/tasks/task-320%20-%20Rule-and-guard-texts-for-DEC-132-the-epic-2-model-API-as-a-place-that-sees-scraped-Universe-images-CLAUDE.md-DEC-082-paragraph-command-policy-D1-services.md-scraping-README.md) (rule and guard texts of DEC-132, infra) new; [TASK-280](../../backlog/tasks/task-280%20-%20Roboflow-CLI-steps-build-the-client-from-the-scraping-config-under-its-fetch-budget-and-daily-request-counts.md) (client
  from the scraping config) out of Triage.

## Open questions

- Terms Q6 (missing licence) and Q7 (non-commercial use) are not answered; DEC-133 stores and
  flags instead. They return when a datasource is brought into a project dataset (DIS-041 open
  question 6, outside this epic).
- Whether the chosen API provider can fetch `source.roboflow.com` URLs, and its data-retention
  terms: checked in TASK-207 before any real run.

## Follow-up: before the first scraping run (same session)

The user asked what is left before the first index run (TASK-211) and widened the keywords:
mammography, echocardiogram, the disease names of the organs and of the label tables, in Latin,
English and other languages. The disease names are in the committed `configs/data/label_taxonomy.yaml`
(53 disease names, 18 organs), so no table was read.

- **Q4. Languages.** Chosen (Claude's recommendation): English and Latin plus Spanish,
  Portuguese, French, Chinese, Turkish and Indonesian, with hits reported per language. Not
  taken: English and Latin only. The user then excluded mammography (X-ray).
- **Q5. Check cost.** Chosen (Claude's recommendation): 5 images first, 50 only when at least 1
  of the 5 is ultrasound. Not taken: 50 for every datasource.
- **Q6. Validating the check.** Chosen (Claude's recommendation): a proxy in the run report
  (rates of datasources whose text says ultrasound against the others) and the user's look at
  about 100 scraped images in Label Studio before the threshold. The user noted that Qwen3-VL
  already served the project's B-mode crop and ultrasound check, so the check starts from that
  prompt. Not taken: the proxy alone.
- Left for after the first run: the dedup settings of TASK-213 (dedup unit, unique share to
  keep a datasource, near-duplicate distance), set after the values; the project dataset
  version and its tables, approved before that run. Claude's choice: the first run fetches from
  machine01.

Outcome: [DEC-135](../decisions/DEC-135-epic2-query-list-staged-ultrasound-check-validation.md).
