# Local lab

Run these commands from this file's directory. The demo and tests use only the Python 3.8+ standard library. State files go in `.demo/` under the working directory. Use a fresh state directory to start over.

## Reproducible case

```sh
python demo.py
```

With an empty state, expect the following output. Exit code **2** means assembly was deliberately blocked.

```text
s01 executed pass
s02 executed fail caption_drift
s03 executed pass
Assembly blocked
```

```sh
python demo.py --fix
python demo.py --fix
python -B test_demo.py
```

The first correction changes the caption end for `s02` from 5800 to 4950 ms on a 5000 ms audio track. The other scenes show `reused`. Assembly can proceed for all 15300 ms. The third run reuses every assessment. The original file remains intact. Automated tests use temporary directories and also check duplicate IDs and tampered reports.

**Where to look** — [scenes.json](scenes.json) supplies the input. [demo.py](demo.py) computes a key from the bot version and input values, starts a child process for each missing assessment, reads the JSON result and stores one file per key. The parent gathers results. [test_demo.py](test_demo.py) shows how to check behavior from outside the process.

In this lab, `--fix` selects a known correction in memory. Running without the flag restores the original inputs. Files simulate history and caching under a single coordinator. The lab excludes media editing, concurrent supervisors, payments and databases.

## Plan YAML recipes without launching bots

Install PyYAML in your virtual environment for this second example.

```sh
python -m pip install PyYAML
python plan.py
```

[plan.py](plan.py) reads both recipes in [04-templates](../04-templates/README.md). For three items, expect 24 video tasks and 11 catalog tasks. It checks references, orders dependencies and validates repair targets against ancestors. The example assumes trusted inputs and a known collection size. The application will need full validation of schemas, types, limits, duplicate keys and permissions.

## Suggested experiment

In a copy of `scenes.json` used by the demo, change only the caption end for `s03` to 6200. Run without `--fix`. Scenes 2 and 3 will fail. Run with `--fix` and observe that assembly still waits for scene 3. This verifies that the gate checks the entire collection.
