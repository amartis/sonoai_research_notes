---
id: DEC-142
title: Epic 4 disease-label public sets go to the common box public folder
status: accepted
area: [datasets, data-security]
created: 2026-12-01
from: [DIS-078]
related: [DEC-141, DEC-117, DEC-063, DEC-015]
superseded_by:
---
# DEC-142: Epic 4 disease-label public sets go to the common box public folder

## Context

After [DEC-141](DEC-141-epic4-fatty-liver-public-sets-common-box.md) (fatty liver public sets in
the common box public folder), the user asked which public ultrasound sets match the disease labels
of dataset 261023 (hepatitis, cirrhosis, liver lesions, gallbladder, kidney, breast, thyroid,
uterus and ovary, and others). The answer came from the [epic 4 stage 1
study](../literature/epic4-public-ultrasound-datasets-study.md) (census checked on the web on
2026-11-25 and 2026-11-26). No set is labelled hepatitis or cirrhosis by name; the closest are
sets graded by fibrosis stage (stage F4 is cirrhosis). On 2026-12-01 the user said "okay. download
the other datasets as well." Discussion: [DIS-078](../discussions/DIS-078-epic4-fatty-liver-public-datasets-download.md)
(epic 4 fatty liver and disease-label downloads).

## Decision

1. **Scope.** DEC-141's rules (points 2 to 7: storage, content, retrieval, licence and trust,
   privacy, records) apply to these further sets, which need no signed agreement, approval or
   registration:
   - liver: SMC-LUD (liver cancer vs haemangioma, figshare), AUL (liver masses, Zenodo 7272660),
     M2-US (Zenodo 23558392; only its liver lesion and abdominal organ parts if they come as
     separate files), the liver fibrosis F0-F4 set (Joo et al. 2023, Kaggle re-upload), and the
     liver part of the Chinese image-report sets (link on GitHub);
   - gallbladder: UIdataGB (Mendeley Data, DOI 10.17632/r6h24d2d3y);
   - kidney: Kidney "Stone" and "No Stone" (Mendeley Data);
   - abdomen with ascites: the Abdominal Ultrasound Image Dataset of Karim and Ball (Scientific
     Data 2026, Scholars Junction);
   - breast: BUS-CoT, BUS-BRA, BUSI, BUSI_WHU;
   - thyroid: TN5000, ThyUS2Path, TN3K;
   - uterus and ovary: UFUV (uterine fibroid videos, Hugging Face) and the curated MMOTU 2D copy
     (Zenodo).
2. **Left out**, each with its reason: B-mode-and-CEUS-Liver (about 272 GB on TCIA, more than the
   common box's free space of about 40 GB on 2026-12-01); the Saudi NAFLD set, SYSU-FLL-CEUS, GBCU,
   GBUSV, Open Kidney, ThyroidXL and OpenThyroidDB (each needs a signed agreement, an approval, a
   registration or the acceptance of terms, which are the user's); the Kaggle cholecystitis upload
   (no source, low trust).
3. **Space.** The download keeps at least 10 GB free in the common box; it stops and asks before
   going lower.
4. **Trust and licence.** Sets with no licence stated (TN3K, the Chinese report sets) and
   re-uploads (the Kaggle fibrosis set, a Kaggle copy of BUSI if the original host is unreachable)
   are recorded as such; all sets are for research use only, and the non-commercial terms of any
   set are recorded.
5. **Report text.** The Chinese report sets hold report text; agents count report files but do
   not read, quote or summarise report text.

## Consequences

- One infra task downloads these sets and writes one record each in `docs/datasets/public/`.
- The full storage rule of [DEC-117](DEC-117-epic4-mission-public-ultrasound-datasets.md) point 4 (public ultrasound images) stays open for every other
  set.
