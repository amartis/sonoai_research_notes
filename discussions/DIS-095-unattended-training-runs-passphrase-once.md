---
id: DIS-095
title: Unattended training runs - the data passphrase typed once per machine session, not once per run
status: concluded
created: 2026-12-03
outcomes: [DEC-165]
related: [DEC-005, DEC-083, DEC-018, DIS-042, DEC-032]
---
# DIS-095: Unattended training runs - passphrase once per machine session

## Question

Every training run on RunPod waits at the data passphrase prompt (`scripts/train.py` through
`sonoai.secure.keys`), and so does every run on the GPU box (machine02, Windows with WSL). The
user has to attend each run, so Claude cannot run several experiments while the user is away.
How can runs go on without the user, while the passphrase stays out of files, environment
variables and RunPod secrets ([DEC-083](../decisions/DEC-083-runpod-enc1-images-from-s3-and-encrypted-checkpoint-backups.md),
RunPod data from S3 and encrypted backups; `deploy/runpod/README.md`; rule E3 of
`docs/command-policy.md`, the exp agent never handles the passphrase)?

machine01 needs nothing: local research there uses plain-style data
([DEC-018](../decisions/DEC-018-plain-style-for-local-research.md), local research on plain style), so no passphrase is asked.

## Options considered

- **A, run holder on the pod**: the passphrase is typed once per pod; one process keeps the key
  in memory and runs the training plans put in a queue folder, one after another. Small; keeps
  "typed at the prompt". A new pod or a resume after a lost pod still needs the user.
- **B, key holder on machine01** (like `ssh-agent`): typed once a day on machine01, the key goes
  to each pod over SSH. Also covers new pods and resumes, but while unlocked any process on
  machine01 (Claude sessions too) can get the key. Needs a change of DEC-083 and rule E3.
- **C, passphrase as a RunPod secret**: fully unattended, but a permanent secret at a third
  party; [DIS-042](DIS-042-runpod-data-from-s3-and-checkpoint-backups-to-s3.md) rejected a permanent key at RunPod for the same reason. Rejected.
- **A generalized** (the user's proposal): a queue that takes any command, with hooks. Taken,
  with one limit: a command that can reach the key can print it, so "any command gets the key"
  would mean whoever writes to the queue (Claude too) can decrypt the data. So the queue is
  general and keyless; only a short list of project commands gets the key, from a key holder
  that starts them itself.

Note found on the way: [DEC-005](../decisions/DEC-005-enc1-dataset-style.md) (enc1 store) still
allows `SONOAI_DATA_PASSPHRASE` as a RunPod secret for unattended runs, while the RunPod README
and rule E3 forbid it. DEC-165 point 9 settles it.

## Conclusion

The user accepted A generalized on 2026-12-03 (consult session), with the queue program pueue,
the key only for listed project commands, the GPU box included, the exp agent allowed to queue
runs listed in its task, and an idle pod that stops itself. Recorded in
[DEC-165](../decisions/DEC-165-key-holder-and-job-queue-for-unattended-runs.md). Board tasks:
[TASK-397](../../backlog/tasks/task-397%20-%20Key-holder-sonoai-keyhold-and-keyed-runner-sonoai-run-for-unattended-runs-DEC-165-points-1-to-3.md) (key holder and `sonoai-run`), [TASK-398](../../backlog/tasks/task-398%20-%20pueue-queue-and-hooks-on-RunPod-and-the-GPU-box-idle-pod-self-stop-check-runbooks-DEC-165-points-4-to-6-and-8.md) (pueue, hooks, runbooks) and [TASK-399](../../backlog/tasks/task-399%20-%20Command-policy-exp-agent-and-services-text-for-queued-unattended-runs-DEC-165-points-7-and-9.md)
(command policy and exp agent text).

The user asked whether RunPod has an "auto stop after idle" setting. Checked with the RunPod
plugin's concept rules (rule `pod.scheduled-stop`, docs.runpod.io/pods/manage-pods, seen
2026-09-28): there is no idle or timer setting in the REST v2 API or `runpodctl`
(`--stop-after` was never enforced and was removed in runpodctl 2.12.0). The documented way is
`runpodctl pod stop $RUNPOD_POD_ID` run from inside the pod. A stopped pod still bills for its
disk and volume.

## Open questions

- Does a pod started from our image have an API key that lets it stop itself, without us
  adding a secret? Unverified; the infra task checks it first (DEC-165 point 6).
- On the GPU box, do members share one Linux user? If so, another member could reach a key
  holder's socket. The infra task reports it; the idle time limits the window meanwhile.
