---
id: DIS-078
title: Epic 4 fatty liver public datasets download
status: concluded
created: 2026-12-01
outcomes: [DEC-141, DEC-142, DEC-143]
related: [DEC-117, DEC-063, DEC-015]
---
# DIS-078: Epic 4 fatty liver public datasets download

## Question

The user asked a lead session (scope: epic 4, public ultrasound datasets) to download the Byra
and BEHSOF fatty liver sets for training. [DEC-117](../decisions/DEC-117-epic4-mission-public-ultrasound-datasets.md)
(mission of epic 4) blocks every download until the storage rule for public ultrasound images is
decided, and epic 4 had no open board task. Which sets, where to store them, and on what terms?

## Options considered

- **Wait for the full consult on the five open points of DEC-117 point 4** (storage, commercial
  use, long-lived credential, boundary with epic 2, retrieval rules): one rule for all sets, but
  no download for now.
- **A narrow decision for the fatty liver sets only** (chosen): small sets (under 0.5 GB in all,
  per the stage 1 study), stored where public sets already live, S3 left for the full rule.
- **Which sets.** The [stage 1 study](../literature/epic4-public-ultrasound-datasets-study.md)
  lists six fatty liver sets: Byra (550 images, 55 patients, biopsy label, open), BEHSOF (1,669
  images, 113 people, Kaggle copy only), Saudi NAFLD (10,352 images, 384 patients, biopsy grade
  0 to 3, signed agreement, non-commercial), a Bangladesh NAFLD set (8 MB, class names that do not
  fit fatty liver, CC BY 4.0), a Kaggle upload of unknown source (33 MB) and a rat set (not
  human, dropped). Counts are from the study (checked on the web 2026-11-25), not rechecked.

## Conclusion

On 2026-12-01 the user said "ok" to a narrow decision, then "download all four. go autonomous.
make sure to download to public folder (/mnt/hgfs/ml_research_commonbox/public_datasets)".
"All four" is read as the four sets that need no signed agreement: Byra, BEHSOF, the Bangladesh
set and the Kaggle upload. The Saudi NAFLD set waits for the user's agreement. The folder named
by the user is the common box public folder that already holds MedNIST and Imagenette-320.
Recorded in [DEC-141](../decisions/DEC-141-epic4-fatty-liver-public-sets-common-box.md)
(fatty liver sets in the common box public folder); the board task is the epic 4 download task
created the same day.

Later on 2026-12-01 the user asked which public sets match the other disease labels of dataset
261023, then said "okay. download the other datasets as well." Recorded in
[DEC-142](../decisions/DEC-142-epic4-disease-label-public-sets-common-box.md) (disease-label sets in
the common box public folder), with its own download task. The user then said to keep the Bangladesh set and to treat every
public set with no licence stated as usable: [DEC-143](../decisions/DEC-143-public-sets-no-licence-usable.md)
(public sets with no licence stated count as usable).

## Open questions

- The user wrote "I guess we discuss on this" about the storage place. DEC-141 stores the sets
  in the common box (on machine02, reachable from the GPU box) as [DEC-063](../decisions/DEC-063-public-non-patient-datasets-root.md) public datasets; the
  full storage rule for public ultrasound images (DEC-117 point 4) stays open.
- The Saudi NAFLD request and agreement are the user's to file and sign.
- A Kaggle API token on machine01 is needed for BEHSOF and the Kaggle upload.
