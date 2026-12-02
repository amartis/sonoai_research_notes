---
id: DIS-091
title: Epic 7 optimisation - epic 3 recipe, three seed-0 runs on RunPod
status: concluded
created: 2026-12-02
outcomes: [DEC-158]
related: [DEC-144, DEC-149, DEC-155, DEC-157, DEC-115, DEC-134, DEC-109]
---
# DIS-091: Epic 7 optimisation

## Question

[TASK-345](../../backlog/tasks/task-345%20-%20Decide-epic-7-optimisation-balancing-loss-optimiser-augmentation-precision-run-length-machine-seeds-DEC-144.md) (decide epic 7 optimisation): balancing, loss, optimiser, augmentation, precision, run length,
machine, run plan and seeds for the three epic 7 models.

## Facts checked

- Epic 3's recipe ([DEC-115](../decisions/DEC-115-epic3-model-balancing-loss-augmentation-precision-length.md) rules 2 to 7) runs on one RunPod 48 GB card ([DEC-134](../decisions/DEC-134-epic3-48gb-runpod-cards.md)); epic 3 is comparing the
  stretch and fit-scale resize modes (its page, Next, 2026-12-02).
- Epic 7 positives (strict_v1, index v2): polyp 248, stone 299, tumor 133, cholecystitis 860, out of
  15,257 samples to split ([gallbladder_e7_counts](../datasets/261023/gallbladder_e7_counts.md)).

## Options considered

| # | Question | Analyst's recommendation | Chosen by the user (2026-12-02) |
|---|---|---|---|
| 1 | First round and machine | 3 runs, seed 0, one per model, epic 3's recipe and its winning resize mode (stretch if not settled), sampler over polyp, stone, tumor and cholecystitis, equal loss weights of the joint model's two layers; one RunPod 48 GB card; each run approved by the user; seeds 1 and 2 later. Alternatives: the GPU box; 6 runs comparing both resize modes | **As recommended** |

Table 1. The question put to the user and the answer.

## Conclusion

[DEC-158](../decisions/DEC-158-epic7-optimisation-epic3-recipe-three-seed0-runpod-runs.md), accepted
2026-12-02.
