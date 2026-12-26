# CPU Scheduling Simulator

Different CPU scheduling policies can produce different waiting times even when jobs require the same total work. This simulator compares those effects with a reproducible fixed-burst workload.

[![Tests](https://github.com/Ykpern/cpu-scheduling/actions/workflows/tests.yml/badge.svg)](https://github.com/Ykpern/cpu-scheduling/actions/workflows/tests.yml)

## Waiting comes from completed work accounting

The scheduler evaluates FCFS, shortest-job-first and round-robin execution. The comparison derives waiting and turnaround metrics. The independent shortest-remaining-time replay reduces the remaining burst one tick at a time, records completion and derives wait time for jobs available at startup.

For these jobs, all available initially, waiting is completion minus burst. A preemption algorithm can resemble SJF on such a fixture; arrival-aware workloads are needed to show broader differences.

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

### Source paths

| Module | Responsibility | Code entry points |
| --- | --- | --- |
| [`scheduler_core.py`](scheduler_core.py) | Compare classic scheduling policies | `schedule` |
| [`policy_comparison.py`](policy_comparison.py) | Waiting and turnaround report (scenario orchestration) | `base_run`, `run` |
| [`scheduler_metrics.py`](scheduler_metrics.py) | Replay shortest remaining time | `analyze` |

## Compare three simultaneous bursts

Jobs A, B and C need five, two and three ticks. Shortest-job-first has the lowest average wait among the core policies; the tick-by-tick shortest-remaining-time replay completes B at two, C at five and A at ten.

`jobs` maps job IDs to positive burst lengths; `quantum` sets the round-robin time slice.

Input from [`examples/scenario.json`](examples/scenario.json):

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

| Measurement | Result | Report field |
| --- | --- | --- |
| Core policy with lowest average wait | `"sjf"` | `lowest_average_wait` |
| Independent mean waiting time | `2.3333333333333335` | `engineering_analysis.mean_wait` |
| Job completion ticks | `{"B": 2, "C": 5, "A": 10}` | `engineering_analysis.completion` |

## Reproduce the simulation

**Runtime:** Python 3.12; no external Python packages required.

```sh
git clone https://github.com/Ykpern/cpu-scheduling.git
cd cpu-scheduling
python report_cli.py --input examples/scenario.json --output report.json
```

The report prints UTF-8 JSON; `--output` also saves it.

## Explore a different input

Change the round-robin quantum and contrast the execution timeline and waiting metrics.

## Model assumptions and limits

All jobs are available at the start, so the shortest-remaining-time demonstration does not exercise later arriving preemptions. I/O and context-switch costs are omitted.

Further work: Support arrival times, context-switch overhead and priority scheduling.

## Algorithm verification

Core checks: Expected waits for FCFS/SJF and expected completion times under a two-unit round-robin quantum.

[`test_scheduler_metrics.py`](test_scheduler_metrics.py) checks the sample invariants, including:

```python
self.assertEqual(report['completion']['B'], 2)
self.assertEqual(len(report['timeline']), 10)
```

Commands in [GitHub Actions](.github/workflows/tests.yml):

```sh
python test_scheduler_core.py
python test_policy_comparison.py
python test_server.py
python test_scheduler_metrics.py
python test_client.py
python test_batch_runner.py
```

<details>
<summary>Interactive replay — optional local interfaces</summary>

[`server.py`](server.py) and [`dashboard/`](dashboard/) provide the local editor:

```sh
python server.py --port 8000
```

Open <http://127.0.0.1:8000>; edit, run and export JSON.

In another terminal, run the [client](client.py) or [batch runner](batch_runner.py):

```sh
python client.py --port 8000 --input examples/scenario.json --output report.json
python batch_runner.py examples/batch.json --workers 2
```

- Read: `GET /api/info`, `GET /api/scenario`
- Execute: `POST /api/run`, `POST /api/batch` (body: `{"items": [...], "workers": 2}`). POST request bodies are limited to 256 KiB, with a five-second socket read timeout.
- Batch: ID + scenario per entry; 16 items, 4 workers maximum. Ordered results, isolated failures, successful-input SHA-256 fingerprints.

Raw HTTP request in PowerShell:

```powershell
curl.exe -s -H "Content-Type: application/json" --data-binary "@examples/scenario.json" http://127.0.0.1:8000/api/run
```

These interfaces bind to loopback for local experimentation.

</details>
