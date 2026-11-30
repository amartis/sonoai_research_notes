# RunPod deploy scripts (template)

Step titles and code blocks copied from [deploy/runpod/README.md](../../deploy/runpod/README.md), in document order. Copied as written, except that the dataset folder name is shown as `<version>_enc1` (the README uses a dated version). Placeholders such as `<ip>`, `<port>`, `<key>`, `<handle>` stay as they are. The README is the source; if it changes, re-extract.

## Runbook: R1 end to end

**Set once per shell on machine01, before step 1 ([README.md:66](../../deploy/runpod/README.md#L66))**

```bash
aws login --profile agent-toolkit                       # lasts 12 h; see "The refresh loop"
export AWS_PROFILE=agent-toolkit
export SONOAI_PRESIGN_ROLE_ARN=arn:aws:iam::<account>:role/claude-agent-runpod-presign   # the signing role (proposed term T228-1; DEC-088)
RUN=<S3 run label>                                      # e.g. task197-r1-seed0: letters, digits, . _ - ; new for every run
```

### 1. Choose and create the pod

**Machine01 shell, once per shell: pod SSH options and GPU check ([README.md:95](../../deploy/runpod/README.md#L95))**

```bash
POD="-p <port> -i ~/.ssh/<key>"            # ssh options
ssh $POD root@<ip> 'nvidia-smi --query-gpu=name,memory.total,driver_version --format=csv; df -h /workspace /root'
```

### 2. Install the code at a commit (machine01 and pod)

**Machine01: ship the commit with `git archive` ([README.md:112](../../deploy/runpod/README.md#L112))**

```bash
cd <your sonoai checkout>
COMMIT=<sha>
git archive --format=tar --prefix=code/ "$COMMIT" | ssh $POD root@<ip> 'mkdir -p /workspace && rm -rf /workspace/code && tar -x -C /workspace'
ssh $POD root@<ip> "echo $COMMIT > /workspace/code/COMMIT && ls /workspace/code"
```

**Pod: install the venv and check torch ([README.md:123](../../deploy/runpod/README.md#L123))**

```bash
apt-get update && apt-get install -y aria2             # the image download (step 3)
python3 --version                           # 3.12.x
python3 -m venv /workspace/venv || { apt-get install -y python3-venv && python3 -m venv /workspace/venv; }
source /workspace/venv/bin/activate
cd /workspace/code
pip install --extra-index-url https://download.pytorch.org/whl/cu128 -r requirements.txt -e .
python -c "import torch; print(torch.__version__, torch.version.cuda, torch.cuda.is_available())"
```

### 3. Sign and download the images

**Machine01, `refresh` tmux window: start the refresh loop ([README.md:143](../../deploy/runpod/README.md#L143))**

```bash
ssh $POD root@<ip> 'mkdir -p /root/s3 && chmod 700 /root/s3'
deploy/runpod/refresh_policy.sh --run $RUN --to root@<ip>:/root/s3 --ssh "$POD" --urls <version>_enc1
```

**Pod, `data` tmux window: download the images ([README.md:158](../../deploy/runpod/README.md#L158))**

```bash
source /workspace/venv/bin/activate && cd /workspace/code
deploy/runpod/run.sh --download
```

### 4. Copy the non-image part and check the enc1 store (machine01 and pod)

**Machine01: check and copy the non-image part of the enc1 store ([README.md:176](../../deploy/runpod/README.md#L176))**

```bash
STORE="$SONOAI_DATA_FILES_ROOT/datasets/<version>_enc1"
DEST=root@<ip>:/root/data/datasets/<version>_enc1/
test -f "$STORE/manifest.enc" && echo "enc1 store found"
# 1. files that are NOT part of an enc1 store (manifest.enc, kdf.json, style, blobs/<2 hex>/<40 hex>.enc): must print nothing
find "$STORE" -type f -regextype posix-extended \
  -not -regex '.*/(manifest\.enc|kdf\.json|style|blobs/[0-9a-f]{2}/[0-9a-f]{40}\.enc)' | head
# 2. the full manifest (replaces the images-only one from S3), kdf.json and style
rsync -a --checksum -e "ssh $POD" "$STORE/manifest.enc" "$STORE/kdf.json" "$STORE/style" "$DEST"
# 3. what else would go: only blobs the pod lacks (the image blobs are there with their size), so the table blobs
rsync -a --size-only --dry-run --itemize-changes -e "ssh $POD" "$STORE/" "$DEST" | grep -c '^>f'
# 4. the copy
rsync -a --size-only --info=progress2 --partial -e "ssh $POD" "$STORE/" "$DEST"
```

**Pod: run the store check ([README.md:196](../../deploy/runpod/README.md#L196))**

```bash
cd /workspace/code && source /workspace/venv/bin/activate
export SONOAI_DATA_FILES_ROOT=/root/data
sonoai-data runpod-check <version>_enc1 --list /root/s3/urls.txt
```

### 5. Pretrained weights (on the pod)

**Pod: download the pretrained weights into the cache on the volume ([README.md:212](../../deploy/runpod/README.md#L212))**

```bash
source /workspace/venv/bin/activate
export HF_HOME=/workspace/cache/huggingface TORCH_HOME=/workspace/cache/torch
python -c "
import timm
for name in ('vit_base_r50_s16_224.orig_in21k', 'convnext_base.dinov3_lvd1689m'):
    m = timm.create_model(name, pretrained=True, num_classes=0)
    print(name, 'ok', sum(p.numel() for p in m.parameters()))
"
du -sh /workspace/cache/huggingface
```

### 6. Start the run (tmux, on the pod)

**Pod, `r1` tmux session: start the run ([README.md:232](../../deploy/runpod/README.md#L232))**

```bash
tmux new -s r1                              # one session per run
source /workspace/venv/bin/activate
export SONOAI_MEMBER=<your handle>          # required (DEC-092): run.sh refuses to start without it
cd /workspace/code
deploy/runpod/run.sh configs/train/plans/seg_anatomy_v2/261120_epic1/261120_runpod_a100_r1.py TASK-197
```

**Machine01 or pod: watch the run from outside ([README.md:262](../../deploy/runpod/README.md#L262))**

```bash
ssh $POD root@<ip> 'ls -t /workspace/logs | head -1; tail -n 20 /workspace/logs/$(ls -t /workspace/logs | head -1); nvidia-smi --query-gpu=utilization.gpu,memory.used --format=csv'
ssh $POD root@<ip> 'ls /workspace/runs/<handle>/*/*/'          # the run ids (a run folder per start)
python -m sonoai.cloud.backup list $RUN               # machine01: the checkpoint backups on S3 so far (names, sizes, count)
```

### 7. Resume

**7a. Same volume, `last.pt` still there: resume on the pod ([README.md:287](../../deploy/runpod/README.md#L287))**

```bash
ls /workspace/runs/<handle>/*/*/                      # find the <run id>
tmux new -s r1
source /workspace/venv/bin/activate && cd /workspace/code && export SONOAI_MEMBER=<your handle>
deploy/runpod/run.sh configs/train/plans/seg_anatomy_v2/261120_epic1/261120_runpod_a100_r1.py TASK-197 --resume <run id>
```

**7b. From a backup on S3: list backups and start the refresh loop with resume URLs, on machine01 ([README.md:307](../../deploy/runpod/README.md#L307))**

```bash
python -m sonoai.cloud.backup list $RUN
deploy/runpod/refresh_policy.sh --run $RUN --to root@<ip>:/root/s3 --ssh "$POD" --urls <version>_enc1 --resume-urls
```

**7b, on the pod after steps 3 and 4 if the pod is new: download and decrypt the backup ([README.md:314](../../deploy/runpod/README.md#L314))**

```bash
deploy/runpod/run.sh --download-backup /workspace/runs/<handle>/<recipe>/<plan>/<run id>
```

### 8. Fetch the run back (machine01)

**Pod: check that no checkpoint backup is still waiting ([README.md:328](../../deploy/runpod/README.md#L328))**

```bash
ssh $POD root@<ip> 'ls /workspace/runs/<handle>/<recipe>/<plan>/<run id>/checkpoints/backup_pending/ 2>/dev/null | wc -l'   # must be 0
```

**Machine01: pull the small run files and console logs ([README.md:338](../../deploy/runpod/README.md#L338))**

```bash
RUNS=$SONOAI_RUNS_ROOT                       # machine01's runs root
ssh $POD root@<ip> 'ls /workspace/runs/<handle>/*/*/'            # recipe, plan and <run id>
rsync -a --info=progress2 --include best.pt --exclude "*.pt" --exclude "*.tmp" --exclude backup_pending -e "ssh $POD" \
  root@<ip>:/workspace/runs/<handle>/<recipe>/<plan>/<run id>/ "$RUNS/<handle>/<recipe>/<plan>/<run id>/"
mkdir -p ~/runpod_logs
rsync -a -e "ssh $POD" root@<ip>:/workspace/logs/ ~/runpod_logs/      # console logs: they hold the run's commit
```

**Machine01: fetch and decrypt the checkpoint backups ([README.md:355](../../deploy/runpod/README.md#L355))**

```bash
python -m sonoai.cloud.backup list $RUN                      # names and sizes; (default fetch) marks the two that fetch gets
python -m sonoai.cloud.backup fetch $RUN --run-dir "$RUNS/<recipe>/<plan>/<run id>"            # the newest _best and the _last
python -m sonoai.cloud.backup fetch $RUN e020.pt.enc --run-dir "$RUNS/<recipe>/<plan>/<run id>" # a named backup
```

### 9. Stop the refresh loop, stop the pod, terminate

No code blocks in this step.

## Image (optional)

**Build the image ([README.md:404](../../deploy/runpod/README.md#L404))**

```bash
docker build -f deploy/runpod/Dockerfile -t <registry>/sonoai:<git-sha> .
```
