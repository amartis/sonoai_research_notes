---
id: DEC-141
title: Epic 4 fatty liver public sets go to the common box public folder
status: accepted
area: [datasets, data-security]
created: 2026-12-01
from: [DIS-078]
related: [DEC-117, DEC-063, DEC-015, DEC-024, DEC-052]
superseded_by:
---
# DEC-141: Epic 4 fatty liver public sets go to the common box public folder

## Context

The user asked on 2026-12-01 to download public fatty liver (liver steatosis) ultrasound datasets
for later training. [DEC-117](DEC-117-epic4-mission-public-ultrasound-datasets.md) (mission of
epic 4, public ultrasound datasets) says nothing is downloaded until the storage rule for public
ultrasound images is decided (its point 4). [DEC-063](DEC-063-public-non-patient-datasets-root.md)
(public non-patient datasets get their own root) covers public sets with no patient data and asks
for its own decision for sets that may hold patient data. Public ultrasound images are images of
real patients, published by their authors for research. The [epic 4 stage 1
study](../literature/epic4-public-ultrasound-datasets-study.md) lists six fatty liver sets; the
discussion is [DIS-078](../discussions/DIS-078-epic4-fatty-liver-public-datasets-download.md)
(epic 4 fatty liver download).

## Decision

The user accepted this on 2026-12-01 ("download all four. go autonomous").

1. **Scope: four sets now, one later.** This decision covers only these fatty liver sets from the
   stage 1 study (its abdomen note, rows 3, 6 and 14, and its table of minor uploads):
   - the Byra fatty liver set (Zenodo record 1009146);
   - BEHSOF, from the third-party copy on Kaggle (the original on figshare could not be reached);
   - the NAFLD severity set from Bangladesh (Mendeley Data, DOI 10.17632/6rg4hk6728, version 4);
   - the Kaggle upload "liver normal/mild/severe" (source unknown).

   The Saudi NAFLD set (Data in Brief 2024, DOI 10.1016/j.dib.2024.111266) is named here but is
   downloaded only after the user files the request on OSF (an open research file host) and signs
   its agreement; its terms (non-commercial research) then apply on top of this decision.
2. **Storage.** The sets go to the common box public folder, `public_datasets/` in the common box
   ([DEC-015](DEC-015-commonbox-runs-models.md), the folder on machine02 shared by all machines),
   one folder per set, as MedNIST and Imagenette-320 already are. On machine01 that is
   `SONOAI_PUBLIC_DATA_ROOT` = `/mnt/hgfs/ml_research_commonbox/public_datasets`. For storage
   and copies they are treated as DEC-063 public datasets: they may be used on the GPU box and
   RunPod for training; they are not put in the encrypted store. They do not go to S3 until the
   full storage rule of DEC-117 point 4 is decided.
3. **Content kept.** Images and the set's own label or metadata files. For BEHSOF, per-patient
   PDF reports and videos are not kept, if the copy holds any (they may carry patient details).
4. **Retrieval.** Official routes only: the Zenodo API, the Mendeley Data public API, and the
   Kaggle API with the user's own token. Download on machine01 (`aria2c` for files over about
   100 MB). Each archive's size and SHA-256 checksum is recorded.
5. **Licence and trust.** All four are for research use only. The licences of BEHSOF (Kaggle
   label "Other") and of the Kaggle upload are recorded as not checked. The Bangladesh set (its
   class names do not fit fatty liver) and the Kaggle upload (no source) are low trust: they are
   not used in training until a later check of their labels and origin.
6. **Privacy.** DEC-117's rule holds: no agent session opens, renders or describes an image of
   these sets. Agents report file counts, sizes, checksums and class counts only.
7. **Records.** Each set gets a short record in `docs/datasets/public/`, as for MedNIST: source,
   version or checksum, licence, attribution text, counts, and the trust note of point 5.
8. **Epic.** The download belongs to epic 4 (it serves later pathological diagnosis, DEC-117
   point 1). Training a fatty liver model is not decided here; it needs its own epic or decision.

## Consequences

- An infra task downloads the four sets and writes their records; the two Kaggle sets wait for a
  Kaggle API token on machine01.
- The full storage rule of DEC-117 point 4 stays open for every other public ultrasound set.
- `SONOAI_PUBLIC_DATA_ROOT` is commented out in machine01's `.env`; the task sets it for its runs
  (the `.env` itself is machine-only and not committed).
