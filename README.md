# CPU Scheduling Simulator

[![Tests](https://github.com/Ykpern/cpu-scheduling/actions/workflows/tests.yml/badge.svg)](https://github.com/Ykpern/cpu-scheduling/actions/workflows/tests.yml)

Different CPU scheduling policies can produce different waiting times even when jobs require the same total work. This simulator compares those effects with a reproducible fixed-burst workload.

## How it works

The scheduler evaluates FCFS, shortest-job-first and round-robin execution. The comparison derives waiting and turnaround metrics. The independent shortest-remaining-time replay reduces the remaining burst one tick at a time, records completion and derives wait time for jobs available at startup.

### Shortest-remaining-time execution

The independent scheduler considers the supplied jobs available at startup and reduces the smallest remaining burst until all jobs complete.

```mermaid
flowchart TD
    A["Job IDs and burst lengths"] --> B{"All bursts positive?"}
    B -->|No| X["Reject invalid job"]
    B -->|Yes| C["Initialize remaining work and clock"]
    C --> D{"Unfinished jobs remain?"}
    D -->|No| I["Derive waiting time = completion minus burst"]
    D -->|Yes| E["Choose job with smallest remaining burst"]
    E --> F["Run one tick and decrement remaining burst"]
    F --> G{"Job has no remaining work?"}
    G -->|Yes| H["Record completion time"]
    G -->|No| D
    H --> D
    I --> J["Calculate average waiting time"]
    J --> K["Execution and waiting report"]
```

## Getting started

**Requirements:** Python 3.12 (CI version). The repository has no third-party package installation step.

```sh
git clone https://github.com/Ykpern/cpu-scheduling.git
cd cpu-scheduling
```

Run the complete example without starting a server:

```sh
python report_cli.py --input examples/scenario.json --output report.json
```

For the interactive workbench, start the local service:

```sh
python server.py --port 8000
```

Visit <http://127.0.0.1:8000>. The page loads a sample scenario, lets you edit its JSON, sends it to the local workflow and displays the returned report. Use the export feature to save a JSON result.

## Input and sample results

`jobs` maps job IDs to positive burst lengths; `quantum` sets the round-robin time slice.

| Field | Shape in the fixture |
| --- | --- |
| `jobs` | object (3 keys) |
| `quantum` | integer |

The shipped input in `examples/scenario.json` is reproduced below.

```json
{
  "jobs": {
    "A": 5,
    "B": 2,
    "C": 3
  },
  "quantum": 2
}
```

### What to look for in the report

The values below come from an actual local run of the shipped fixture. Arrays and long objects are summarized where necessary; the full command output contains every field. Timings, random IDs or platform-dependent measurements can vary.

| Result field | Meaning | Sample result |
| --- | --- | --- |
| `lowest_average_wait` | Core policy with lowest average wait | `"sjf"` |
| `engineering_analysis.mean_wait` | Independent mean waiting time | `2.3333333333333335` |
| `engineering_analysis.completion` | Job completion ticks | `{"B": 2, "C": 5, "A": 10}` |

The `engineering_analysis` section comes from `scheduler_metrics.py`. It uses the assumptions described in the implementation notes above.

### Experiment

Change the round-robin quantum and contrast the execution timeline and waiting metrics.

## Repository map

| File or directory | Responsibility |
| --- | --- |
| [`scheduler_core.py`](scheduler_core.py) | Compare classic scheduling policies. |
| [`policy_comparison.py`](policy_comparison.py) | Parse the current scenario and assemble the primary and independent reports. |
| [`scheduler_metrics.py`](scheduler_metrics.py) | Replay shortest remaining time. |
| [`examples/scenario.json`](examples/scenario.json) | Reproducible input used by the report and tests. |
| `report_cli.py` | Offline JSON entry point, validation and optional atomic report output. |
| `server.py` | Loopback HTTP API and static workbench assets. |
| `client.py` | Local HTTP client with JSON responses and structured errors. |
| `batch_runner.py` / `examples/batch.json` | Bounded concurrent execution and its runnable input. |
| `dashboard/` | HTML, CSS and JavaScript for the scenario editor and report view. |
| `test_*` | Standalone core tests plus scenario, analysis and integration verification. |
| `.github/workflows/tests.yml` | CI commands for the repository. |

## Local API and batch execution

The service listens on loopback; it is for development rather than public deployment. While the server is running, the Python client can execute the same scenario through HTTP:

```sh
python client.py --port 8000 --input examples/scenario.json --output report.json
```

| Method | Endpoint | Behavior |
| --- | --- | --- |
| `GET` | `/api/info` | Project title and request-size metadata. |
| `GET` | `/api/scenario` | Complete sample scenario. |
| `POST` | `/api/run` | Accept one JSON scenario and return its report. |
| `POST` | `/api/batch` | Accept `{ "items": [...], "workers": 2 }` and return ordered per-scenario results. |

Example of an equivalent request in PowerShell (with the server running):

```powershell
curl.exe -s -H "Content-Type: application/json" --data-binary "@examples/scenario.json" http://127.0.0.1:8000/api/run
```

Run several scenarios locally without HTTP:

```sh
python batch_runner.py examples/batch.json --workers 2
```

Each batch entry includes a unique ID and a scenario object. The batch runner accepts up to sixteen scenarios and four workers, preserves input order, isolates invalid entries and includes a SHA-256 fingerprint of each successful input. No report is written unless an output path is explicitly requested.

## Tests

Core checks: Expected waits for FCFS/SJF and expected completion times under a two-unit round-robin quantum.

The scenario and `scheduler_metrics.py` tests check sample-specific behavior, the merged report and preservation of the input. Server and client tests make real loopback HTTP requests; the batch tests cover bounded execution, order and failure isolation.

A regression check from [`test_scheduler_metrics.py`](test_scheduler_metrics.py) pins the following sample expectations (excerpt):

```python
self.assertEqual(report['completion']['B'], 2)
self.assertEqual(len(report['timeline']), 10)
```

Run the same standalone test scripts configured in GitHub Actions:

```sh
python test_scheduler_core.py
python test_policy_comparison.py
python test_server.py
python test_scheduler_metrics.py
python test_client.py
python test_batch_runner.py
```

## Scope and trade-offs

All jobs are available at the start, so the shortest-remaining-time demonstration does not exercise later arriving preemptions. I/O and context-switch costs are omitted.

A natural next step would be to support arrival times, context-switch overhead and priority scheduling.
