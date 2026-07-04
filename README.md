# dynamo/log-report — fixed Terminal-Bench 2 (Harbor) task

Parse an Apache-style access log (`environment/access.log`) into a small JSON
summary report at `/app/report.json` with keys `total_requests`, `unique_ips`,
and `top_path`.

## Run it

```bash
harbor run -p . --agent oracle   # reference solution  -> reward 1.0
harbor run -p . --agent nop      # no-op agent          -> reward 0.0
```

## Calibration (verified locally, Harbor 0.17.1)

| Run                              | Reward | CTRF          |
| -------------------------------- | ------ | ------------- |
| `--agent oracle`                 | 1.0    | 6 passed / 0 failed |
| `--agent nop`                    | 0.0    | 0 passed / 6 failed |
| oracle with a wrong-count bug    | 0.0    | 5 passed / 1 failed (`test_total_requests_value`) |

## What was broken (and fixed)

- **Format** — `task.toml` had `artifacts` as a string pointing at the wrong
  file (`"/app/out.json"`); now a top-level array matching the real output
  (`["/app/report.json"]`).
- **Environment** — base image was the unpinned `python:latest` and the build
  copied `solution_hint.py` (the reference solution) into the agent image. Now
  the base is pinned by `@sha256` digest and the leaked solution is gone; only
  `access.log` is in the image.
- **Verifier** — old tests only checked the file existed/was non-empty (any
  non-empty file scored 1.0) and wrote the reward to `/app/reward.txt` with no
  `ctrf.json`. Now `tests/test.sh` runs plain pytest, writes
  `/logs/verifier/reward.txt` + `/logs/verifier/ctrf.json`, and
  `tests/test_outputs.py` asserts the real values (6 / 3 / `/index.html`), one
  test per instruction success criterion.
- **Instruction** — old text named no output file, gave no schema, and had no
  success criteria. Now it specifies `/app/report.json`, a normative schema, and
  six numbered criteria that map 1:1 to the tests.
