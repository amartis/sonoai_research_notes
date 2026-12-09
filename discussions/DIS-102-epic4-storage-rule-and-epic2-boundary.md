---
id: DIS-102
title: Epic 4 - storage rule for public ultrasound sets and the boundary with epic 2
status: concluded
created: 2026-12-09
outcomes: [DEC-179, DEC-180]
related: [DEC-063, DEC-082, DEC-117, DEC-141, DEC-142, DEC-156]
---
# DIS-102: Epic 4 - storage rule for public ultrasound sets and the boundary with epic 2

## Question

Two open points of [DEC-117](../decisions/DEC-117-epic4-mission-public-ultrasound-datasets.md)
(mission of epic 4) point 4: where public ultrasound sets may be stored, and where epic 4 ends and
epic 2 (Roboflow Universe scraping) begins. Now, because the per-set decisions ([DEC-141](../decisions/DEC-141-epic4-fatty-liver-public-sets-common-box.md), [DEC-142](../decisions/DEC-142-epic4-disease-label-public-sets-common-box.md),
[DEC-174](../decisions/DEC-174-epic10-dhaka-download-open-kidney-registration.md)) keep the sets in the common box public folder, which had 46 GB free of 176 GB on 2026-12-04,
while the stage 1 study's first download group is about 766 GB.

## Options considered

Question 1, storage rule:

- **One rule: plain in the common box public folder, a new private S3 bucket and the EC2 download
  instance; training on the GPU box and RunPod** (the study's default, Section 7 question 1). Pros: the
  stage 1 plan fits; same pattern as [DEC-082](../decisions/DEC-082-scraped-universe-images-plain-in-a-private-s3-bucket.md); one rule instead of one decision per set. Cons: a monthly
  AWS cost (study estimate about $5 to $29 per month for 1,246 GB, prices partly unverified).
- **Common box only, per-set decisions, no S3.** Wins if the needed sets fit in about 40 GB or no
  monthly AWS cost is wanted.
- **enc1 everywhere.** Wins if public images should count as patient data in every place.

Question 2, boundary with epic 2:

- **By download host**: Roboflow Universe is epic 2, every other host epic 4; for a set on both, epic 4
  downloads the original. Pros: one set of storage rules per copy; originals carry the stated licence
  and the paper's labels; no new catalog code.
- **By origin**: a Roboflow copy of a published set counts as epic 4. Wins if Roboflow copies carry
  labels the originals lack or originals are often unreachable.

Question 3, credential for machine01 (asked because question 1 adds a bucket):

- **The existing AWS sign-in** (profile `agent-toolkit`, `aws login`, 12-hour credentials) and an
  instance role for the download instance. Pros: no new secret; the policy already allows
  `claude-agent-*` buckets; simplest. Not checked: whether the policy allows the Object Lock settings.
- **IAM Roles Anywhere** (the study's default). Wins if machine01 jobs must reach the bucket longer
  than one sign-in.

## Conclusion

The user answered "ok" to the three defaults on 2026-12-09:

- [DEC-179](../decisions/DEC-179-epic4-public-ultrasound-sets-storage-rule.md): the storage rule,
  with the credential as its point 7.
- [DEC-180](../decisions/DEC-180-epic4-epic2-boundary-by-download-host.md): the boundary by download
  host.

Board tasks: one aws task for the public bucket, one infra task for the rule texts (CLAUDE.md,
command-policy rule D1, services.md), and a Triage task for the study's two AWS security findings
(Table 9, row 17). The download instance and the first download run wait for research round 2 and a
later consult session.

No new global term. "Public ultrasound set" is a descriptive phrase; the open glossary proposal
T380-1 ("public set") covers the same idea and is left to its own review.

## Open questions

Still open from DEC-117 point 4: commercial or non-commercial use, and the retrieval rules for epic 4.
