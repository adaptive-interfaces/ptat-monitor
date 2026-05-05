# SCAFFOLD_VALIDATION.md (ptat-monitor)

## Local checks

- python -m compileall: exit=0
- python CLI help smoke: exit=0
- usage: ptat-monitor [-h] [--input-dir INPUT_DIR] [--output-dir OUTPUT_DIR]
                    [--strict]

Run PTAT monitoring checks against synced ptat-sim datasets

options:
  -h, --help            show this help message and exit
  --input-dir INPUT_DIR
                        Directory containing synced ptat-sim reference
                        datasets.
  --output-dir OUTPUT_DIR
                        Directory for monitor-owned report artifacts.
  --strict              Treat monitor errors as a non-zero process exit.

## Identity leakage check

- conventions-source module identity check: PASS

## Packaging

- Zip root folder: `ptat-monitor-commit-3-scaffold`
