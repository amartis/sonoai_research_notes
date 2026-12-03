---
id: DEC-165
title: Unattended training runs on RunPod and the GPU box - a key holder (passphrase once per machine session) and a keyless job queue with hooks
status: accepted
area: [training, infra]
created: 2026-12-03
from: [DIS-095]
related: [DEC-005, DEC-083, DEC-018, DEC-032, DEC-134]
superseded_by:
---
# DEC-165: Key holder and job queue for unattended runs

## Context

Every run on RunPod and on the GPU box (machine02, Windows with WSL) waits at the data
passphrase prompt, so the user attends each run
([DIS-095](../discussions/DIS-095-unattended-training-runs-passphrase-once.md), unattended
runs). machine01 is not concerned: local research there uses plain-style data
([DEC-018](DEC-018-plain-style-for-local-research.md), plain style for local research).

## Decision

The user accepted this on 2026-12-03 (consult session), answering the three questions of the
session with the recommended options and asking for a self-stop of an idle pod.

1. **Key holder, `sonoai-keyhold`** (proposed name). The user starts it once per machine
   session, in its own tmux session, on a RunPod pod or on the GPU box. It asks the passphrase
   at the prompt (as today), derives the key, checks it on the store's manifest, forgets the
   passphrase and keeps only the key in memory. It listens on a Unix socket in a private folder
   (mode 0700) on that machine; no network port. It ends on Ctrl-c, after an idle time (default
   12 h without a keyed job; a setting), or when the machine stops. The key is never written to
   a file, an environment variable, a log or a RunPod secret.
2. **Keyed commands, `sonoai-run <command> <args>`** (proposed name). It sends the request over
   the socket. The key holder checks: the command is on its list (first list: `train`, the
   resume download of a checkpoint backup, `evaluate`), the arguments have the expected form (a
   plan file inside the shipped code, a TASK ID), and the shipped code is unchanged since the
   key holder started. If not, it refuses and logs the reason. If yes, **the key holder starts
   the process itself** and hands it the key through a pipe that only the child reads (the
   environment holds only the pipe number). The child's output and exit code go back to
   `sonoai-run`, which prints them and exits with that code. If `sonoai-run` is stopped, the
   key holder stops the child. The key never reaches the asking process, the queue or Claude.
3. **Training side.** `sonoai.secure.keys` gets one more key source: read the key from a handed
   pipe, then close it. The passphrase prompt stays the fallback; `deploy/runpod/run.sh` keeps
   refusing a passphrase in the environment.
4. **Queue: pueue** (an existing command queue program), not our own script. It runs any
   command, without the key; keyed work is a `sonoai-run` line in it. If pueue cannot run a
   hook script when a job ends, the infra task stops and reports before writing its own queue.
5. **Hooks**, scripts the queue calls: on job end or failure (tell machine01, which the session
   reports to the user; results are fetched as today), and on "queue empty".
6. **Idle RunPod pod stops itself.** RunPod has no idle or timer stop setting (checked: RunPod
   concept rule `pod.scheduled-stop`, docs.runpod.io/pods/manage-pods; DIS-095). When the
   queue has been empty for a set time (default 30 min), the hook runs
   `runpodctl pod stop $RUNPOD_POD_ID` from inside the pod. Only if the pod already has the
   API access for that without adding a secret (unverified; the infra task checks first).
   Otherwise the hook only notifies, and the user stops the pod. Stop, not terminate: the
   network volume (runs, logs) stays; a stopped pod still bills for its disk.
7. **The exp agent may queue runs** listed as pending in its board task, with `sonoai-run`,
   on a pod or GPU box session the user started and unlocked, without asking per run. Creating,
   starting, stopping or deleting pods and volumes still asks (rule E2 of
   `docs/command-policy.md`); rule E3 (the agent never types, reads, stores or passes the
   passphrase) stays as it is.
8. **The GPU box too.** Same two programs and pueue, in the member's own folder there. The
   GPU box run lock (`gpu train`, one run on the card) still applies.
9. **[DEC-005](DEC-005-enc1-dataset-style.md) text.** Its line that allows `SONOAI_DATA_PASSPHRASE` as a RunPod secret is
   superseded by this decision: no passphrase or key in a RunPod secret.

## Consequences

- The user types the passphrase once per pod or GPU box session, not once per run. A new pod,
  or a resume after a lost pod, still needs the user once.
- Limit: any code running as root on the machine can read the key holder's memory, and plan
  files are Python. The protection is that only shipped, committed code runs there (point 2)
  and every keyed request is logged. This is no weaker than today, where root can read the key
  from a running `train.py`.
- `docs/command-policy.md` rule E2 changes (point 7); only the user changes the policy, so the
  coord task's change waits for the user's review ([DEC-032](DEC-032-agent-roster-consult-and-lead-skills.md)).
- Tasks: [TASK-397](../../backlog/tasks/task-397%20-%20Key-holder-sonoai-keyhold-and-keyed-runner-sonoai-run-for-unattended-runs-DEC-165-points-1-to-3.md) (key holder, `sonoai-run`, key from a pipe; synthetic tests; method), then
  [TASK-398](../../backlog/tasks/task-398%20-%20pueue-queue-and-hooks-on-RunPod-and-the-GPU-box-idle-pod-self-stop-check-runbooks-DEC-165-points-4-to-6-and-8.md) (pueue and hooks in the RunPod image and on the GPU box, the self-stop check,
  READMEs; infra), then [TASK-399](../../backlog/tasks/task-399%20-%20Command-policy-exp-agent-and-services-text-for-queued-unattended-runs-DEC-165-points-7-and-9.md) (policy rule E2, the exp agent's instructions,
  `docs/services.md`, the DEC-005 note; coord, reviewed by the user).
