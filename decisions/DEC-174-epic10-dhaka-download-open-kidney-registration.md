---
id: DEC-174
title: Epic 10 downloads the Dhaka abdominal organ set and uses Open Kidney after a registration, under its strictest licence reading
status: accepted
area: [datasets, data-security]
created: 2026-12-04
from: [DIS-100]
related: [DEC-170, DEC-141, DEC-142, DEC-143, DEC-194]
superseded_by:
---
# DEC-174: Epic 10 downloads the Dhaka abdominal organ set and uses Open Kidney after a registration, under its strictest licence reading

## Context

Rule 4 (training data) of [DEC-170](DEC-170-epic10-mission-kidney-findings-on-ultrasound.md) (the
epic 10 mission, kidney disease ultrasound diagnosis) lists two public kidney candidates not yet
downloaded. [DEC-142](DEC-142-epic4-disease-label-public-sets-common-box.md) (epic 4 disease-label
public sets) left out sets that need a registration. The user decided on 2026-12-04
([DIS-100](../discussions/DIS-100-epic10-further-public-kidney-sets-dhaka-open-kidney.md), the
discussion of the two sets).

**Changed on 2026-12-10:** the last sentence of point 5 (the use of Open Kidney) is replaced by
[DEC-194](DEC-194-epic10-open-kidney-sealed-test-set-not-training.md) (Open Kidney is a sealed kidney outline test set, not training data; accepted).

## Decision

1. **Dhaka abdominal organ set: download, then inventory.** The set (DOI 10.54718/LZXF6315) goes to
   the common box public folder under the rules of
   [DEC-141](DEC-141-epic4-fatty-liver-public-sets-common-box.md) points 2 to 7 (storage, content,
   official route only, licence and trust, privacy, a dataset record) and DEC-142 point 3 (keep at
   least 10 GB free). The licence on the official landing page (CC BY 4.0) is the one recorded; the
   Kaggle copy is not used. The user's ok covers: the download by the official route, unpacking it
   in the common box public folder, and reading the set's own label and metadata files to count
   kidney images, normal against abnormal, and copies inside the set. If the size leaves less than
   10 GB free, the task stops and asks.
2. **Dhaka set use waits for admission.** Training use follows the one-by-one admission of DEC-170
   rule 4, after the inventory and the fingerprint match of DEC-170 rule 5. It is never a test set.
3. **Open Kidney: the user registers.** The user fills in the registration form in their own name;
   no agent registers, accepts terms or writes to the maintainers. This departs from DEC-142's
   "left out: needs a registration" for this set only.
4. **Open Kidney: the strictest licence reading binds.** Non-commercial, research use only, never
   redistributed: it stays in the common box public folder and on machine01 and goes to no other
   machine or service. A later statement from the maintainers can relax this only through a new DEC.
5. **Open Kidney download after access.** A download task waits (Parked) until the user has access;
   then it downloads by the route the maintainers give and writes the dataset record with all three
   licence statements and the binding reading. Its use is stage 2 of DEC-170 (rule 10: kidney
   compartments as outlines), admitted one by one under rule 4 after the match of rule 5.
6. **Privacy.** No agent opens, renders or describes an image of either set; committed text holds
   counts only, no file names of the sets' images.

## Consequences

- Two more sets join the fingerprint match of DEC-170 rule 5 once downloaded.
- Open Kidney cannot be part of any model or data shipped outside machine01 and the common box.

## Fallback

If the Dhaka inventory finds too few kidney images to matter, the set stays downloaded and is not
admitted. If the registration is refused, Open Kidney stays out and stage 2 outlines come from new
labels on 261023 only.
