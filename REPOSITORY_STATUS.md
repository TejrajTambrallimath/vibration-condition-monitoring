# Repository Status and Organization Audit

**Audit date:** 2026-12-07  
**Working branch:** `repo-final-organization`  
**Audit scope:** Project facts, final implementation, research records, final/legacy classification, AI report-generation readiness and evidence gaps.

## Overall assessment

The repository already contains a canonical `final_implementation/` directory with the final November 2026 workflow, six raw recordings, feature data, model-comparison outputs and saved Random Forest artifact. Earlier development files remain elsewhere in the repository and are now explicitly classified as LEGACY unless the File Authority Index says otherwise.

This organization pass adds:
- `FILE_AUTHORITY_INDEX.md` — file-by-file authority and status rules.
- `REPORT_GENERATION_GUIDE.md` — mandatory source order and instructions for another AI generating the report.
- Updated `README.md` and `AI_CONTEXT.md` — direct users/AI to the canonical sources.
- `DEVELOPMENT_ARCHIVE/README.md` — documents the legacy archive policy without deleting or moving historical files.
- `final_implementation/hardware_photos/README.md` — destination for genuine user-uploaded project photographs.
- `final_implementation/circuit_diagrams/README.md` — destination for the verified hardware connection diagram.

The changes are on the working branch `repo-final-organization`; they have not been merged into `main`.

## Canonical source layout

| Area | Authority |
|---|---|
| `PROJECT_MASTER_RECORD.md` | Authoritative scope and verified project facts |
| `FILE_AUTHORITY_INDEX.md` | Per-file FINAL / SUPPORTING / LEGACY / UNVERIFIED classification |
| `REPORT_GENERATION_GUIDE.md` | AI report-generation rules |
| `final_implementation/` | Canonical final implementation, final dataset, results and model |
| `research/` | Supporting research literature and analysis |
| Earlier root-level scripts/data/results/models | LEGACY unless explicitly reclassified |

No bulk file moves or deletions were performed. This preserves Git history and avoids breaking relative paths or scripts. The legacy archive README explains the policy; older files remain in their original paths and are classified by the authority index.

## Project facts and technical accuracy

**Status: Mostly consistent; verification items remain.**

- Project scope: controlled rotating DC motor experiment, balanced disc versus magnet-induced imbalance.
- Hardware: Raspberry Pi 4, GY-521 board marked MPU-6050, SSF RS-775-12V DC motor, L298N and 16×2 LCD.
- Final workflow: three-axis acceleration, timestamped CSV, non-overlapping 100-sample windows, six time-domain features, Decision Tree / Random Forest / SVM comparison, local Random Forest inference.
- Dataset: six recordings dated 2026-11-21 at 30% PWM, 6,000 samples each, 36,000 raw samples total, 360 windows (180 per class).
- Validation: Leave-One-Group-Out by recording filename.
- Reported metrics: accuracy, precision, recall and F1 are 100% for all three models on this controlled dataset; models tie. Random Forest selected for live inference, not superior accuracy.

### Items that remain unverified

1. **Sensor identity:** board marking is GY-521/MPU-6050; an earlier WHO_AM_I note conflicts and final reader does not read WHO_AM_I. Do not claim independently verified silicon identity.
2. **Physical wiring:** GPIO mappings are from code; complete physical wiring and power/ground/LCD connections require checking against assembled hardware.
3. **Saved model compatibility:** model file is present; load test on the actual Raspberry Pi and exact Python/scikit-learn/joblib versions remain to be recorded.
4. **Hardware photographs:** awaiting genuine user-uploaded photos; generated images must not be treated as physical implementation evidence.
5. **Research bibliography:** current literature review compares six sufficiently verified papers; the original 18-paper list is not fully reconciled.

## Final implementation inventory

The `final_implementation/` directory contains the final scripts, motor and sensor modules, six recordings, result artefacts, saved model and technical documentation. Refer to `FILE_AUTHORITY_INDEX.md` for the canonical path table.

The training script output-path correction and setup documentation updates remain part of the recorded final implementation history.

## Research library

The root `research/` directory contains the base-paper analysis, IEEE comparison records, literature review and research-gap analysis. The primary base paper is Elsevier, not IEEE. The full original 18-paper bibliography must be reconciled against source PDFs/DOIs before claiming completeness.

## Figure and photograph status

- `final_implementation/diagrams/`: README/index exists; approved PNG/DRAWIO assets must be uploaded and individually checked.
- `final_implementation/hardware_photos/`: README/index exists; awaiting genuine photos from the user.
- `final_implementation/circuit_diagrams/`: README/index exists; hardware diagram remains a draft until all physical wiring is verified.

## Final audit conclusion

The repository now has explicit source-of-truth instructions designed to prevent an AI report writer from mixing final and legacy materials. It is **not yet ready to be called a fully frozen publication archive**. First add and verify the actual figures/photos, confirm physical wiring and target-Pi model loading, and reconcile the full bibliography. Do not broaden the project scope or silently substitute older experiments.
