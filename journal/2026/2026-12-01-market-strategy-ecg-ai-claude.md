# 2026-12-01: market and strategy study for ECG AI next to ultrasound AI (Claude)

Written by Claude (Fable 5.2) at the user's request: act as the team's market and business
strategist; the team has invested in an ultrasound dataset and considers ECG AI (ECG =
electrocardiogram, the recording of the heart's electrical signal) as a second focus; analyse the
market in a systematic way and propose a staged plan under several scenarios (investment level,
countries to incorporate in or cooperate with), using regional differences.

## What was made

- Study: [market-strategy-ecg-ai-study.md](../../literature/market-strategy-ecg-ai-study.md)
  (own assets, the two signals compared, ECG market and payers, players, open data and models,
  regions, seven options, recommendation, staged plan for both signals, scenarios by investment
  level, by partner found and by country, risks, three questions).
- Evidence notes: [01 own dataset by image](../../literature/market-strategy-ecg-ai-notes/01-own-dataset-by-image.md),
  [02 ECG market, players, data](../../literature/market-strategy-ecg-ai-notes/02-ecg-market-players-data.md),
  [03 ECG by region](../../literature/market-strategy-ecg-ai-notes/03-ecg-regions-regulation-payment.md).
- It builds on version 1 of the [ultrasound study](../../literature/market-strategy-ultrasound-ai-study.md)
  (ultrasound AI market, staged plan from dataset to sales) and changes none of its files.

## How

- 50 web searches. Most market facts are search summaries of pages that were not opened; the study
  marks each claim as primary page read, search summary, own assumption, or memory.
- One page-fetch run over 10 public pages: 8 read (three dataset pages, two model cards, one data
  listing, one US regulator page, one company page on the US payment rate), 2 refused.
- With the user's ok of 2026-12-01 for this task, three tables of dataset version 261023 (plain
  style) were read in memory on machine01: `taskcrops_df`, `flags_df`, `polygons_df`. Read only,
  aggregates only, nothing written to the data root, no image opened.
- The user stated that the team has no ECG data, device or partner today.
- No document and no ECG data was downloaded. Nothing was committed.

## Main result

- By distinct image, the dataset is an abdomen dataset: liver and bile ducts 18,331 of 29,468 images
  (62.2%), kidney 11,131 (37.8%), gallbladder 4,467 (15.2%). Only 26 images (0.1%) carry a heart
  label, in 2 of 72 datasources, and no label names a heart disease.
- Recommendation of the study: keep the abdominal ultrasound assistant as the core and add ECG as a
  small, bounded option (about 4 person-weeks in the first 3 months, built on public data and open
  models, with a gate at month 3). Best-fitting ECG plays: one product for buyers who do both tests
  in one visit, and a reader for printed ECGs. A full ECG line only when a device maker or a
  hospital with linked records signs.

## Open

- The three questions of the study's Section 13 (take the option as sized; which partner first; who
  fills the rights register for the ultrasound data).
- A second version of the ultrasound study is being written in another session; the two should be
  read together once it exists.
- No decision record and no board task was created; the study only proposes.
