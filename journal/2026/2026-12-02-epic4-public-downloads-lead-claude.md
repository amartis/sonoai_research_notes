# 2026-12-02 (session of 2026-12-01 to 2026-12-02): epic 4 public set downloads, lead and consult session

Scope: epic 4 (public ultrasound datasets, [DEC-117](../../decisions/DEC-117-epic4-mission-public-ultrasound-datasets.md)).
Asked: download the Byra and BEHSOF fatty liver sets, then the other public sets that match the disease
labels of dataset 261023.

## Done

- Records: [DIS-078](../../discussions/DIS-078-epic4-fatty-liver-public-datasets-download.md) (epic 4
  fatty liver and disease-label downloads), and three accepted decisions:
  [DEC-141](../../decisions/DEC-141-epic4-fatty-liver-public-sets-common-box.md) (fatty liver sets go to
  the common box public folder ahead of the full storage rule),
  [DEC-142](../../decisions/DEC-142-epic4-disease-label-public-sets-common-box.md) (disease-label sets go
  to the same folder; 10 GB free-space floor),
  [DEC-143](../../decisions/DEC-143-public-sets-no-licence-usable.md) (a published set with no licence
  stated, or one that could not be checked, counts as usable; stated licences still bind).
- [TASK-338](../../../backlog/tasks/task-338%20-%20Download-the-four-epic-4-fatty-liver-public-ultrasound-sets-to-the-common-box-public-folder-with-one-record-each-DEC-141.md) (download four fatty liver sets): Byra, BEHSOF (Kaggle copy), the Bangladesh NAFLD set and a
  Kaggle upload; 2,993 images in all; checksums match the hosts where published. Reviewed (code,
  privacy, writing, terms), merged, In Review on the board.
- [TASK-339](../../../backlog/tasks/task-339%20-%20Download-the-epic-4-disease-label-public-ultrasound-sets-to-the-common-box-public-folder-with-one-record-each-DEC-142.md) (download disease-label sets): 13 of 17 sets downloaded (SMC-LUD, AUL, liver fibrosis F0-F4
  Kaggle copy, UIdataGB, kidney stone, BUSI Kaggle copy, BUS-BRA, BUSI_WHU, BUS-CoT, TN5000, ThyUS2Path,
  MMOTU 2D copy, UFUV); 8 checksums recomputed by the reviewer, all equal. Reviewed, merged, In Review.
- Location: the common box public folder (folder on machine02 shared by all machines,
  [DEC-015](../../decisions/DEC-015-commonbox-runs-models.md)), one folder per set; one record per set
  in `docs/datasets/public/`. About 40 GB free before, 18 GB after.
- [TASK-347](../../../backlog/tasks/task-347%20-%20Later-epic-4-downloads-public-ultrasound-sets-skipped-or-behind-an-agreement-in-TASK-338-and-TASK-339-DEC-142.md) (later epic 4 downloads), Parked: the reminder list of sets skipped (M2-US, TN3K, Karim and
  Ball, the Chinese report sets, B-mode-and-CEUS-Liver) or behind an agreement (Saudi NAFLD and six
  others). The user said on 2026-12-02 to skip the non-steatosis ones now and keep them for later.
- pytest-xdist 3.8.0 installed in the default venv (user ok); `scripts/check.sh` passes in full again.
- Master and notes merged with Gogs and pushed on 2026-12-01 (two epic-page conflicts only inside
  generated blocks, resolved by [DEC-123](../../decisions/DEC-123-epic-status-pages-scope-rule-and-hand-over.md) point 6).

## Observations

- Kaggle's public download endpoint works without a token for public sets.
- figshare download links expire after about 10 seconds; aria2c can then leave a file of the right size
  with wrong content. Compare every figshare file with its published MD5.
- Google Drive's confirm page for large files and Cloudflare bot checks (HTTP 403) block scripted
  downloads; those sets need a browser.
- Several stated counts differ from what is in the archives (BUS-CoT lists 47,266 PNG files against
  11,439 stated images; SMC-LUD holds its images 2 to 3 times). The records state each difference.
- The Bangladesh set's classes (normal, benign, malignant) do not fit fatty liver; kept, low trust.

## Next

- ThyUS2Path stays packed until a RAR tool is installed: `sudo apt-get install -y 7zip` needs the
  user's own terminal (sudo asks for a password).
- TASK-347 (later downloads): decide per set when the next download round is planned; the Saudi NAFLD
  set is the one steatosis set still missing (OSF request and signed agreement, the user's).
- The four TASK-338 records still say "licence not checked"; a small edit can add "usable under DEC-143".
- On 2026-12-02 `scripts/check.sh` failed on master: the epic 7 page (gallbladder diseases) names a
  `TASK-346` that is not on the board yet (another session's work, outside epic 4). The shared-master
  push of TASK-347 waits until that passes.
