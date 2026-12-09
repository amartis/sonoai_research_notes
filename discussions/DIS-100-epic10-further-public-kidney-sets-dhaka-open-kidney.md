---
id: DIS-100
title: Epic 10 further public kidney sets - the Dhaka abdominal organ set and Open Kidney
status: concluded
created: 2026-12-04
outcomes: [DEC-174]
related: [DEC-170, DEC-141, DEC-142, DEC-143, DIS-097]
---
# DIS-100: Epic 10 further public kidney sets - the Dhaka abdominal organ set and Open Kidney

## Question

Rule 4 (training data) of [DEC-170](../decisions/DEC-170-epic10-mission-kidney-findings-on-ultrasound.md)
(the epic 10 mission, kidney disease ultrasound diagnosis) names two public sets as training
candidates that are not downloaded: the Dhaka abdominal organ set and Open Kidney. Board task
[TASK-421](../../backlog/tasks/task-421%20-%20Decide-epic-10-further-public-kidney-sets-for-training-the-Dhaka-abdominal-organ-set-download-and-Open-Kidney-needs-a-registration-in-the-users-name-DEC-170-rule-4.md) (decide the further public kidney sets) asked the user, per set, whether it is downloaded,
and for Open Kidney whether the user registers and which licence text binds.
[DEC-142](../decisions/DEC-142-epic4-disease-label-public-sets-common-box.md) (epic 4 disease-label
public sets in the common box public folder) had left out sets that need a registration.

Facts are from the [epic 10 public sets study](../literature/epic10-kidney-ultrasound-public-sets-benchmark-products-study.md)
(its Table 2 rows and section B, known data problems):

- **Dhaka abdominal organ set** (Mississippi State archive, DOI 10.54718/LZXF6315): 5,468 images of
  563 patients, ten organ classes incl. kidney, normal or abnormal per image, two radiologists in
  separate batches. The kidney image count is not published; "abnormal" is not defined; images
  repeat across overlapping folders and some carry text overlays. Licence CC BY 4.0 on the official
  landing page; a Kaggle copy states CC BY-NC-SA 4.0. Size not checked.
- **Open Kidney** (Vancouver): 514 images of 514 patients, kidney capsule and three compartments
  (cortex, medulla, central echo complex) outlined by two sonographers; no disease label. Access by a
  registration form with manual review. Licence stated three ways: the repository README says
  CC BY-NC-SA with no redistribution, the arXiv paper says CC BY 4.0, and UltraBench 2 treats it as a
  research agreement with no redistribution.

## Options considered

Dhaka set:

- **Download, then an inventory decides use** (chosen): open licence on the official page, no
  registration; only a download shows how many kidney images it has; one data task. Weak: adds no
  trainable disease type.
- **Do not download**: keeps weak data out of the pool; loses the chance to count its kidney share.

Open Kidney:

- **The user registers now; the strictest licence reading binds** (chosen): its compartment outlines
  are the only source for stage 2 of DEC-170 (rule 10, kidney compartments as outlines); manual
  review takes time, so an early start costs little; the strict reading follows
  [DEC-143](../decisions/DEC-143-public-sets-no-licence-usable.md) (stated licences still bind).
- **Wait until stage 2 opens**: wins only if stage 2 may never happen.
- **Do not use it**: Open Kidney stays out of epic 10.

## Conclusion

The user chose both recommendations on 2026-12-04. Recorded in
[DEC-174](../decisions/DEC-174-epic10-dhaka-download-open-kidney-registration.md). Board tasks: a
download and inventory task for the Dhaka set (To Do) and a download task for Open Kidney (Parked
until the user has access). TASK-421 moves to Review.

## Open questions

- Which licence text Open Kidney's maintainers consider binding: settled only if the registration
  reply or the agreement text says so; until then the strict reading holds.
