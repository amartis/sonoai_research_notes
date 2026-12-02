---
id: DEC-153
title: Epic 7 split - one searched split by whole datasource groups with minimum counts; the bar's negatives show the gallbladder
status: accepted
area: [datasets, training]
created: 2026-12-02
from: [DIS-087]
related: [DEC-144, DEC-149, DEC-103, DEC-108, DEC-109]
superseded_by:
---
# DEC-153: Epic 7 split

## Context

[DIS-087](../discussions/DIS-087-epic7-splitting-gallbladder-visible-negatives-searched-group-split.md)
(epic 7 dataset preparation and splitting). Rules 3 and 4 are the user's answers of 2026-12-02; the
others were decided by the analyst under the user's instruction to lead and ask only important
questions.

## Decision

1. **Samples to split.** The samples of 261023 with a known state under strict_v1 on index v2 for at
   least one of `gallbladder_polyp`, `gallbladder_stone`, `gallbladder_tumor`, `cholecystitis`
   (15,257 samples in 55 datasource groups on 2026-12-02). One split for the three epic 7 models
   ([DEC-144](DEC-144-epic7-mission-gallbladder-diseases.md) rule 3, epic 7 mission).
2. **Labels.** strict_v1 for validation and test; strict_v1 for training, loose_v1 a later training
   option (optimisation topic). Contested pairs are unknown, as strict_v1 gives them.
3. **Negatives.** Training uses every known negative. The bar of DEC-144 rule 5 measures specificity
   on negatives with the gallbladder visible (the sample is also positive for the organ label
   `gallbladder` under strict_v1); specificity on all known negatives is reported beside it.
4. **Searched split by whole groups.** Test and validation are whole datasource groups, each 12% to
   22% of the samples; no group is in two parts; training is the rest. Each of test and validation
   holds at least: 25 polyp, 25 stone, 15 tumor and 50 cholecystitis positives; 50 cholecystitis
   negatives and 100 samples negative for every known spot label, both with the gallbladder visible.
   Search as [DEC-108](DEC-108-epic3-split-test-and-validation-by-whole-groups.md) rule 4 (seed 0,
   20,000 tries); among the splits that fit, the one leaving the most tumor positives in training, then
   the one closest to 15% each. If none fits, nothing is written and the closest options go to the
   user. The split is independent of epic 3's split; epic 3's test groups may be in epic 7 training.
5. **Input.** 512 x 512 and the two resize modes of
   [DEC-109](DEC-109-epic3-input-512-no-minimum-side-two-resize-modes.md) (epic 3 input), no minimum
   crop side.
6. **Output.** A sample file under `derived/` with a new versioned name and its enc1 copy, as DEC-108
   rule 5, with the state and outline columns the epic 7 task ([DEC-149](DEC-149-epic7-task-form-spot-softmax-allowed-sets-cholecystitis-sigmoid-joint.md), [TASK-357](../../backlog/tasks/task-357%20-%20Epic-7-task-seg_gb_v1-spot-softmax-with-allowed-class-sets-polyp-and-tumor-shared-stone-takes-its-overlap-cholecystitis-sigmoid-layer-joint-model-with-both-layers-synthetic-tests-DEC-149.md)) reads; its dataset
   record gives, per part and class: samples, positives, negatives, negatives with the gallbladder
   visible, groups with a positive, the largest group's share, and the 50 samples outlined as both
   polyp and tumor. Validation scores are given with a 95% interval from a bootstrap over groups
   (DEC-108 rule 6).

## Consequences

- If fewer than 80 tumor positives are left in training, the split task stops and asks the user.
- A model compared with epic 3 on the same images is not possible from this split; the benchmark
  ([DEC-150](DEC-150-epic7-benchmark-independent-report-uidatagb-unmapped-local-models.md)) does not need it.
