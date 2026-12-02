# Epic 7 benchmark candidates: open-weight models and published UIdataGB results

- Date: 2026-12-02. Written by Claude (Opus 5.5) for [TASK-358](../../backlog/tasks/task-358%20-%20Epic-7-benchmark-candidates-open-weight-models-for-gallbladder-lesions-that-run-on-machine01-and-published-UIdataGB-results-DEC-150.md) (epic 7 benchmark candidates), at the
  user's request in the lead session.
- Question: [DEC-150](../decisions/DEC-150-epic7-benchmark-independent-report-uidatagb-unmapped-local-models.md)
  (epic 7 benchmark) rule 4 runs one or two public models with open weights on our test groups, on
  machine01 only ([DEC-024](../decisions/DEC-024-plain-never-leaves-machine01-ec2-label-studio-decrypts-in-ram.md), plain data never leaves machine01); rule 5 lists published UIdataGB
  results for context. Which models, and which results?
- How: six web searches on 2026-12-02 (search-result summaries; no repository, licence file or
  model card was opened). So every licence, weight file and memory figure below is **unverified**
  until the repository is opened. No data and no images were used.

## Candidate models

| Model | What it does | Input it needs | Output | Weights | Licence | Fit for epic 7 | Source |
|---|---|---|---|---|---|---|---|
| GBCNet (IIT Delhi, 2022) | gallbladder cancer detection on B-mode ultrasound, trained on GBCU | an image (it finds the gallbladder region itself) | normal / benign / malignant per image | "source code and pre-trained models" listed on the project page; repository github.com/sbasu276/GBCNet (unverified) | not found | the only gallbladder-specific model found; its "malignant" score can sit beside our tumor and any-spot scores on our test groups | [project page](https://gbc-iitd.github.io/gbcnet), [arXiv 2204.11433](https://arxiv.org/abs/2204.11433v1) |
| UltraSam (Strasbourg, 2024; revised 2025-11) | SAM-style segmentation fine-tuned on 43 public ultrasound sets (US-43d, 280,000+ images, 50+ structures) | a point or box prompt per object | an outline per prompt | checkpoint `UltraSam.pth` on the authors' server, per a README copy of 2024-11 that also said the code was then private (unverified now) | not found (the paper is CC BY 4.0, which does not cover the weights) | outline quality given a box: with boxes from our own outlines it measures how well a general model outlines our lesions, not whether it finds them | [arXiv 2411.16222](https://arxiv.org/html/2411.16222v2) |
| MedSAM (2024) | SAM fine-tuned on over one million medical image-mask pairs | a box prompt | an outline | public (unverified here) | not checked | as UltraSam; the UltraSam paper says MedSAM does worse on ultrasound | [Nature Communications, PMC10803759](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10803759/) |
| EchoCare (2025) | ultrasound foundation model; its evaluation includes lesion segmentation | an image, after fine-tuning a head | depends on the head | public per the paper, github.com/CAIR-HKISI/EchoCare (unverified) | not checked | a backbone, not a ready model: using it means training on 261023, which is a new recipe, not a benchmark | [arXiv 2509.11752](https://arxiv.org/abs/2509.11752) |
| OpenUS (2025) | self-supervised ultrasound backbone (vision Mamba) | as EchoCare | as EchoCare | code at github.com/XZheng0427/OpenUS (unverified) | not checked | as EchoCare | [arXiv 2511.11510](https://arxiv.org/html/2511.11510v1) |

Table 1. Candidate public models, 2026-12-02. GPU memory and weight sizes were not found in the
search summaries; they come from the repositories.

## Published UIdataGB results

| Work | Task | Result | Note | Source |
|---|---|---|---|---|
| Obaid et al., Diagnostics 2023 (the dataset's authors) | nine-class image classification; VGG16, InceptionV3, ResNet152, MobileNet | MobileNet accuracy 98.35% | predates the 2024 dataset paper; the data version and split are not checked; no normal class, so no specificity | [PMC10217597](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10217597/) |
| arXiv 2512.23033 (2025) | ten classes: UIdataGB's nine plus GBCU's normal | not read | a software platform paper; metrics not checked | [arXiv 2512.23033](https://arxiv.org/pdf/2512.23033) |

Table 2. Published UIdataGB results found on 2026-12-02. They are classification results on a set
with no normal class; DEC-150 rule 5 lists them for context only, not as equals of our results.

## Recommendation

1. **GBCNet** on our test groups, as the gallbladder-specific comparison: its malignant score against
   our tumor and any-spot labels, and its normal score against our gallbladder-visible negatives. It
   runs offline on machine01 or the GPU box (enc1 data in memory), if the weights are there.
2. **UltraSam** for outline quality, with box prompts made from our test outlines: Dice against our
   spot-class outlines, beside our models' Dice. It answers "how well does a general ultrasound
   segmenter outline these lesions when told where they are", an upper bound for that model.

Before either runs, a task opens the repository, records the licence and weight file ([DEC-143](../decisions/DEC-143-public-sets-no-licence-usable.md) says
a public set with no stated licence is usable; whether that applies to model weights is the user's
call), and checks the memory need. No model behind an API sees our images (DEC-150 rule 4).
