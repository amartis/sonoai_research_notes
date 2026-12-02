---
id: DIS-085
title: Epic 7 benchmark - independent UIdataGB test and local open-weight models
status: concluded
created: 2026-12-02
outcomes: [DEC-150]
related: [DEC-144, DEC-024, DEC-117, DEC-142, DIS-079]
---
# DIS-085: Epic 7 benchmark

## Question

[TASK-346](../../backlog/tasks/task-346%20-%20Decide-epic-7-benchmark-public-sets-and-class-mapping-other-solutions-on-our-test-groups-report-form-DEC-144.md) (decide the epic 7 benchmark): which public sets, which other solutions, how classes relate
and the report form. The user (2026-12-02) put this topic before dataset preparation and splitting.

## Facts checked

- UIdataGB: 10,692 gallbladder ultrasound images from 1,782 people, nine folders, all diseases, no
  normal class: gallstones; abdomen and retroperitoneum; cholecystitis; membranous and gangrenous
  cholecystitis; perforation; polyps and cholesterol crystals; adenomyomatosis; carcinoma; various
  causes of gallbladder wall thickening. CC BY 4.0. Sources:
  [Mendeley Data](https://data.mendeley.com/datasets/r6h24d2d3y/2),
  [Academic Torrents listing](https://academictorrents.com/details/aa2092fb6910c90c467a62293f74042a6ff7d251),
  [Data in Brief article](https://doaj.org/article/cb3c2428602a465a9918e1d536a27c6e). The folder name
  is the only class description found; the images were not looked at (patient-data rules apply to
  their handling as to any image).
- No public set with gallbladder disease outlines was found
  ([DIS-079](DIS-079-epic7-gallbladder-diseases-mission-output-models-topics.md) Table 3).
- Our images never leave machine01 ([DEC-024](../decisions/DEC-024-plain-never-leaves-machine01-ec2-label-studio-decrypts-in-ram.md)),
  so no model behind an API can see our test groups.
- "Polyps and cholesterol crystals": cholesterol polyps sit on the wall and do not move; free crystals
  and sludge move but cast no shadow; stones are made of crystals but shadow
  ([J Ultrasound review](https://pmc.ncbi.nlm.nih.gov/articles/PMC8137797),
  [Emory case](https://med.emory.edu/departments/emergency-medicine/sections/ultrasound/case-of-the-month/abdominal/gb_polyps.html)).
  The user asked why it would map to polyp; the analyst proposed "any spot class" instead.

## Options considered

| # | Question | Analyst's recommendation | Chosen by the user (2026-12-02) |
|---|---|---|---|
| 1 | Plan | (a) UIdataGB external test, (b) one or two open-weight public models run on machine01 on our test groups, (c) published UIdataGB results listed; report only, no bar | **As recommended** |
| 2 | UIdataGB classes | map four folders to our classes, "polyps and cholesterol crystals" to any spot class | **No mapping.** "Instead of force-matching against UIdataGB, I will see the overlap between the predicted classes and UIdataGB classes to see how they correlate"; "no foldering while UIdataGB test"; "it's independent benchmark" |

Table 1. The questions put to the user and the answers.

Reading of the user's words (stated in the session, 2026-12-02): the models run on the UIdataGB images
as one pool; folder names are not used during the test; afterwards a table of folder against
predicted class shows how they relate. The user confirmed this reading (2026-12-02): "No foldering, I will
decide folder after the test shows correlationship." The benchmark is independent: it does not shape the epic 7
split, metrics or bar.

## Conclusion

[DEC-150](../decisions/DEC-150-epic7-benchmark-independent-report-uidatagb-unmapped-local-models.md)
(epic 7 benchmark), accepted 2026-12-02.

## Open questions

- Which open-weight models: a follow-on task lists candidates that run on machine01.
- GBCU (boxes, normal / benign / malignant) only after the user signs its agreement.
