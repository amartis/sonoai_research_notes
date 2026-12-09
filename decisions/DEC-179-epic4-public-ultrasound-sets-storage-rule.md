---
id: DEC-179
title: Storage rule for public ultrasound sets - plain in the common box public folder, a private S3 bucket and the EC2 download instance, training on the GPU box and RunPod, machine01 reaches the bucket with its existing AWS sign-in
status: accepted
area: [data-security, datasets, aws]
created: 2026-12-09
from: [DIS-102]
related: [DEC-024, DEC-052, DEC-063, DEC-082, DEC-117, DEC-141, DEC-142, DEC-156, DEC-180]
superseded_by:
---
# DEC-179: Storage rule for public ultrasound sets

## Context

- [DEC-117](DEC-117-epic4-mission-public-ultrasound-datasets.md) (mission of epic 4) point 4 left the
  storage rule for public ultrasound images open, and its Consequences stop every download until it is
  decided. [DEC-063](DEC-063-public-non-patient-datasets-root.md) (public non-patient datasets root)
  asks for its own decision for public images that may hold patient text.
- Since then public sets were approved one decision at a time:
  [DEC-141](DEC-141-epic4-fatty-liver-public-sets-common-box.md) (fatty liver sets),
  [DEC-142](DEC-142-epic4-disease-label-public-sets-common-box.md) (disease-label sets),
  [DEC-174](DEC-174-epic10-dhaka-download-open-kidney-registration.md) (epic 10 kidney sets) and the
  sealed external test sets of epics 9 and 10. All went plain into the common box public folder; none
  to S3.
- The common box had 46 GB free of 176 GB on 2026-12-04 ([TASK-413](../../backlog/tasks/task-413%20-%20Epic-9-download-the-public-set-BrEaST-breast-lesions-The-Cancer-Imaging-Archive-to-the-common-box-public-folder-as-the-sealed-external-test-set-with-its-dataset-record-DEC-168-rule-5-DEC-141-DEC-142.md) note, BrEaST download). The first
  download group of the [stage 1 study](../literature/epic4-public-ultrasound-datasets-study.md)
  (Section 5) is about 766 GB without the 480 GB EchoXFlow heart set.
- The study's Section 7, questions 1 and 3, proposed the defaults below (question 3 changed, see
  point 7). Cost estimate from its Section 6.3 (prices partly unverified): about $29 per month for
  1,246 GB in S3 Standard, about $5 per month after 90 days unread in Intelligent-Tiering; about $103
  to copy all of it back to machine01 once.

## Decision

The user accepted this on 2026-12-09 ("ok" to the defaults of [DIS-102](../discussions/DIS-102-epic4-storage-rule-and-epic2-boundary.md), questions 1 and 3).

1. **Scope.** A **public ultrasound set** here is an ultrasound dataset that its authors or a third
   party published openly (paper, data host), downloaded from a host other than Roboflow Universe
   ([DEC-180](DEC-180-epic4-epic2-boundary-by-download-host.md), the boundary with epic 2): the set's
   images and its own label and metadata files, and the download manifest (sizes, checksums). Not
   project data, not scraped Universe data
   ([DEC-082](DEC-082-scraped-universe-images-plain-in-a-private-s3-bucket.md)).
2. **Where public ultrasound sets may be stored plain** (not encrypted):
   - the common box public folder (`SONOAI_PUBLIC_DATA_ROOT`, one folder per set), as
     DEC-141 point 2 does today;
   - a new private S3 bucket for public sets, proposed name `claude-agent-sonoai-public` (the IAM
     policy allows only `claude-agent-*` buckets; the aws task confirms the name);
   - the EC2 download instance (its own disk, for the run).

   They may be copied as they are to the GPU box and RunPod for training, as DEC-063 allows. They are
   not put in the encrypted store.
3. **The bucket.** Private: all four Block Public Access settings on, server-side encryption, a policy
   that denies non-TLS requests, access only for the `claude-agent` IAM user and the download
   instance role, no public or shared presigned links. As a backup: versioning and Object Lock in
   governance mode with a default retention of 365 days; permanent deletes and lock bypass denied to
   everyone except the account root, in the bucket policy and in the agent's own policy (study
   Section 6.2). Made by CloudFormation under `deploy/aws/`. A route from the bucket to RunPod pods
   needs its own decision.
4. **Kept apart.** Nothing from a project dataset (images, tables, fingerprints, file or folder names)
   and nothing from the scraped zone goes to the bucket or the download instance. Dedup against
   project data runs on machine01.
5. **Sets behind an agreement.** A set behind a signed agreement, an approval or a registration is
   stored only in the places its terms allow; the download task reads the terms and records the
   places in the set's record. When the terms are unclear, the common box only.
6. **Unchanged.** No agent session opens, renders or describes a public ultrasound image (DEC-117,
   Consequences). Committed text holds counts only.
   [DEC-024](DEC-024-plain-never-leaves-machine01-ec2-label-studio-decrypts-in-ram.md) (plain-style
   project data never leaves machine01), DEC-082 and the enc1-only data bucket
   `claude-agent-sonoai-data` stay as they are. Which sets to download, and the retrieval rules, stay
   open points of DEC-117 point 4; until they are decided, each download follows a set list the user
   accepts and DEC-141 point 4 (official routes only).
7. **Credential.** machine01 reaches the bucket with its existing AWS sign-in (profile
   `agent-toolkit`, `aws login`, 12-hour credentials); the download instance uses an instance role.
   No new long-lived key. If the existing policy does not allow the Object Lock or deny settings of
   point 3, the aws task stops and asks. Best alternative kept: IAM Roles Anywhere, if machine01 jobs
   must reach the bucket for longer than one sign-in.
8. **Amends** DEC-063: its Consequence "a later public dataset that may hold patient data needs its
   own decision" is met by this DEC for public ultrasound sets. **Amends** DEC-141 point 2 (and
   DEC-142 point 1, which applies it): "they do not go to S3 until the full storage rule is decided"
   no longer holds; they may go to the bucket of point 3. DEC-117's stop on downloads is lifted for
   storage; each download still needs its set list.

## Consequences

- One aws task makes the bucket (point 3) after a read-only check of the agent's policy (point 7).
- One infra task changes the rule texts (CLAUDE.md plain-data rule, command-policy rule D1,
  `docs/services.md`); guard changes wait for the user's merge ([DEC-032](DEC-032-agent-roster-consult-and-lead-skills.md)).
- Copies from the bucket to machine01 are kept small (study Section 6.3): machine01 keeps downloading
  what it needs straight from the publishers; the bucket is the backup and the store for large sets.
- The download instance (EC2 stack), the plan file and the first download run are created by a later
  consult session, after research round 2 (epic 4 page, Next, step 3).
- Alternative not taken: store public ultrasound sets as enc1 everywhere. It would win if public
  images should count as patient data in every place, or if burned-in patient text is found often.
