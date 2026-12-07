# Repository Status and Organization Audit

**Audit date:** 2026-12-07  
**Working branch:** `repo-final-organization`  
**Audit scope:** Project facts, final implementation, research records, final/legacy classification, AI report-generation readiness and evidence gaps.

## Overall assessment

The repository contains a canonical `final_implementation/` directory with the final November 2026 workflow, six raw recordings, feature data, model-comparison outputs and saved Random Forest artifact. Earlier development files remain elsewhere in the repository and are explicitly classified as LEGACY unless the File Authority Index says otherwise.

The following evidence assets have now been uploaded to the working branch:
- Five generated explanatory PNG diagrams under `final_implementation/diagrams/`.
- Six genuine user-supplied hardware photographs under `final_implementation/hardware_photos/`.

The diagrams and photographs are documented in their folder READMEs and the File Authority Index. The hardware interfacing diagram remains an explanatory draft until checked against the actual physical wiring. The photographs show the visible assembly and LCD messages but do not independently verify every connection or model-performance claim.

## Organization and source layout

The organization pass adds:
- `FILE_AUTHORITY_INDEX.md` — file-by-file authority and status rules.
- `REPORT_GENERATION_GUIDE.md` — mandatory source order and instructions for another AI generating the report.
- Updated `README.md` and `AI_CONTEXT.md` — direct users/AI to canonical sources.
- `DEVELOPMENT_ARCHIVE/README.md` — documents the legacy archive policy without deleting or moving historical files.
- Folder READMEs for hardware photos, diagrams and circuit diagrams.

All organization changes remain on `repo-final-organization`; they have not been merged into `main`. Pull Request #1 remains the review mechanism.

## Canonical source layout

| Area | Authority |
|---|---|
| `PROJECT_MASTER_RECORD.md` | Authoritative scope and verified project facts |
| `FILE_AUTHORITY_INDEX.md` | Per-file FINAL / SUPPORTING / LEGACY / UNVERIFIED classification |
| `REPORT_GENERATION_GUIDE.md` | AI report-generation rules |
| `final_implementation/` | Canonical final implementation, final dataset, results and model |
| `research/` | Supporting research literature and analysis |
| Earlier root-level scripts/data/results/models | LEGACY unless explicitly reclassified |

No bulk file moves or deletions were performed. This preserves Git history and avoids breaking relative paths or scripts.

## Project facts and technical accuracy

**Status: Mostly consistent; verification items remain.**

- Project scope: controlled rotating DC motor experiment, balanced disc versus magnet-induced imbalance.
- Hardware: Raspberry Pi 4, GY-521 board marked MPU-6050, SSF RS-775-12V DC motor, L298N and 16×2 LCD. The blue board visible beneath the Raspberry Pi is a GPIO breakout/connection board; ESP32 is not participating as a project controller.
- Final workflow: three-axis acceleration, timestamped CSV, non-overlapping 100-sample windows, six time-domain features, Decision Tree / Random Forest / SVM comparison, local Random Forest inference.
- Dataset: six recordings dated 2026-11-21 at 30% PWM, 6,000 samples each, 36,000 raw samples total, 360 windows (180 per class).
- Validation: Leave-One-Group-Out by recording filename.
- Reported metrics: accuracy, precision, recall and F1 are 100% for all three models on this controlled dataset; models tie. Random Forest selected for live inference, not superior accuracy.

### Items that remain unverified

1. **Sensor identity:** board marking is GY-521/MPU-6050; an earlier WHO_AM_I note conflicts and final reader does not read WHO_AM_I. Do not claim independently verified silicon identity.
2. **Physical wiring:** GPIO mappings are from code; complete physical wiring and power/ground/LCD connections require checking against assembled hardware.
3. **Saved model compatibility:** model file is present; load test on the actual Raspberry Pi and exact Python/scikit-learn/joblib versions remain to be recorded.
4. **Hardware interfacing diagram:** uploaded draft must be checked against actual wiring before being called a verified circuit schematic.
5. **Research bibliography:** current literature review compares six sufficiently verified papers; the original 18-paper list is not fully reconciled.

## Final implementation inventory

The `final_implementation/` directory contains the final scripts, motor and sensor modules, six recordings, result artefacts, saved model and technical documentation. Refer to `FILE_AUTHORITY_INDEX.md` for the canonical path table.

## Research library

The root `research/` directory contains the base-paper analysis, IEEE comparison records, literature review and research-gap analysis. The primary base paper is Elsevier, not IEEE. The full original 18-paper bibliography must be reconciled against source PDFs/DOIs before claiming completeness.

## Figure and photograph status

- `final_implementation/diagrams/`: five explanatory PNG diagrams uploaded and listed in the folder README.
- `final_implementation/hardware_photos/`: six genuine photographs uploaded and listed in the folder README.
- `final_implementation/circuit_diagrams/`: dedicated folder exists; a verified editable circuit source is still pending.

## Final audit conclusion

The repository now has explicit source-of-truth instructions and the initial visual evidence assets. It is not yet a fully frozen publication archive. Remaining work includes checking the hardware diagram against actual wiring, confirming physical connections, testing saved-model loading on the target Raspberry Pi with recorded software versions, and reconciling the full bibliography. Do not broaden the project scope or silently substitute older experiments.
